import json
from flask import Flask, render_template, request, redirect, url_for, session

# --- 1. DEFINICIÓN DE CLASES (Traducción de tu UML) ---

class Platillo:
    def __init__(self, id_platillo, nombre, descripcion, precio, categoria):
        self.id_platillo = id_platillo
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.categoria = categoria

class Cliente:
    def __init__(self, id_cliente, nombre, correo, direccion):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo
        self.direccion = direccion
        # historial_pedidos se manejaría con funciones, no directamente aquí

# --- 2. FUNCIONES CRUD (Para manejar los archivos JSON) ---

def cargar_datos(archivo):
    """Carga datos desde un archivo JSON."""
    try:
        with open(f'data/{archivo}', 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_datos(archivo, datos):
    """Guarda datos en un archivo JSON."""
    with open(f'data/{archivo}', 'w', encoding='utf-8') as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def agregar_cliente(cliente):
    """Agrega un nuevo cliente al JSON."""
    clientes = cargar_datos('clientes.json')
    clientes.append(cliente.__dict__) # Convertimos el objeto a diccionario
    guardar_datos('clientes.json', clientes)

# --- 3. CONFIGURACIÓN DE FLASK (Para la parte web) ---

app = Flask(__name__)
app.secret_key = 'esto-es-una-clave-muy-secreta' # Puedes poner cualquier texto aquí

# --- 4. RUTAS DE LA APLICACIÓN WEB ---

@app.route('/')
def mostrar_menu():
    """Página principal que muestra el menú de platillos."""
    platillos = cargar_datos('platillos.json')
    return render_template('index.html', platillos=platillos)

@app.route('/registro')
def formulario_registro():
    """Muestra el formulario para registrar un nuevo cliente."""
    return render_template('registro.html')

@app.route('/registrar_cliente', methods=['POST'])
def registrar_cliente():
    """Procesa los datos del formulario de registro."""
    # Recolectamos los datos del formulario
    nombre = request.form['nombre']
    correo = request.form['correo']
    direccion = request.form['direccion']
    
    # main.py (añade esta función)

@app.route('/agregar_al_carrito/<int:platillo_id>')
def agregar_al_carrito(platillo_id):
    # Si no hay un carrito en la sesión, créalo como un diccionario vacío.
    if 'carrito' not in session:
        session['carrito'] = {}

    # Convierte el ID a string para usarlo como clave en el JSON de la sesión.
    id_str = str(platillo_id)

    # Si el platillo ya está en el carrito, aumenta su cantidad. Si no, añádelo con cantidad 1.
    if id_str in session['carrito']:
        session['carrito'][id_str] += 1
    else:
        session['carrito'][id_str] = 1
    
    # Marca la sesión como modificada para asegurar que se guarde.
    session.modified = True

    # Redirige al usuario de vuelta al menú principal.
    return redirect(url_for('mostrar_menu'))

    # Creamos un nuevo objeto Cliente
    # Lógica simple para el ID: tomar el último ID y sumarle 1
    clientes = cargar_datos('clientes.json')
    nuevo_id = len(clientes) + 1
    
    nuevo_cliente = Cliente(id_cliente=nuevo_id, nombre=nombre, correo=correo, direccion=direccion)

    # Guardamos el nuevo cliente en el JSON
    agregar_cliente(nuevo_cliente)

    # Redirigimos al usuario a la página principal
    return redirect(url_for('mostrar_menu'))

# --- 5. INICIAR LA APLICACIÓN ---

if __name__ == '__main__':
    app.run(debug=True)

    
# main.py
app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_muy_dificil_de_adivinar' # ¡Cámbiala por cualquier cosa!

# main.py (añade esta nueva ruta)

from flask import session # Asegúrate de importar session al principio

@app.route('/agregar_al_carrito/<int:platillo_id>')
def agregar_al_carrito(platillo_id):
    # 1. Si no hay un carrito en la sesión, créalo como un diccionario vacío.
    if 'carrito' not in session:
        session['carrito'] = {}

    # 2. Convierte el ID a string para usarlo como clave en el JSON de la sesión.
    id_str = str(platillo_id)

    # 3. Si el platillo ya está en el carrito, aumenta su cantidad. Si no, añádelo con cantidad 1.
    if id_str in session['carrito']:
        session['carrito'][id_str] += 1
    else:
        session['carrito'][id_str] = 1
    
    # Marca la sesión como modificada para asegurar que se guarde.
    session.modified = True

    # Redirige al usuario de vuelta al menú principal.
    return redirect(url_for('mostrar_menu'))

# main.py (añade esta nueva ruta)

@app.route('/carrito')
def mostrar_carrito():
    if 'carrito' not in session or not session['carrito']:
        # Si no hay carrito o está vacío, muestra un mensaje.
        return render_template('carrito.html', items_carrito=[], total=0)

    # Carga todos los platillos para poder buscar los detalles.
    platillos = cargar_datos('platillos.json')
    
    # Prepara una lista de los platillos que están en el carrito.
    items_en_carrito = []
    total_pedido = 0

    for id_str, cantidad in session['carrito'].items():
        # Busca el platillo completo usando su ID.
        for platillo in platillos:
            if str(platillo['id_platillo']) == id_str:
                subtotal = platillo['precio'] * cantidad
                items_en_carrito.append({
                    'nombre': platillo['nombre'],
                    'precio': platillo['precio'],
                    'cantidad': cantidad,
                    'subtotal': subtotal
                })
                total_pedido += subtotal
                break # Salimos del bucle interno una vez encontrado el platillo.
    
    return render_template('carrito.html', items_carrito=items_en_carrito, total=total_pedido)

# main.py (añade esta nueva ruta)
import datetime # Importa el módulo de fecha y hora al principio del archivo

@app.route('/realizar_pedido')
def realizar_pedido():
    if 'carrito' not in session or not session['carrito']:
        # No se puede hacer un pedido con un carrito vacío.
        return redirect(url_for('mostrar_menu'))

    # (Versión simplificada: asumimos que el cliente es el ID 1.
    # En una app real, tendrías un sistema de login para saber qué cliente es.)
    cliente_id_actual = 1 

    pedidos = cargar_datos('pedidos.json')
    nuevo_id_pedido = len(pedidos) + 1

    # Crea el objeto del nuevo pedido
    nuevo_pedido = {
        "id_pedido": nuevo_id_pedido,
        "id_cliente": cliente_id_actual,
        "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "platillos": session['carrito'], # Guarda el diccionario de platillos y cantidades
        "estado": "Recibido"
        # El total se puede calcular al mostrarlo, o guardarlo aquí.
    }

    pedidos.append(nuevo_pedido)
    guardar_datos('pedidos.json', pedidos)

    # Limpia el carrito de la sesión.
    session.pop('carrito', None)

    # (Opcional pero recomendado) Muestra un mensaje de éxito.
    # Para esto se usa `flash`, que es un poco más avanzado.
    # Por ahora, solo redirigimos.
    return redirect(url_for('pagina_de_gracias'))

@app.route('/gracias')
def pagina_de_gracias():
    return "<h1>¡Gracias por tu pedido!</h1><p>Lo estamos preparando.</p><a href='/'>Volver al menú</a>"

@app.route('/carrito')
def mostrar_carrito():
    
    if 'carrito' not in session or not session['carrito']:
      return render_template('carrito.hmtl', items_carrito=[], total=0)
   
    
    # Lista completa de platillos por ID
    platillos = cargar_datos('platillos.json')
    items_en_carrito = []
    total_pedido = 0
