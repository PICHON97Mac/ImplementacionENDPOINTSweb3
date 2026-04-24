from flask import Flask, jsonify, request
from flask_mysqldb import MySQL
from flask_cors import CORS 

app = Flask(__name__)
CORS(app) 

# Configuración de la BD
app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "root"
app.config['MYSQL_PASSWORD'] = ""
app.config['MYSQL_DB'] = "tienda_db"

mysql = MySQL(app)

# --- ENDPOINTS ---

@app.route('/')
def inicio():
    return "Servidor de Tienda Online Funcionando 🚀"

# Endpoint para listar categorías
@app.route('/categorias', methods=['GET'])
def listar_categorias():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, nombre FROM categoria")
    datos = cursor.fetchall()
    
    # Convertimos las tuplas en una lista de diccionarios
    resultado = [{"id": f[0],
                  "nombre": f[1]}
                  for f in datos]
    
    cursor.close()
    return jsonify(resultado)   

# Endpoint para listar productos 
@app.route('/productos', methods=['GET'])
def lista_productos():
    cursor = mysql.connection.cursor()
   
    sql = """
        SELECT p.id, p.nombre, p.precio, p.stock, c.nombre 
        FROM producto p
        INNER JOIN categoria c ON p.categoria_id = c.id
    """
    cursor.execute(sql)
    datos = cursor.fetchall()

    productos = []
    for fila in datos:
        productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": float(fila[2]), 
            "stock": fila[3],
            "categoria_id": fila[4] 
        })
    
    cursor.close()
    return jsonify(productos)


@app.route('/producto/mascaro', methods=['GET'])
def Producto_mas_caro():
    cursor = mysql.connection.cursor()
    sql = """
        Select p.id, p.nombre, p.precio, p.stock, c.nombre 
        from  producto p
        INNER JOIN categoria c On p.categoria_id = c.id
        where precio = (Select MAX(precio) from producto)
    """
    cursor.execute(sql)
    datos = cursor.fetchall()

    Productos = []
    for fila in datos:
        Productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": float(fila[2]),
            "stock": fila[3],
            "categoria_id": fila[4]
        })
    cursor.close()
    return jsonify(Productos)

@app.route('/producto/pocostock', methods=['GET'])
def producto_poco_stock():
    cursor =mysql.connection.cursor()
    sql = """
        select p.id, p.nombre, p.precio, p.stock, c.nombre
        from producto p
        INNER JOIN categoria c ON p.categoria_id = c.id
        where stock = (select MIN(stock) from producto)
    """
    cursor.execute(sql)
    datos = cursor.fetchall()

    Productos=[]
    for fila in datos:
        Productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": float(fila[2]),
            "stock": fila[3],
            "categoria": fila[4]
        })
    cursor.close()
    return jsonify(Productos)



@app.route('/producto/porcategoria', methods=['GET'])
def producto_por_categoria():

    cursor = mysql.connection.cursor()
    sql = """
        SELECT c.nombre, COUNT(*) AS Cantidad 
        FROM producto p
        INNER JOIN categoria c ON p.categoria_id = c.id
        GROUP BY p.categoria_id
    """

    cursor.execute(sql)
    datos = cursor.fetchall()

    Productos =[]
    for fila in datos:
        Productos.append({
        
        "categoria": fila[0],
        "cantidad": fila[1]
        
    })
    cursor.close()
    return jsonify(Productos)




if __name__ == '__main__':
    app.run(debug=True, port=5000)