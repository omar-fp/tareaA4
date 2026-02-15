from flask import Flask, render_template, request, redirect, url_for
import controlador

app = Flask(__name__)

# Ruta para mostrar el formulario de agregar juego
@app.route("/agregar_juego")
def formulario_agregar_juego():
    return render_template("agregar_juego.html")

# Ruta para guardar juego
@app.route("/guardar_juego", methods=["POST"])
def guardar_juego():
    nombre = request.form["nombre"]
    descripcion = request.form["descripcion"]
    precio = request.form["precio"]
    controlador.insertar_juego(nombre, descripcion, precio)
    return redirect("/juegos")

# Pantalla Principal que nos sirve para listar
@app.route("/")
@app.route("/juegos")
def juegos():
    juegos = controlador.obtener_juegos()
    return render_template("juegos.html", juegos=juegos)

# Ruta para eliminar juego
@app.route("/eliminar_juego", methods=["POST"])
def eliminar_juego():
    controlador.eliminar_juego(request.form["id"])
    return redirect("/juegos")

# Ruta para editar juego
@app.route("/formulario_editar_juego/<int:id>")
def editar_juego(id):
    juego = controlador.obtener_juego_por_id(id)
    return render_template("editar_juego.html", juego=juego)

# Ruta para actualizar juego
@app.route("/actualizar_juego", methods=["POST"])
def actualizar_juego():
    id = request.form["id"]
    nombre = request.form["nombre"]
    descripcion = request.form["descripcion"]
    precio = request.form["precio"]
    controlador.actualizar_juego(nombre, descripcion, precio, id)
    return redirect("/juegos")

# Iniciar la app
# Esta parte nuevamente se me olvidó que debe llevar
if __name__ == "__main__":
    app.run(port=8000, debug=True)