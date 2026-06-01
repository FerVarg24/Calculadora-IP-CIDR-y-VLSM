"""Calculadora CIDR: subredes, rangos, broadcast, wildcard y representación binaria."""

import ipaddress
import re
from typing import Optional


def parsear_mascara(mascara: str) -> int:
    """Convierte máscara CIDR (/24) o decimal (255.255.255.0) a prefijo numérico."""
    mascara = mascara.strip()
    if not mascara:
        raise ValueError("Debe indicar una máscara de red.")

    if mascara.startswith("/"):
        prefijo = int(mascara[1:])
    elif re.match(r"^\d{1,2}$", mascara):
        prefijo = int(mascara)
    else:
        try:
            red = ipaddress.ip_network(f"0.0.0.0/{mascara}", strict=False)
            prefijo = red.prefixlen
        except ValueError as exc:
            raise ValueError(f"Máscara inválida: {mascara}") from exc

    if not 0 <= prefijo <= 32:
        raise ValueError("El prefijo debe estar entre 0 y 32.")
    return prefijo


def _a_binario(ip: ipaddress.IPv4Address) -> str:
    """Representación binaria de una IPv4 con puntos entre octetos."""
    bits = format(int(ip), "032b")
    return ".".join(bits[i : i + 8] for i in range(0, 32, 8))


def _wildcard(mask: ipaddress.IPv4Address) -> ipaddress.IPv4Address:
    return ipaddress.IPv4Address(int(mask) ^ 0xFFFFFFFF)


def _es_privada_rfc1918(red: ipaddress.IPv4Network) -> bool:
    return red.is_private


def _info_clase(red: ipaddress.IPv4Network) -> str:
    if red.is_private:
        return "Privada (RFC 1918)"
    if red.is_multicast:
        return "Multicast"
    if red.is_loopback:
        return "Loopback"
    if red.is_link_local:
        return "Link-local"
    return "Pública"


def calcular_subred(ip: str, prefijo: int, prefijo_secundario: Optional[int] = None) -> dict:
    """
    Calcula información de subred para una IP y prefijo CIDR.
    Si se indica prefijo_secundario, calcula sub/superred respecto al original.
    """
    ip = ip.strip()
    if not ip:
        raise ValueError("Debe indicar una dirección IP.")

    try:
        ipaddress.ip_address(ip)
    except ValueError as exc:
        raise ValueError(f"Dirección IP inválida: {ip}") from exc

    if not 0 <= prefijo <= 32:
        raise ValueError("El prefijo debe estar entre 0 y 32.")

    red = ipaddress.ip_network(f"{ip}/{prefijo}", strict=False)
    mascara = red.netmask

    if red.prefixlen >= 31:
        if red.prefixlen == 31:
            host_min = red.network_address
            host_max = red.broadcast_address
            hosts = 2
        else:
            host_min = red.network_address
            host_max = red.network_address
            hosts = 1
    else:
        host_min = red.network_address + 1
        host_max = red.broadcast_address - 1
        hosts = red.num_addresses - 2

    resultado = {
        "ip": ip,
        "prefijo": prefijo,
        "red": str(red.network_address),
        "red_cidr": str(red),
        "mascara_decimal": str(mascara),
        "mascara_binaria": _a_binario(mascara),
        "ip_binaria": _a_binario(ipaddress.ip_address(ip)),
        "wildcard": str(_wildcard(mascara)),
        "wildcard_binaria": _a_binario(_wildcard(mascara)),
        "broadcast": str(red.broadcast_address),
        "host_min": str(host_min),
        "host_max": str(host_max),
        "hosts": hosts,
        "total_direcciones": red.num_addresses,
        "es_privada": _es_privada_rfc1918(red),
        "clase_info": _info_clase(red),
    }

    if prefijo_secundario is not None:
        if not 0 <= prefijo_secundario <= 32:
            raise ValueError("El prefijo secundario debe estar entre 0 y 32.")
        red_sec = ipaddress.ip_network(f"{ip}/{prefijo_secundario}", strict=False)
        mascara_sec = red_sec.netmask
        if red_sec.prefixlen >= 31:
            h_min = red_sec.network_address
            h_max = red_sec.broadcast_address
            h_count = red_sec.num_addresses
        else:
            h_min = red_sec.network_address + 1
            h_max = red_sec.broadcast_address - 1
            h_count = red_sec.num_addresses - 2

        tipo = "subred" if prefijo_secundario > prefijo else "superred"
        if prefijo_secundario == prefijo:
            tipo = "misma red"

        resultado["secundario"] = {
            "prefijo": prefijo_secundario,
            "tipo": tipo,
            "red": str(red_sec.network_address),
            "red_cidr": str(red_sec),
            "mascara_decimal": str(mascara_sec),
            "broadcast": str(red_sec.broadcast_address),
            "host_min": str(h_min),
            "host_max": str(h_max),
            "hosts": h_count,
        }

    return resultado
