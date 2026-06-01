from flask import Flask, render_template, request

from calculators.cidr import calcular_subred, parsear_mascara
from calculators.vlsm import calcular_vlsm
from data.scenarios import SCENARIOS, obtener_escenario

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", scenarios=SCENARIOS)


@app.route("/cidr", methods=["GET", "POST"])
def cidr():
    resultado = None
    error = None
    form = {
        "ip": "192.168.0.1",
        "mascara": "24",
        "mascara_secundaria": "",
    }

    scenario_id = request.args.get("scenario")
    if scenario_id and request.method == "GET":
        esc = obtener_escenario(scenario_id)
        if esc and esc.get("cidr_ejemplo"):
            form["ip"] = esc["cidr_ejemplo"]["ip"]
            form["mascara"] = esc["cidr_ejemplo"]["mascara"]

    if request.method == "POST":
        form["ip"] = request.form.get("ip", "").strip()
        form["mascara"] = request.form.get("mascara", "").strip()
        form["mascara_secundaria"] = request.form.get("mascara_secundaria", "").strip()
        try:
            prefijo = parsear_mascara(form["mascara"])
            pref_sec = None
            if form["mascara_secundaria"]:
                pref_sec = parsear_mascara(form["mascara_secundaria"])
            resultado = calcular_subred(form["ip"], prefijo, pref_sec)
        except ValueError as exc:
            error = str(exc)

    return render_template(
        "cidr.html",
        resultado=resultado,
        error=error,
        form=form,
        scenarios=SCENARIOS,
    )


def _parsear_subredes_form(form) -> list[dict]:
    nombres = form.getlist("subred_nombre")
    hosts_list = form.getlist("subred_hosts")
    subredes = []
    for nombre, hosts in zip(nombres, hosts_list):
        nombre = nombre.strip()
        hosts = hosts.strip()
        if not nombre and not hosts:
            continue
        if not hosts:
            raise ValueError(f"Indique hosts para la subred '{nombre or 'sin nombre'}'.")
        subredes.append({"nombre": nombre or "Subred", "hosts": int(hosts)})
    return subredes


@app.route("/vlsm", methods=["GET", "POST"])
def vlsm():
    resultado = None
    error = None
    form = {
        "red_base": "192.168.1.0",
        "prefijo": "24",
        "subredes": [
            {"nombre": "Servidores", "hosts": 50},
            {"nombre": "Impresoras", "hosts": 10},
        ],
    }

    scenario_id = request.args.get("scenario")
    if scenario_id and request.method == "GET":
        esc = obtener_escenario(scenario_id)
        if esc:
            form["red_base"] = esc["red_base"]
            form["prefijo"] = str(esc["prefijo"])
            form["subredes"] = esc["subredes"]

    if request.method == "POST":
        form["red_base"] = request.form.get("red_base", "").strip()
        form["prefijo"] = request.form.get("prefijo", "").strip()
        try:
            subredes = _parsear_subredes_form(request.form)
            if not subredes:
                raise ValueError("Debe indicar al menos una subred con hosts.")
            form["subredes"] = subredes
            prefijo = int(form["prefijo"])
            resultado = calcular_vlsm(form["red_base"], prefijo, subredes)
        except ValueError as exc:
            error = str(exc)

    return render_template(
        "vlsm.html",
        resultado=resultado,
        error=error,
        form=form,
        scenarios=SCENARIOS,
    )


if __name__ == "__main__":
    app.run(debug=True)
