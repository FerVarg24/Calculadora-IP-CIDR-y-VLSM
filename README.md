# Calculadora IP CIDR y VLSM

<p align="center">
  <img src="https://img.shields.io/badge/Proyecto-Redes%20I-2563eb?style=for-the-badge&logo=gitbook&logoColor=white" alt="Redes I"/>
  <img src="https://img.shields.io/badge/Grupo-5CM5-64748b?style=for-the-badge" alt="5CM5"/>
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"/>
  <img src="https://img.shields.io/badge/Tests-pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"/>
</p>

<p align="center">
  Herramienta web para calcular subredes IPv4 con <strong>CIDR</strong> y asignaciones <strong>VLSM</strong>,<br/>
  con ejemplos contextualizados pensados para aprender redes de forma práctica.
</p>

<p align="center">
  <a href="https://github.com/FerVarg24/Calculadora-IP-CIDR-y-VLSM">
    <img src="https://img.shields.io/github/stars/FerVarg24/Calculadora-IP-CIDR-y-VLSM?style=social" alt="GitHub stars"/>
  </a>
</p>

---

## Sobre el proyecto

Este repositorio contiene mi **proyecto final de la materia Redes I (5CM5)**. La idea es ir más allá de una calculadora básica: aplicar los conceptos de subredes de manera **pertinente y creativa**, con escenarios reales que contextualicen cada cálculo.

La aplicación permite:

- Calcular información de una subred a partir de una IP y su máscara.
- Dividir una red en subredes con **VLSM**, optimizando el espacio según los hosts que necesita cada segmento.
- Cargar **escenarios precargados** (oficina, campus, DMZ) para ver cómo se usan CIDR y VLSM en situaciones concretas.

> Inspirada en calculadoras como [aprendaredes.com](https://aprendaredes.com/cgi-bin/ipcalc/ipcalc_cgi1) y [arcadio.gq](https://arcadio.gq/calculadora-subredes-vlsm.html), pero con enfoque académico y ejemplos propios.

---

## Funcionalidades

### Calculadora CIDR

| Característica | Descripción |
|----------------|-------------|
| Notación flexible | Máscara en CIDR (`/24`) o decimal (`255.255.255.0`) |
| Resultados completos | Red, broadcast, rango de hosts, wildcard mask |
| Vista binaria | Representación binaria de IP, máscara y wildcard |
| RFC 1918 | Detección de redes privadas |
| Sub/superredes | Segunda máscara opcional para experimentar |

### Calculadora VLSM

| Característica | Descripción |
|----------------|-------------|
| Tabla dinámica | Añade subredes con nombre y hosts requeridos |
| Algoritmo VLSM | Asignación de mayor a menor demanda |
| Resumen | Hosts solicitados, direcciones usadas y espacio sobrante |
| Paso a paso | Explicación de cada decisión de asignación |

### Escenarios contextualizados

| Escenario | Red base | Contexto |
|-----------|----------|----------|
| Oficina pequeña | `192.168.10.0/24` | PYME con admin, ventas, servidores y WiFi invitados |
| Campus universitario | `10.0.0.0/16` | Aulas, biblioteca, laboratorio y administración |
| Empresa con DMZ | `172.16.0.0/22` | DMZ web, LAN corporativa, VoIP y management |

---

## Stack tecnológico

<p>
  <img src="https://img.shields.io/badge/Backend-Flask-000?style=flat-square&logo=flask" alt="Flask"/>
  <img src="https://img.shields.io/badge/Templates-Jinja2-B41717?style=flat-square&logo=jinja" alt="Jinja2"/>
  <img src="https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JS-E34F26?style=flat-square&logo=html5&logoColor=white" alt="Frontend"/>
  <img src="https://img.shields.io/badge/Red-ipaddress_(stdlib)-3776AB?style=flat-square&logo=python&logoColor=white" alt="ipaddress"/>
  <img src="https://img.shields.io/badge/Deploy-PythonAnywhere-1FAB54?style=flat-square" alt="PythonAnywhere"/>
</p>

---

## Inicio rápido

### Requisitos

- Python 3.9 o superior
- `pip`

### Instalación y ejecución

```bash
# Clonar el repositorio
git clone https://github.com/FerVarg24/Calculadora-IP-CIDR-y-VLSM.git
cd Calculadora-IP-CIDR-y-VLSM

# Entorno virtual
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Dependencias
pip install -r requirements.txt

# Arrancar la app
flask --app app run
```

Abre **http://127.0.0.1:5000** en tu navegador.

### Tests

```bash
pytest
```

<p align="center">
  <img src="https://img.shields.io/badge/tests-11%20passing-success?style=flat-square" alt="11 tests"/>
</p>

---

## Estructura del proyecto

```
CIDRVLSM/
├── app.py                 # Rutas Flask
├── wsgi.py                # Entry point para PythonAnywhere
├── requirements.txt
├── calculators/
│   ├── cidr.py            # Lógica CIDR / subredes
│   └── vlsm.py            # Lógica VLSM
├── data/
│   └── scenarios.py       # Escenarios contextualizados
├── templates/             # Vistas HTML (Jinja2)
├── static/
│   ├── css/style.css
│   └── js/main.js
└── tests/                 # Tests con pytest
```

---

## Despliegue en PythonAnywhere

1. Sube el código a GitHub y clónalo en tu cuenta de [PythonAnywhere](https://www.pythonanywhere.com/):

   ```bash
   git clone https://github.com/FerVarg24/Calculadora-IP-CIDR-y-VLSM.git
   cd Calculadora-IP-CIDR-y-VLSM
   ```

2. Crea un virtualenv e instala dependencias:

   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 cidr-vlsm
   pip install -r requirements.txt
   ```

3. En **Web** → *Add new web app* → *Manual configuration* (Python 3.10+).

4. Edita el archivo WSGI:

   ```python
   import sys
   path = '/home/TUUSUARIO/Calculadora-IP-CIDR-y-VLSM'
   if path not in sys.path:
       sys.path.append(path)
   from app import app as application
   ```

5. Configura **Static files**: URL `/static/` → carpeta `static/`.

6. Selecciona el virtualenv y pulsa **Reload**.

Tu app quedará en: `https://TUUSUARIO.pythonanywhere.com`

---

## Conceptos clave

**CIDR (Classless Inter-Domain Routing)**  
Método para dividir redes sin depender de las clases A/B/C tradicionales. La máscara se expresa con un prefijo (`/24` = 24 bits de red).

**VLSM (Variable Length Subnet Mask)**  
Técnica que asigna máscaras de distinto tamaño a cada subred según sus hosts reales, reduciendo el desperdicio de direcciones IP.

---

## Referencias

- [Calculadora IP — aprendaredes.com](https://aprendaredes.com/cgi-bin/ipcalc/ipcalc_cgi1)
- [Calculadora VLSM — arcadio.gq](https://arcadio.gq/calculadora-subredes-vlsm.html)
- [RFC 1918 — Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918)

---

## Autor

**FerVarg24** — Proyecto académico de **Redes I · 5CM5**

<p align="center">
  <sub>Hecho con Python y mucha subnet mask</sub>
</p>
