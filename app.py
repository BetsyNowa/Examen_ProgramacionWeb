from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

def formato_pesos(valor):
    return f"${int(round(valor)):,}".replace(",", ".")

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = None
    total_sin_descuento = None
    descuento = None
    total_pagar = None
    error = None

    if request.method == 'POST':
        try:
            nombre = request.form['nombre'].strip()
            edad = int(request.form['edad'])
            cantidad = int(request.form['cantidad'])

            total_bruto = cantidad * PRECIO_TARRO

            if 18 <= edad <= 30:
                porcentaje_descuento = 0.15
            elif edad > 30:
                porcentaje_descuento = 0.25
            else:
                porcentaje_descuento = 0

            monto_descuento = total_bruto * porcentaje_descuento
            monto_final = total_bruto - monto_descuento

            total_sin_descuento = formato_pesos(total_bruto)
            descuento = formato_pesos(monto_descuento)
            total_pagar = formato_pesos(monto_final)

        except ValueError:
            error = "Debes ingresar valores numéricos válidos en edad y cantidad."

    return render_template(
        'ejercicio1.html',
        nombre=nombre,
        total_sin_descuento=total_sin_descuento,
        descuento=descuento,
        total_pagar=total_pagar,
        error=error
    )

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None

    if request.method == 'POST':
        usuario = request.form['usuario'].strip().lower()
        password = request.form['password'].strip()

        if usuario == 'juan' and password == 'admin':
            mensaje = "Bienvenido Administrador Juan"
        elif usuario == 'pepe' and password == 'user':
            mensaje = "Bienvenido Usuario Pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)