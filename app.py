from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/calcular", methods=["POST"])
def calcular():

    focos = int(request.form["focos"])
    tv = int(request.form["tv"])
    electro = int(request.form["electro"])

    consumo = focos * 10 + tv * 50 + electro * 100

    if consumo > 500:
        mensaje = "Tu consumo es alto"
    else:
        mensaje = "Tu consumo es normal"

    return render_template(
        "index.html",
        consumo=consumo,
        mensaje=mensaje
    )


if __name__ == "__main__":
    app.run(debug=True)
