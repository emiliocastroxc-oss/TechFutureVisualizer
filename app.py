from flask import Flask, render_template, request
from functools import reduce

app = Flask(__name__)


tecnologias = {
    "Inteligencia Artificial": {
        "Educacion": 8,
        "Salud": 9,
        "Empleo": 7,
        "Economia": 9
    },
    "Internet de las Cosas": {
        "Educacion": 7,
        "Salud": 8,
        "Empleo": 6,
        "Economia": 8
    },
    "Realidad Virtual": {
        "Educacion": 9,
        "Salud": 7,
        "Empleo": 6,
        "Economia": 7
    },
    "Blockchain": {
        "Educacion": 6,
        "Salud": 7,
        "Empleo": 8,
        "Economia": 9
    }
}


def calcular_total(valores):
    return reduce(lambda x, y: x + y, valores)


def simular_futuro(total, años):
    tasa_crecimiento = 0.1
    return round(total * ((1 + tasa_crecimiento) ** años), 2)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None

    if request.method == "POST":
        tecnologia = request.form["tecnologia"]
        impactos = tecnologias[tecnologia]

        total = calcular_total(impactos.values())
        futuro_5 = simular_futuro(total, 5)
        futuro_10 = simular_futuro(total, 10)

        if futuro_10 > 50:
            conclusion = "Impacto extremadamente alto y transformador."
        elif futuro_10 > 35:
            conclusion = "Impacto significativo con cambios estructurales."
        else:
            conclusion = "Impacto moderado con crecimiento progresivo."

        resultado = {
            "tecnologia": tecnologia,
            "impactos": impactos,
            "total": total,
            "futuro_5": futuro_5,
            "futuro_10": futuro_10,
            "conclusion": conclusion
        }

    return render_template("index.html", tecnologias=tecnologias.keys(), resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)