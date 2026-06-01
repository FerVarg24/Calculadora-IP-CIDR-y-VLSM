import pytest

from calculators.cidr import calcular_subred, parsear_mascara
from calculators.vlsm import calcular_vlsm


class TestCIDR:
    def test_subred_basica_24(self):
        r = calcular_subred("192.168.0.1", 24)
        assert r["red"] == "192.168.0.0"
        assert r["broadcast"] == "192.168.0.255"
        assert r["host_min"] == "192.168.0.1"
        assert r["host_max"] == "192.168.0.254"
        assert r["hosts"] == 254
        assert r["es_privada"] is True
        assert r["wildcard"] == "0.0.0.255"

    def test_parsear_mascara_cidr_y_decimal(self):
        assert parsear_mascara("/24") == 24
        assert parsear_mascara("24") == 24
        assert parsear_mascara("255.255.255.0") == 24

    def test_subred_31(self):
        r = calcular_subred("192.168.1.0", 31)
        assert r["hosts"] == 2
        assert r["host_min"] == "192.168.1.0"
        assert r["host_max"] == "192.168.1.1"

    def test_subred_32(self):
        r = calcular_subred("192.168.1.1", 32)
        assert r["hosts"] == 1
        assert r["host_min"] == "192.168.1.1"
        assert r["host_max"] == "192.168.1.1"

    def test_prefijo_secundario_subred(self):
        r = calcular_subred("192.168.0.1", 24, prefijo_secundario=26)
        assert r["secundario"]["tipo"] == "subred"
        assert r["secundario"]["prefijo"] == 26

    def test_ip_invalida(self):
        with pytest.raises(ValueError, match="inválida"):
            calcular_subred("999.1.1.1", 24)


class TestVLSM:
    def test_oficina_pequena(self):
        subredes = [
            {"nombre": "WiFi invitados", "hosts": 50},
            {"nombre": "Ventas", "hosts": 30},
            {"nombre": "Administración", "hosts": 15},
            {"nombre": "Servidores", "hosts": 5},
        ]
        r = calcular_vlsm("192.168.10.0", 24, subredes)
        assert len(r["subredes"]) == 4
        for s in r["subredes"]:
            assert s["hosts_disponibles"] >= s["hosts_requeridos"]
        assert r["resumen"]["total_hosts_solicitados"] == 100

    def test_subredes_no_solapan(self):
        subredes = [
            {"nombre": "A", "hosts": 50},
            {"nombre": "B", "hosts": 30},
        ]
        r = calcular_vlsm("192.168.1.0", 24, subredes)
        redes = [(s["red"], s["broadcast"]) for s in r["subredes"]]
        for i, (r1, b1) in enumerate(redes):
            for j, (r2, b2) in enumerate(redes):
                if i != j:
                    assert b1 < r2 or b2 < r1

    def test_excede_capacidad_padre(self):
        subredes = [{"nombre": "Grande", "hosts": 300}]
        with pytest.raises(ValueError):
            calcular_vlsm("192.168.1.0", 24, subredes)

    def test_pasos_explicacion(self):
        subredes = [{"nombre": "Test", "hosts": 10}]
        r = calcular_vlsm("10.0.0.0", 24, subredes)
        assert len(r["pasos"]) == 1
        assert "Test" in r["pasos"][0]

    def test_lista_vacia(self):
        with pytest.raises(ValueError, match="al menos una"):
            calcular_vlsm("192.168.1.0", 24, [])
