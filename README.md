# Calculadora IP CIDR y VLSM

Herramienta web para calcular subredes IPv4 (CIDR) y asignaciones VLSM con ejemplos contextualizados.

## Funcionalidades

- **Calculadora CIDR**: red, broadcast, rango de hosts, wildcard mask, representación binaria y detección RFC 1918.
- **Calculadora VLSM**: subdivisión con máscaras variables, resumen de direcciones y explicación paso a paso.
- **Escenarios de ejemplo**: oficina pequeña, campus universitario y empresa con DMZ.

## Ejecución local

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
flask --app app run
```

Abre http://127.0.0.1:5000

## Tests

```bash
pytest
```

## Despliegue en PythonAnywhere

1. Sube el código a GitHub y clónalo en PythonAnywhere:
   ```bash
   git clone https://github.com/FerVarg24/Calculadora-IP-CIDR-y-VLSM.git
   cd Calculadora-IP-CIDR-y-VLSM
   ```

2. Crea un virtualenv e instala dependencias:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 cidr-vlsm
   pip install -r requirements.txt
   ```

3. En **Web** → Add new web app → Manual configuration (Python 3.10).

4. Edita el archivo WSGI (`/var/www/TUUSUARIO_pythonanywhere_com_wsgi.py`):
   ```python
   import sys
   path = '/home/TUUSUARIO/Calculadora-IP-CIDR-y-VLSM'
   if path not in sys.path:
       sys.path.append(path)
   from app import app as application
   ```

5. En **Web** → Static files: URL `/static/` → Directory `/home/TUUSUARIO/Calculadora-IP-CIDR-y-VLSM/static/`

6. Selecciona el virtualenv en la pestaña Web y pulsa **Reload**.

Tu app quedará disponible en: `https://TUUSUARIO.pythonanywhere.com`

## Estructura del proyecto

```
app.py              # Rutas Flask
wsgi.py             # Entry point WSGI
calculators/        # Lógica CIDR y VLSM
data/scenarios.py   # Escenarios contextualizados
templates/          # HTML (Jinja2)
static/             # CSS y JavaScript
tests/              # Tests con pytest
```

## Referencias

- [Calculadora IP — aprendaredes.com](https://aprendaredes.com/cgi-bin/ipcalc/ipcalc_cgi1)
- [Calculadora VLSM — arcadio.gq](https://arcadio.gq/calculadora-subredes-vlsm.html)
