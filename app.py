from flask import Flask, request, render_template, jsonify
import sqlite3
import os
import json
from datetime import datetime

app = Flask(__name__)

# Configuración de la base de datos
DATABASE_PATH = 'database/consultas.db'

def init_db():
    """Inicializa la base de datos con algunas tablas de ejemplo"""
    if not os.path.exists('database'):
        os.makedirs('database')
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Crear tabla de usuarios de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Usuarios (
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL UNIQUE,
            password TEXT NOT NULL,
            direccion TEXT,
            telefono INTEGER UNIQUE,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            
        )
    ''')

    # Crear tabla de comentarios de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Comentarios (
            id_comentario INTEGER PRIMARY KEY AUTOINCREMENT,
            contenido TEXT NOT NULL,
            calificacion INTEGER CHECK (calificacion >= 1 AND calificacion <= 10),
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Crear tabla de productos de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Producto (
            id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
            electrodomésticos TEXT,
            deportes TEXT,
            ropa TEXT,
            video_juegos TEXT,
            herramientas TEXT,
            juguetes TEXT,
            accesorios TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Crear tabla de notificaciones de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Notificaciones (
            id_notificacion INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_notificacion TEXT NOT NULL,
            mensaje TEXT NOT NULL,
            id_usuario INTEGER,
            leido BOOLEAN DEFAULT FALSE,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_usuario) REFERENCES Usuarios (id_usuario)
        )
    ''')

    # Crear tabla de envios de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Envios (
            id_envio INTEGER PRIMARY KEY AUTOINCREMENT,
            direccion_envio varchar NOT NULL,
            fecha_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            estado_envio varchar NOT NULL,
            id_usuario INTEGER,
            FOREIGN KEY (id_usuario) REFERENCES Usuarios (id_usuario)
        )
    ''')

    # Crear tabla de MetodoPago de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS MetodoPago (
            id_metodo_pago INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_banco varchar NOT NULL,
            tipo_cuenta varchar NOT NULL,
            tipo_tarjeta varchar NOT NULL,
            id_usuario INTEGER,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_usuario) REFERENCES Usuarios (id_usuario)
        )
    ''')

    # # Crear tabla de productos de ejemplo
    # cursor.execute('''
    #     CREATE TABLE IF NOT EXISTS productos (
    #         id INTEGER PRIMARY KEY AUTOINCREMENT,
    #         nombre TEXT NOT NULL,
    #         precio REAL NOT NULL,
    #         categoria TEXT,
    #         stock INTEGER DEFAULT 0
    #     )
    # ''')
    
    # # Crear tabla de ventas de ejemplo
    # cursor.execute('''
    #     CREATE TABLE IF NOT EXISTS ventas (
    #         id INTEGER PRIMARY KEY AUTOINCREMENT,
    #         usuario_id INTEGER,
    #         producto_id INTEGER,
    #         cantidad INTEGER,
    #         fecha_venta DATETIME DEFAULT CURRENT_TIMESTAMP,
    #         FOREIGN KEY (usuario_id) REFERENCES usuarios (id),
    #         FOREIGN KEY (producto_id) REFERENCES productos (id)
    #     )
    # ''')
    
    # Insertar datos de ejemplo si no existen
    cursor.execute('SELECT COUNT(*) FROM Usuarios')
    if cursor.fetchone()[0] == 0:
        usuarios_ejemplo = [
            ("juan", "juancho@gmail.com", "j_123", "cl 13 #2-10", 3232593051),
            ("maria", "mariagonzalez@gmail.com", "maria_2024", "cra 5 #10-22", 3104567890),
            ("carlos", "carlitos@hotmail.com", "car123", "cl 8 #6-33", 3207896541),
            ("laura", "laurita22@gmail.com", "lau_ita5", "cra 9 #7-12", 3119874562),
            ("andres", "andresito@gmail.com", "and890", "cl 12 #4-19", 3162587410),
            ("valentina", "vale97@yahoo.com", "vale_321", "cra 11 #3-15", 3126549870),
            ("sebastian", "sebas@gmail.com", "seb990", "cl 9 #8-27", 3184563217),
            ("camila", "camila123@gmail.com", "cami777", "cra 7 #11-45", 3142589630),
            ("daniel", "dani@hotmail.com", "dan_2025", "cl 15 #9-60", 3157896542),
            ("paula", "pauli@gmail.com", "paula_88", "cra 6 #13-70", 3109632584),
            ("felipe", "pipe@gmail.com", "feli_300", "cl 10 #5-18", 3197418526),
            ("diana", "dianis@gmail.com", "dia_444", "cra 8 #14-90", 3136547890),
            ("santiago", "santi23@gmail.com", "san_111", "cl 7 #2-22", 3178529631),
            ("alejandra", "aleja@gmail.com", "ale_500", "cra 4 #12-34", 3129631478),
            ("julian", "julian12@gmail.com", "juli_654", "cl 16 #10-55", 3107894561),
            ("karla", "karlita@gmail.com", "kar_707", "cra 3 #15-88", 3189632587),
            ("mateo", "mateo@hotmail.com", "mat222", "cl 6 #4-20", 3201478523),
            ("sofia", "sofi@gmail.com", "sof369", "cra 10 #9-44", 3167894125),
            ("diego", "dieguito@gmail.com", "die_999", "cl 11 #3-77", 3196542587),
            ("isabela", "isabelita@gmail.com", "isa555", "cra 12 #5-99", 3124785963),
            ("marco", "marco123@gmail.com", "mar_333", "cl 14 #6-12", 3174568521),
            ("natalia", "nati@gmail.com", "nat_101", "cra 2 #7-80", 3145896320),
            ("ricardo", "ricky@gmail.com", "ric_666", "cl 5 #1-90", 3158749632),
            ("angela", "angelita@gmail.com", "ang_147", "cra 13 #8-30", 3114567893),
            ("tomás", "tomasito@gmail.com", "tom_852", "cl 9 #11-25", 3108745962)
        ]
        cursor.executemany('INSERT INTO Usuarios (user_name, email, password, direccion , telefono) VALUES (?, ?, ?, ?, ?)', usuarios_ejemplo)
        
        # Insertar datos de ejemplo si no existen
    cursor.execute('SELECT COUNT(*) FROM Comentarios')
    if cursor.fetchone()[0] == 0:
        Comentarios_ejemplo = [
            ("me gusta", 10),
            ("Excelente servicio", 10),
            ("Muy bueno", 9),
            ("Regular atención", 7),
            ("No me gustó", 4),
            ("Perfecto el Producto", 10),
            ("Podría mejorar", 6),
            ("Demasiado lento", 3),
            ("Excelente calidad", 9),
            ("Buena experiencia", 8),
            ("Mala la plataforma", 5),
            ("Rápido y confiable", 9),
            ("No cumplió mis expectativas", 4),
            ("Todo salió bien", 8),
            ("Muy buena la calidad", 10),
            ("Faltó organización", 6),
            ("Increíble experiencia", 10),
            ("Aceptable", 7),
            ("Pésimo el productos", 2),
            ("Muy recomendado", 9),
            ("Cumplió lo prometido", 8),
            ("No lo recomiendo", 3),
            ("Buena relación calidad-precio", 9),
            ("Excelente fue confiable", 10),
            ("Demasiado caro", 5),
            ("Volvería sin dudar", 10)
        ]
        cursor.executemany('INSERT INTO Comentarios (contenido, calificacion) VALUES (?, ?)', Comentarios_ejemplo)
        
        # Insertar datos de ejemplo si no existen
    cursor.execute('SELECT COUNT(*) FROM Producto')
    if cursor.fetchone()[0] == 0:
        producto_ejemplo = [
            ("nevera","tiro al blanco","camisa de botones","warzone","martillo de madera","latigo","gorra"),
            ("microondas", "patinaje en hielo", "pantalón de tela","fortnite", "destornillador de pala", "mastil", "pulsera de oro"),
            ("lavadora","gimnasia","enteriso","valorant","taladro de tornillos","lego","reloj"),
            ("secadora","crosfit","camisilla","roblox","motosierra","muñeca","anillo de plata"),
            ("plancha","ajedrez","short","call of duty","destornillador de estria","pelota","collar de perlas"),
            ("cafetera","boliche","chaqueta de cuero","call of duty II","martillo de hierro","cocinita","pulsera de caucho"),
            ("licuadora","judo","camiseta polo","call of duty III","llave hallen","hot weels","aretes grandes"),
            ("aspiradora","taekwondo","pantaloneta deportiva","moden walfare","medidor","oso","gafas de sol"),
            ("ventilador","tenis de mesa","vestido de cuero","operacion7","cortafrio","pistola de agua","bufanda de lana"),
            ("lampara","esgrima","abrigo de lana","fifa 25","segueta","pistola de dardos","sombrero de cuero"),
            ("proyector","yoga","chaleco","fifa 24","cúter","pistola de balines","guantes de boxeo"),
            ("congelador","escalada","sudadera","fifa 23","llaves numeradas","hidrogel","correa"),
            ("batidora","hockey","pijama","fifa 22","martillo de plasticos","barco a control remoto","pendientes de oro"),
            ("soplador","fútbol","camisa","pes 20","cincel","sirenita","pircing"),
            ("pulidora","patinaje","pantalón","pes 21","sierra","barnie","pulsera"),
            ("calefactor","voleibol","traje","pes 22","llave inglesa","tren","anillo"),
            ("extractor","rugby","blased","pes 23","alicate","robot","collar"),
            ("deshumidificador","tenis","falda","pes 24","cinta métrica","oso","aretes"),
            ("purificador","natación","blusa","fall guys","serrucho","dron","gafas"),
            ("aire acondicionado","basketball","medias","gta v","cúter","camión","bufanda"),
            ("calentador","ciclismo","chaqueta","gta Iv","destornillador","avión","sombrero"),
            ("air frier","boxeo","camiseta","gta III","martillo","puzzle","guantes"),
            ("horno","golf","pantaloneta","gta II","taladro","barco","cinturón"),
            ("tostadora","surf","vestido"," grand the fauto","cerrucho","barbie","pendientes"),
            ("freidora","karate","abrigo","minecraft","llave inglesa","carro","cadena")

        ]
        cursor.executemany('INSERT INTO Producto (electrodomésticos, deportes, ropa, video_juegos, herramientas, juguetes, accesorios) VALUES (?, ?, ?, ?, ?, ?, ?)', producto_ejemplo)
        
        # Insertar datos de ejemplo si no existen
    cursor.execute('SELECT COUNT(*) FROM Notificaciones')
    if cursor.fetchone()[0] == 0:
        Notificaciones_ejemplo = [
            ("info","Tu perfil fue actualizado correctamente."),
            ("alerta","Has alcanzado el límite de transferencias diarias."),
            ("advertencia","Tu sesión está por expirar."),
            ("error","No se pudo conectar al servidor."),
            ("exito","Pago realizado con éxito."),
            ("recordatorio","Tienes una cita mañana a las 9:00 a.m."),
            ("sistema","Actualización completada."),
            ("seguridad","Inicio de sesión desde un nuevo dispositivo."),
            ("promocion","Aprovecha el 20 porciento de descuento en tu próxima compra."),
            ("soporte","Tu solicitud ha sido recibida y está en proceso."),
            ("urgente","Actividad sospechosa detectada en tu cuenta."),
            ("confirmacion","Confirma tu dirección de correo electrónico."),
            ("actualizacion","Se agregó una nueva función al panel de usuario."),
            ("recomendacion","Te sugerimos actualizar tu contraseña regularmente."),
            ("evento","Tienes un nuevo evento en tu calendario."),
            ("recordatorio_pago","Tu factura vence en tres días."),
            ("bienvenida","Gracias por registrarte, disfruta de nuestros servicios."),
            ("noticia","Nuevo comunicado disponible en la plataforma."),
            ("mantenimiento","El sistema estará en mantenimiento esta noche."),
            ("agradecimiento","Gracias por tu preferencia."),
            ("encuesta","Tu opinión es importante, participa en nuestra encuesta."),
            ("envio","Tu pedido ha sido despachado correctamente."),
            ("renovacion","Tu suscripción se renovará automáticamente mañana."),
            ("suspension","Tu cuenta fue suspendida temporalmente por inactividad."),
            ("verificacion","Se requiere verificar tu identidad para continuar.")

        ]
        cursor.executemany('INSERT INTO Notificaciones (tipo_notificacion,mensaje) VALUES (?, ?)', Notificaciones_ejemplo)

        # Insertar datos de ejemplo si no existen
    cursor.execute('SELECT COUNT(*) FROM MetodoPago')
    if cursor.fetchone()[0] == 0:
        Metodos_Pago_ejemplo = [
            ("bancolombia", "ahorros", "credito"),
            ("davivienda", "credito", "debito"),
            ("bogota", "ahorros", "mixtas"),
            ("gnb sudameris", "credito", "revolving"),
            ("citibank", "ahorros", "prepago"),
            ("agrario", "credito", "credito"),
            ("occidente", "ahorros", "debito"),
            ("bbva", "credito", "mixtas"),
            ("btg pactual", "ahorros", "revolving"),
            ("mundo mujer", "credito", "prepago"),
            ("caja social", "ahorros", "credito"),
            ("itau", "credito", "debito"),
            ("falabella", "ahorros", "mixtas"),
            ("santander", "credito", "revolving"),
            ("bancamia", "ahorros", "prepago"),
            ("mibanco", "credito", "credito"),
            ("popular", "ahorros", "debito"),
            ("finandina", "credito", "mixtas"),
            ("union", "ahorros", "revolving"),
            ("w", "credito", "prepago"),
            ("serfinanza", "ahorros", "credito"),
            ("coopcentral", "credito", "debito"),
            ("scotibank colpatria", "ahorros", "mixtas"),
            ("pinchincha", "credito", "revolving"),
            ("av villas", "ahorros", "prepago")
        ]
        cursor.executemany('INSERT INTO MetodoPago (tipo_banco, tipo_cuenta, tipo_tarjeta) VALUES (?, ?, ?)', Metodos_Pago_ejemplo)

        # Insertar datos de ejemplo si no existen
        cursor.execute('SELECT COUNT(*) FROM Envios')
        if cursor.fetchone()[0] == 0:
            Envios_ejemplo = [
                ("Calle 45 #23-16, Bogotá","2025-01-10","Entregado"),
                ("Carrera 12 #56-22, Medellín","2025-02-03","En tránsito"),
                ("Av. 30 de Agosto #15-09, Pereira","2025-03-21","Pendiente"),
                ("Calle 9 #45-33, Cali","2025-04-14","Entregado"),
                ("Cra. 8 #21-40, Barranquilla","2025-01-28","Retrasado"),
                ("Calle 110 #19-30, Bogotá","2025-02-17","En preparación"),
                ("Av. Oriental #78-54, Medellín","2025-03-05","En tránsito"),
                ("Carrera 1 #40-22, Bucaramanga","2025-04-09","Entregado"),
                ("Calle 25 #32-11, Cartagena","2025-01-12","Pendiente"),
                ("Cra. 50 # 100-25, Cali","2025-02-08","Entregado"),
                ("Av. Simón Bolívar #14-76, Bogotá","2025-03-18","Cancelado"),
                ("Calle 72 #9-15, Barranquilla","2025-04-02","Entregado"),
                ("Cra. 33 #45-89, Manizales","2025-01-25","En tránsito"),
                ("Calle 60 #22-40, Neiva","2025-02-14","Pendiente"),
                ("Cra. 10 #5-33, Montería","2025-03-29","Entregado"),
                ("Av. Boyacá #45-90, Bogotá","2025-04-18","Retrasado"),
                ("Calle 19 #8-70, Pasto","2025-01-19","En preparación"),
                ("Carrera 45 #20-50, Cali","2025-02-27","En tránsito"),
                ("Calle 5 #7-12, Cúcuta","2025-03-07","Entregado"),
                ("Cra. 30 #9-40, Armenia","2025-04-20","Pendiente"),
                ("Calle 40 #10-28, Ibagué","2025-01-22","Entregado"),
                ("Av. Las Américas #45-60, Bogotá","2025-02-15","Retrasado"),
                ("Cra. 18 #12-30, Villavicencio","2025-03-10","En tránsito"),
                ("Calle 13 #24-19, Santa Marta","2025-04-12","Entregado"),
                ("Cra. 27 #33-45, Popayán","2025-01-30","Pendiente")
            ]
            cursor.executemany('INSERT INTO Envios (direccion_envio, fecha_envio, estado_envio) VALUES (?, ?, ?)', Envios_ejemplo)

        # productos_ejemplo = [
        #     ('Laptop', 999.99, 'Electrónicos', 15),
        #     ('Mouse', 25.50, 'Accesorios', 50),
        #     ('Teclado', 45.00, 'Accesorios', 30),
        #     ('Monitor', 299.99, 'Electrónicos', 20),
        #     ('Silla Gaming', 199.99, 'Muebles', 8)
        # ]
        # cursor.executemany('INSERT INTO productos (nombre, precio, categoria, stock) VALUES (?, ?, ?, ?)', productos_ejemplo)
        
        # ventas_ejemplo = [
        #     (1, 1, 1),
        #     (2, 2, 2),
        #     (1, 3, 1),
        #     (3, 1, 1),
        #     (4, 4, 1)
        # ]
        # cursor.executemany('INSERT INTO ventas (usuario_id, producto_id, cantidad) VALUES (?, ?, ?)', ventas_ejemplo)
    
    conn.commit()
    conn.close()

def execute_query(query, params=None):
    """Ejecuta una consulta SQL y retorna los resultados"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row  # Para obtener resultados como diccionarios
        cursor = conn.cursor()
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        # Determinar si es una consulta SELECT o una operación de modificación
        if query.strip().upper().startswith('SELECT'):
            results = [dict(row) for row in cursor.fetchall()]
            columns = [description[0] for description in cursor.description]
        else:
            conn.commit()
            results = {"affected_rows": cursor.rowcount, "message": "Query executed successfully"}
            columns = []
        
        conn.close()
        return {"success": True, "data": results, "columns": columns}
    
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.route('/')
def index():
    """Página principal con el formulario para consultas SQL"""
    return render_template('index.html')

@app.route('/execute', methods=['POST'])
def execute_sql():
    """Endpoint para ejecutar consultas SQL"""
    data = request.get_json()
    query = data.get('query', '').strip()
    
    if not query:
        return jsonify({"success": False, "error": "Query cannot be empty"})
    
    result = execute_query(query)
    return jsonify(result)

@app.route('/schema')
def get_schema():
    """Endpoint para obtener el esquema de la base de datos"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Obtener información de las tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        tables = cursor.fetchall()
        
        schema = {}
        for table in tables:
            table_name = table[0]
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            schema[table_name] = [{"name": col[1], "type": col[2], "nullable": not col[3], "primary_key": bool(col[5])} for col in columns]
        
        conn.close()
        return jsonify({"success": True, "schema": schema})
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/examples')
def get_examples():
    """Endpoint que retorna consultas SQL de ejemplo"""
    examples = [
        {
            "title": "Listar todos los usuarios",
            "query": "SELECT * FROM usuarios;"
        },
        {
            "title": "Productos con precio mayor a 100",
            "query": "SELECT * FROM productos WHERE precio > 100;"
        },
        {
            "title": "Contar usuarios por edad",
            "query": "SELECT edad, COUNT(*) as cantidad FROM usuarios GROUP BY edad ORDER BY edad;"
        },
        {
            "title": "Ventas con información de usuarios y productos",
            "query": """SELECT 
                v.id as venta_id,
                u.nombre as usuario,
                p.nombre as producto,
                v.cantidad,
                v.fecha_venta
            FROM ventas v
            JOIN usuarios u ON v.usuario_id = u.id
            JOIN productos p ON v.producto_id = p.id
            ORDER BY v.fecha_venta DESC;"""
        },
        {
            "title": "Insertar nuevo usuario",
            "query": "INSERT INTO usuarios (nombre, email, edad) VALUES ('Nuevo Usuario', 'nuevo@email.com', 25);"
        },
        {
            "title": "Actualizar precio de producto",
            "query": "UPDATE productos SET precio = 899.99 WHERE nombre = 'Laptop';"
        }
    ]
    return jsonify({"examples": examples})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)

# from flask import Flask, request, render_template, jsonify
# import sqlite3
# import os
# import json
# from datetime import datetime

# app = Flask(__name__)

# # Configuración de la base de datos
# DATABASE_PATH = 'database/consultas.db'

# def init_db():
#     """Inicializa la base de datos con algunas tablas de ejemplo"""
#     if not os.path.exists('database'):
#         os.makedirs('database')
    
#     conn = sqlite3.connect(DATABASE_PATH)
#     cursor = conn.cursor()
    
#     # Crear tabla de usuarios de ejemplo
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS usuarios (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             nombre TEXT NOT NULL,
#             email TEXT UNIQUE NOT NULL,
#             edad INTEGER,
#             fecha_registro DATE DEFAULT CURRENT_DATE
#         )
#     ''')
    
#     # Crear tabla de productos de ejemplo
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS productos (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             nombre TEXT NOT NULL,
#             precio REAL NOT NULL,
#             categoria TEXT,
#             stock INTEGER DEFAULT 0
#         )
#     ''')
    
#     # Crear tabla de ventas de ejemplo
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS ventas (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             usuario_id INTEGER,
#             producto_id INTEGER,
#             cantidad INTEGER,
#             fecha_venta DATETIME DEFAULT CURRENT_TIMESTAMP,
#             FOREIGN KEY (usuario_id) REFERENCES usuarios (id),
#             FOREIGN KEY (producto_id) REFERENCES productos (id)
#         )
#     ''')
    
#     # Insertar datos de ejemplo si no existen
#     cursor.execute('SELECT COUNT(*) FROM usuarios')
#     if cursor.fetchone()[0] == 0:
#         usuarios_ejemplo = [
#             ('Juan Pérez', 'juan@email.com', 28),
#             ('María García', 'maria@email.com', 34),
#             ('Carlos López', 'carlos@email.com', 22),
#             ('Ana Martín', 'ana@email.com', 31),
#             ('Luis Rodríguez', 'luis@email.com', 26)
#         ]
#         cursor.executemany('INSERT INTO usuarios (nombre, email, edad) VALUES (?, ?, ?)', usuarios_ejemplo)
        
#         productos_ejemplo = [
#             ('Laptop', 999.99, 'Electrónicos', 15),
#             ('Mouse', 25.50, 'Accesorios', 50),
#             ('Teclado', 45.00, 'Accesorios', 30),
#             ('Monitor', 299.99, 'Electrónicos', 20),
#             ('Silla Gaming', 199.99, 'Muebles', 8)
#         ]
#         cursor.executemany('INSERT INTO productos (nombre, precio, categoria, stock) VALUES (?, ?, ?, ?)', productos_ejemplo)
        
#         ventas_ejemplo = [
#             (1, 1, 1),
#             (2, 2, 2),
#             (1, 3, 1),
#             (3, 1, 1),
#             (4, 4, 1)
#         ]
#         cursor.executemany('INSERT INTO ventas (usuario_id, producto_id, cantidad) VALUES (?, ?, ?)', ventas_ejemplo)
    
#     conn.commit()
#     conn.close()

# def execute_query(query, params=None):
#     """Ejecuta una consulta SQL y retorna los resultados"""
#     try:
#         conn = sqlite3.connect(DATABASE_PATH)
#         conn.row_factory = sqlite3.Row  # Para obtener resultados como diccionarios
#         cursor = conn.cursor()
        
#         if params:
#             cursor.execute(query, params)
#         else:
#             cursor.execute(query)
        
#         # Determinar si es una consulta SELECT o una operación de modificación
#         if query.strip().upper().startswith('SELECT'):
#             results = [dict(row) for row in cursor.fetchall()]
#             columns = [description[0] for description in cursor.description]
#         else:
#             conn.commit()
#             results = {"affected_rows": cursor.rowcount, "message": "Query executed successfully"}
#             columns = []
        
#         conn.close()
#         return {"success": True, "data": results, "columns": columns}
    
#     except Exception as e:
#         return {"success": False, "error": str(e)}

# @app.route('/')
# def index():
#     """Página principal con el formulario para consultas SQL"""
#     return render_template('index.html')

# @app.route('/execute', methods=['POST'])
# def execute_sql():
#     """Endpoint para ejecutar consultas SQL"""
#     data = request.get_json()
#     query = data.get('query', '').strip()
    
#     if not query:
#         return jsonify({"success": False, "error": "Query cannot be empty"})
    
#     result = execute_query(query)
#     return jsonify(result)

# @app.route('/schema')
# def get_schema():
#     """Endpoint para obtener el esquema de la base de datos"""
#     try:
#         conn = sqlite3.connect(DATABASE_PATH)
#         cursor = conn.cursor()
        
#         # Obtener información de las tablas
#         cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
#         tables = cursor.fetchall()
        
#         schema = {}
#         for table in tables:
#             table_name = table[0]
#             cursor.execute(f"PRAGMA table_info({table_name})")
#             columns = cursor.fetchall()
#             schema[table_name] = [{"name": col[1], "type": col[2], "nullable": not col[3], "primary_key": bool(col[5])} for col in columns]
        
#         conn.close()
#         return jsonify({"success": True, "schema": schema})
    
#     except Exception as e:
#         return jsonify({"success": False, "error": str(e)})

# @app.route('/examples')
# def get_examples():
#     """Endpoint que retorna consultas SQL de ejemplo"""
#     examples = [
#         {
#             "title": "Listar todos los usuarios",
#             "query": "SELECT * FROM usuarios;"
#         },
#         {
#             "title": "Productos con precio mayor a 100",
#             "query": "SELECT * FROM productos WHERE precio > 100;"
#         },
#         {
#             "title": "Contar usuarios por edad",
#             "query": "SELECT edad, COUNT(*) as cantidad FROM usuarios GROUP BY edad ORDER BY edad;"
#         },
#         {
#             "title": "Ventas con información de usuarios y productos",
#             "query": """SELECT 
#                 v.id as venta_id,
#                 u.nombre as usuario,
#                 p.nombre as producto,
#                 v.cantidad,
#                 v.fecha_venta
#             FROM ventas v
#             JOIN usuarios u ON v.usuario_id = u.id
#             JOIN productos p ON v.producto_id = p.id
#             ORDER BY v.fecha_venta DESC;"""
#         },
#         {
#             "title": "Insertar nuevo usuario",
#             "query": "INSERT INTO usuarios (nombre, email, edad) VALUES ('Nuevo Usuario', 'nuevo@email.com', 25);"
#         },
#         {
#             "title": "Actualizar precio de producto",
#             "query": "UPDATE productos SET precio = 899.99 WHERE nombre = 'Laptop';"
#         }
#     ]
#     return jsonify({"examples": examples})

# if __name__ == '__main__':
#     init_db()
#     app.run(host='0.0.0.0', port=5000, debug=True)