
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Ruta para la página principal
@app.route('/')
def index():
    return render_template('index.html')

# Ruta para mostrar el formulario del Ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Obtener datos del formulario
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])

        # Cálculos
        precio_por_tarro = 9000
        total_sin_descuento = tarros * precio_por_tarro

        # Determinar descuento según la edad
        if 18 <= edad <= 30:
            descuento = 0.15
        elif edad > 30:
            descuento = 0.25
        else:
            descuento = 0.0

        monto_descuento = total_sin_descuento * descuento
        total_con_descuento = total_sin_descuento - monto_descuento

        # Renderizar la página de resultados
        return render_template(
            'resultado.html',
            nombre=nombre,
            total_sin_descuento=total_sin_descuento,
            total_con_descuento=total_con_descuento,
            descuento_aplicado=int(descuento * 100)
        )

    # Si es GET, mostrar el formulario vacío
    return render_template('ejercicio1.html')

# Ruta para mostrar el formulario del Ejercicio 2
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # Obtener datos del formulario
        username = request.form['username']
        password = request.form['password']

        # Diccionario de usuarios registrados
        usuarios = {
            "juan": {"password": "admin", "rol": "administrador"},
            "pepe": {"password": "user", "rol": "usuario"}
        }

        # Validar credenciales
        if username in usuarios and usuarios[username]['password'] == password:
            mensaje = f"Bienvenido {usuarios[username]['rol']} {username}"
            es_error = False
        else:
            mensaje = "Usuario o contraseña incorrectos"
            es_error = True

        return render_template('resultado.html', mensaje=mensaje, es_error=es_error)

    # Si es GET, mostrar el formulario vacío
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)
