"""Calculadora VLSM: asignación de subredes con máscaras de longitud variable."""

import ipaddress
import math
from dataclasses import dataclass


@dataclass
class SubredSolicitada:
    nombre: str
    hosts: int


def _prefijo_para_hosts(hosts: int) -> int:
    """Prefijo mínimo que cubre hosts + red + broadcast."""
    if hosts < 1:
        raise ValueError("Cada subred debe requerir al menos 1 host.")
    direcciones = hosts + 2
    bits_host = math.ceil(math.log2(direcciones))
    return 32 - bits_host


def calcular_vlsm(red_base: str, prefijo: int, subredes: list[dict]) -> dict:
    """
    Divide una red en subredes VLSM ordenadas de mayor a menor demanda.
    subredes: lista de {"nombre": str, "hosts": int}
    """
    if not subredes:
        raise ValueError("Debe indicar al menos una subred.")

    try:
        padre = ipaddress.ip_network(f"{red_base}/{prefijo}", strict=False)
    except ValueError as exc:
        raise ValueError(f"Red base inválida: {red_base}/{prefijo}") from exc

    solicitudes = []
    for s in subredes:
        nombre = (s.get("nombre") or "").strip() or "Subred"
        try:
            hosts = int(s.get("hosts", 0))
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Hosts inválidos para '{nombre}'.") from exc
        solicitudes.append(SubredSolicitada(nombre=nombre, hosts=hosts))

    # Orden descendente por hosts; conservar orden original para empates
    ordenadas = sorted(
        enumerate(solicitudes),
        key=lambda x: (-x[1].hosts, x[0]),
    )

    siguiente = padre.network_address
    fin_padre = padre.broadcast_address
    asignadas = []
    pasos = []
    total_solicitado = sum(s.hosts for s in solicitudes)
    total_usado = 0

    for idx, (_, sol) in enumerate(ordenadas, start=1):
        pref_sub = _prefijo_para_hosts(sol.hosts)
        if pref_sub < prefijo:
            raise ValueError(
                f"La subred '{sol.nombre}' ({sol.hosts} hosts) requiere /{pref_sub}, "
                f"pero la red padre es /{prefijo}."
            )

        try:
            bloque = ipaddress.ip_network(f"{siguiente}/{pref_sub}", strict=False)
        except ValueError as exc:
            raise ValueError(f"No se pudo asignar la subred '{sol.nombre}'.") from exc

        if bloque.network_address > fin_padre or bloque.broadcast_address > fin_padre:
            raise ValueError(
                f"No hay espacio suficiente para la subred '{sol.nombre}' "
                f"({sol.hosts} hosts, /{pref_sub})."
            )

        if not bloque.subnet_of(padre):
            raise ValueError(f"La subred '{sol.nombre}' queda fuera del bloque padre.")

        if bloque.prefixlen >= 31:
            h_min = bloque.network_address
            h_max = bloque.broadcast_address
            capacidad = bloque.num_addresses
        else:
            h_min = bloque.network_address + 1
            h_max = bloque.broadcast_address - 1
            capacidad = bloque.num_addresses - 2

        bits_host = 32 - pref_sub
        direcciones_bloque = 2**bits_host

        pasos.append(
            f"Paso {idx}: '{sol.nombre}' necesita {sol.hosts} hosts → "
            f"se requieren {sol.hosts + 2} direcciones (hosts + red + broadcast) → "
            f"2^{bits_host} = {direcciones_bloque} direcciones → máscara /{pref_sub} "
            f"({bloque.netmask}) → asignada {bloque.network_address} – {bloque.broadcast_address}."
        )

        asignadas.append(
            {
                "nombre": sol.nombre,
                "hosts_requeridos": sol.hosts,
                "hosts_disponibles": capacidad,
                "prefijo": pref_sub,
                "red": str(bloque.network_address),
                "red_cidr": str(bloque),
                "mascara": str(bloque.netmask),
                "broadcast": str(bloque.broadcast_address),
                "host_min": str(h_min),
                "host_max": str(h_max),
                "desperdicio": capacidad - sol.hosts,
            }
        )

        total_usado += bloque.num_addresses
        siguiente = bloque.broadcast_address + 1

    espacio_padre = padre.num_addresses
    sobrante = espacio_padre - total_usado
    desperdicio_total = sum(a["desperdicio"] for a in asignadas)

    return {
        "red_base": str(padre),
        "prefijo_base": prefijo,
        "subredes": asignadas,
        "pasos": pasos,
        "resumen": {
            "total_hosts_solicitados": total_solicitado,
            "total_direcciones_usadas": total_usado,
            "total_direcciones_disponibles": espacio_padre,
            "espacio_sobrante": sobrante,
            "desperdicio_por_asignacion": desperdicio_total,
        },
    }
