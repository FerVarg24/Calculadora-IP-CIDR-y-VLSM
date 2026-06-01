"""Escenarios contextualizados para demostración y evaluación."""

from typing import Optional

SCENARIOS = [
    {
        "id": "oficina",
        "titulo": "Oficina pequeña",
        "descripcion": (
            "Una PYME de 80 empleados necesita segmentar su red corporativa "
            "192.168.10.0/24 para separar administración, ventas, servidores "
            "y la red WiFi de invitados. Cada área tiene requisitos distintos "
            "de hosts, ideal para VLSM."
        ),
        "red_base": "192.168.10.0",
        "prefijo": 24,
        "subredes": [
            {"nombre": "WiFi invitados", "hosts": 50},
            {"nombre": "Ventas", "hosts": 30},
            {"nombre": "Administración", "hosts": 15},
            {"nombre": "Servidores", "hosts": 5},
        ],
        "cidr_ejemplo": {"ip": "192.168.10.1", "mascara": "24"},
    },
    {
        "id": "campus",
        "titulo": "Campus universitario",
        "descripcion": (
            "Un campus universitario dispone del bloque 10.0.0.0/16 para "
            "aulas, biblioteca, laboratorio de cómputo y administración. "
            "Las aulas concentran la mayor demanda; VLSM optimiza el "
            "espacio asignando máscaras proporcionales a cada edificio."
        ),
        "red_base": "10.0.0.0",
        "prefijo": 16,
        "subredes": [
            {"nombre": "Aulas", "hosts": 200},
            {"nombre": "Biblioteca", "hosts": 80},
            {"nombre": "Laboratorio", "hosts": 40},
            {"nombre": "Administración", "hosts": 25},
        ],
        "cidr_ejemplo": {"ip": "10.0.0.1", "mascara": "16"},
    },
    {
        "id": "dmz",
        "titulo": "Empresa con DMZ",
        "descripcion": (
            "Una empresa de servicios aloja su portal web en una DMZ "
            "aislada (172.16.0.0/22), mientras la LAN corporativa, "
            "telefonía VoIP y la red de gestión operan en segmentos "
            "independientes con distintos niveles de seguridad."
        ),
        "red_base": "172.16.0.0",
        "prefijo": 22,
        "subredes": [
            {"nombre": "LAN corporativa", "hosts": 500},
            {"nombre": "VoIP", "hosts": 100},
            {"nombre": "DMZ web", "hosts": 10},
            {"nombre": "Management", "hosts": 5},
        ],
        "cidr_ejemplo": {"ip": "172.16.0.1", "mascara": "22"},
    },
]


def obtener_escenario(scenario_id: str) -> Optional[dict]:
    for s in SCENARIOS:
        if s["id"] == scenario_id:
            return s
    return None
