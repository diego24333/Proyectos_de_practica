from flask import Flask, render_template, request
import random
datos_aleatorios=["SEGA originalmente se dedicaba a fabricar máquinas recreativas y tragamonedas.",
    "Sonic the Hedgehog debutó en 1991.",
    "La Mega Drive también fue conocida como Genesis en Norteamérica.",
    "Dreamcast fue la última consola doméstica de SEGA.",
    "Sonic fue creado para competir con la popularidad de Mario.",
    "SEGA lanzó la consola Saturn en 1994 en Japón.",
    "La mascota original de SEGA antes de Sonic fue Alex Kidd.",
    "SEGA significa Service Games.",
    "Virtua Fighter fue uno de los primeros juegos de lucha en utilizar gráficos 3D poligonales.",
    "Total War es una de las franquicias de estrategia más reconocidas de SEGA."]
app=Flask(__name__)

@app.route("/")
def inicio():
    return render_template("Sega_pagina.html")

@app.route("/DATO", methods=["GET"] )
def dato_enviar():
    dato_enviado=random.choice(datos_aleatorios)
    return render_template("Sega_pagina.html", dato=dato_enviado)
@app.route("/Calculadora", methods=["POST"])
def calcular():
    hoy=2026
    a=int(request.form.get("Resta"))
    solucion=hoy-a
    return render_template("Sega_pagina.html", result=solucion)



app.run(debug=True)
