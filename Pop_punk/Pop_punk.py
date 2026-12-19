from flask import Flask, render_template, request, redirect
import random
app = Flask(__name__)

preguntas = {
    "¿En qué año lanzó Green Day el álbum Dookie?": "1994",
    "¿Cómo se llama el bajista de Blink-182?": "Mark Hoppus",
    "¿Qué banda lanzó la canción In Too Deep?": "Sum 41",
    "¿Cómo se llama el álbum de Green Day que contiene Holiday?": "American Idiot",
    "¿De qué país es originaria la banda The Offspring?": "Estados Unidos",
    "¿Cómo se llama el vocalista de My Chemical Romance?": "Gerard Way",
    "¿Qué banda interpreta la canción Ocean Avenue?": "Yellowcard",
    "¿En qué año se formó Blink-182?": "1992",
    "¿Qué banda lanzó el álbum Riot!?": "Paramore",
    "¿Cómo se llama el vocalista de Simple Plan?": "Pierre Bouvier"
}
puntos=0
lista_preguntas=list(preguntas.keys())

@app.route('/')
def inicio():
    return render_template("pop_punk.html")
@app.route("/Historia")
def history():
    return render_template("Historia.html")
@app.route("/Bandas")
def band():
    return render_template("Bandas.html")
@app.route("/quizz", methods=["GET","POST"])
def quizz():
    global puntos
    
    

    if request.method=="POST":
        pregunta_recibida = request.form.get("pregunta")
        respuesta_usuario=request.form.get("respuesta").lower().strip()
        respuesta_correcta=preguntas[pregunta_recibida].lower().strip()
        
        if respuesta_usuario==respuesta_correcta:
            puntos+=1
    if len(lista_preguntas) == 0:
        return redirect("/result")
    
    pregunta=random.choice(lista_preguntas)
    lista_preguntas.remove(pregunta)
    

    return render_template("cuestionario.html", pregu=pregunta)
@app.route("/result")
def resultados():
    puntaje=puntos
    if puntaje < 5:
        rol="Un poco !Posser¡"
    else:
        rol="Felicidades, eres un poppunker"
    
    return render_template("result.html",puntos=puntaje, rol=rol)


app.run(debug=True)
