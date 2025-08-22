from flask import Blueprint, render_template, request, redirect, url_for
from Backend.Models.producto import Producto

producto_bp = Blueprint('producto', __name__)

@producto_bp.route('/')
def listar():
    productos = Producto.obtener_todos()
    return render_template('productos.html', productos=productos)

@producto_bp.route('/agregar', methods=['POST'])
def agregar():
    nombre = request.form['nombre']
    precio = float(request.form['precio'])
    cantidad = int(request.form['cantidad'])
    nuevo_producto = Producto(nombre=nombre, precio=precio, cantidad=cantidad)
    nuevo_producto.guardar()
    return redirect(url_for('producto.listar'))

@producto_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    if request.method == 'GET':
        producto = Producto.obtener_por_id(id)
        return render_template('editar_producto.html', producto=producto)
    else:
        nombre = request.form['nombre']
        precio = float(request.form['precio'])
        cantidad = int(request.form['cantidad'])
        producto = Producto(id=id, nombre=nombre, precio=precio, cantidad=cantidad)
        producto.actualizar()
        return redirect(url_for('producto.listar'))

@producto_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    Producto.eliminar(id)
    return redirect(url_for('producto.listar'))
