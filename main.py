# TA_3 - Programación Web - Aplicación Flask
# Alumno: Huber Huanay
from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)


def calcular_promedio(nota1, nota2, nota3):
    """Devuelve el promedio de las 3 notas con un decimal."""
    return round((nota1 + nota2 + nota3) / 3, 1)


def obtener_estado(promedio, asistencia):
    """Aprobado solo si promedio >= 40 Y asistencia >= 75."""
    if promedio >= 40 and asistencia >= 75:
        return "APROBADO"
    return "REPROBADO"


def nombre_mas_largo(nombres):
    """Devuelve el nombre con más letras y su cantidad de caracteres."""
    mayor = nombres[0]
    for nombre in nombres:
        if len(nombre) > len(mayor):
            mayor = nombre
    return mayor, len(mayor)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/inicio')
def inicio():
    # Redirección: /inicio lleva al menú principal
    return redirect(url_for('index'))


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])
        except (KeyError, ValueError):
            abort(400)  # datos faltantes o no numéricos

        if not all(10 <= n <= 70 for n in (nota1, nota2, nota3)):
            return render_template('ejercicio1.html', error="Las notas deben estar entre 10 y 70.")
        if not 0 <= asistencia <= 100:
            return render_template('ejercicio1.html', error="La asistencia debe estar entre 0 y 100.")

        promedio = calcular_promedio(nota1, nota2, nota3)
        estado = obtener_estado(promedio, asistencia)
        return render_template('ejercicio1.html', promedio=promedio, estado=estado)
    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombres = [request.form.get('nombre1', '').strip(),
                   request.form.get('nombre2', '').strip(),
                   request.form.get('nombre3', '').strip()]
        if '' in nombres:
            abort(400)  # falta algún nombre
        if len(set(n.lower() for n in nombres)) < 3:
            return render_template('ejercicio2.html', error="Debe ingresar 3 nombres diferentes.")

        nombre, cantidad = nombre_mas_largo(nombres)
        return render_template('ejercicio2.html', nombre=nombre, cantidad=cantidad)
    return render_template('ejercicio2.html')


@app.errorhandler(400)
def solicitud_incorrecta(error):
    return render_template('error.html'), 400


if __name__ == '__main__':
    app.run(debug=True)
