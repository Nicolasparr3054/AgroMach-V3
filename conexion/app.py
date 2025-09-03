# ================================================================
# APLICACIÓN PRINCIPAL FLASK - AGROMATCH PYTHON
# Ruta: conexion/app.py
# ================================================================

from flask import Flask, request, redirect, url_for, session, jsonify, render_template, send_from_directory
import bcrypt
from conexion import execute_query
import re
from urllib.parse import quote, unquote
import os

app = Flask(__name__)
app.secret_key = 'agromatch_secret_key_2024'  # Cambia esto por una clave más segura

# ================================================================
# CONFIGURACIÓN DE RUTAS ESTÁTICAS
# ================================================================

@app.route('/vista/<path:filename>')
def serve_vista(filename):
    """Sirve archivos HTML desde la carpeta vista"""
    return send_from_directory('../vista', filename)

@app.route('/css/<path:filename>')
def serve_css(filename):
    """Sirve archivos CSS"""
    return send_from_directory('../css', filename)

@app.route('/assent/css/<path:filename>')
def serve_assent_css(filename):
    """Sirve archivos CSS desde assent/css"""
    return send_from_directory('../assent/css', filename)

@app.route('/img/<path:filename>')
def serve_img(filename):
    """Sirve archivos de imágenes"""
    return send_from_directory('../img', filename)

@app.route('/assent/img/<path:filename>')
def serve_assent_img(filename):
    """Sirve archivos de imágenes desde assent/img"""
    return send_from_directory('../assent/img', filename)

@app.route('/js/<path:filename>')
def serve_js(filename):
    """Sirve archivos JavaScript"""
    return send_from_directory('../js', filename)

@app.route('/assent/js/<path:filename>')
def serve_assent_js(filename):
    """Sirve archivos JavaScript desde assent/js"""
    return send_from_directory('../assent/js', filename)

# ================================================================
# FUNCIONES AUXILIARES
# ================================================================

def validate_email(email):
    """Valida formato de email"""
    pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    return re.match(pattern, email) is not None

def validate_name(name):
    """Valida que el nombre solo contenga letras y espacios"""
    pattern = r'^[A-Za-zÀ-ÿ\s]+$'
    return re.match(pattern, name) is not None

def hash_password(password):
    """Hashea la contraseña usando bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, hashed):
    """Verifica una contraseña contra su hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

# ================================================================
# RUTA DE REGISTRO
# ================================================================

@app.route('/registro.py', methods=['POST'])
def registro():
    """Procesa el registro de usuarios (Trabajador o Agricultor)"""
    
    try:
        # Obtener y limpiar datos del formulario
        nombre = request.form.get('nombre', '').strip()
        apellido = request.form.get('apellido', '').strip()
        correo = request.form.get('correo', '').strip()
        telefono = request.form.get('telefono', '').strip() if request.form.get('telefono') else None
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        rol = request.form.get('rol', '').strip()
        
        # Validación de campos obligatorios
        errores = []
        
        if not nombre:
            errores.append('El nombre es obligatorio')
        elif not validate_name(nombre):
            errores.append('El nombre solo puede contener letras y espacios')
        
        if not apellido:
            errores.append('El apellido es obligatorio')
        elif not validate_name(apellido):
            errores.append('El apellido solo puede contener letras y espacios')
        
        if not correo:
            errores.append('El correo es obligatorio')
        elif not validate_email(correo):
            errores.append('El formato del correo electrónico no es válido')
        
        if not password:
            errores.append('La contraseña es obligatoria')
        elif len(password) < 8:
            errores.append('La contraseña debe tener mínimo 8 caracteres')
        
        if not confirm_password:
            errores.append('Debe confirmar la contraseña')
        elif password != confirm_password:
            errores.append('Las contraseñas no coinciden')
        
        if not rol:
            errores.append('No se pudo determinar el tipo de usuario')
        elif rol not in ['Trabajador', 'Agricultor']:
            errores.append('Tipo de usuario no válido')
        
        # Validar términos y condiciones
        if not request.form.get('terminos'):
            errores.append('Debe aceptar los términos y condiciones')
        
        # Si hay errores, mostrarlos
        if errores:
            raise Exception('<br>'.join(errores))
        
        # Verificar si el email ya existe
        existing_user = execute_query(
            "SELECT ID_Usuario FROM Usuario WHERE Correo = %s",
            (correo,),
            fetch_one=True
        )
        
        if existing_user:
            # Determinar el enlace de login según el rol
            login_link = '/vista/login-agricultor.html' if rol == 'Agricultor' else '/vista/login-trabajador.html'
            raise Exception(f'El correo electrónico ya está registrado. <a href="{login_link}">¿Ya tienes cuenta? Inicia sesión aquí</a>')
        
        # Encriptar contraseña
        hashed_password = hash_password(password)
        
        # Insertar usuario en la base de datos
        user_id = execute_query(
            "INSERT INTO Usuario (Nombre, Apellido, Correo, Contrasena, Telefono, Rol) VALUES (%s, %s, %s, %s, %s, %s)",
            (nombre, apellido, correo, hashed_password, telefono, rol)
        )
        
        print(f"Usuario registrado exitosamente con ID: {user_id}")
        
        # Redirección según el rol
        if rol == 'Trabajador':
            redirect_url = '/vista/login-trabajador.html'
            tipo_usuario = 'trabajador'
        elif rol == 'Agricultor':
            redirect_url = '/vista/login-agricultor.html'
            tipo_usuario = 'agricultor'
        
        mensaje_exito = f"¡Registro exitoso {nombre}! Tu cuenta como {tipo_usuario} fue creada. Ahora puedes iniciar sesión con tu correo y contraseña."
        
        # Redireccionar con mensaje de éxito
        return redirect(f"{redirect_url}?message={quote(mensaje_exito)}&type=success")
        
    except Exception as e:
        print(f"Error en registro: {str(e)}")
        
        # Determinar la URL de retorno según el rol
        return_url = '/vista/registro-trabajador.html'  # Por defecto
        
        if rol:
            return_url = '/vista/registro-agricultor.html' if rol == 'Agricultor' else '/vista/registro-trabajador.html'
        else:
            # Si no hay rol, usar el referer para determinar dónde regresar
            referer = request.headers.get('Referer', '')
            if 'registro-agricultor.html' in referer:
                return_url = '/vista/registro-agricultor.html'
        
        # Redireccionar de vuelta al formulario con el mensaje de error
        error_message = quote(str(e))
        return redirect(f"{return_url}?message={error_message}&type=error")

# ================================================================
# RUTA DE LOGIN
# ================================================================

@app.route('/login.py', methods=['POST'])
def login():
    """Procesa el login de usuarios"""
    
    try:
        # Recoger datos del formulario
        email = request.form.get('email', '').strip()
        password = request.form.get('contrasena', '')
        
        print(f"Intento de login para: {email}")
        
        # Validaciones básicas
        if not email or not password:
            raise Exception('Por favor completa todos los campos.')
        
        # Buscar usuario en la base de datos
        user = execute_query(
            """SELECT u.ID_Usuario, u.Nombre, u.Apellido, u.Correo, u.Contrasena, u.Rol, u.Estado
               FROM Usuario u 
               WHERE u.Correo = %s OR u.Telefono = %s""",
            (email, email),
            fetch_one=True
        )
        
        if not user:
            raise Exception('Credenciales incorrectas.')
        
        # Verificar contraseña
        if not verify_password(password, user['Contrasena']):
            raise Exception('Credenciales incorrectas.')
        
        # Verificar que el usuario esté activo
        if user['Estado'] != 'Activo':
            raise Exception('Tu cuenta está inactiva. Contacta al administrador.')
        
        # Crear sesión
        session['user_id'] = user['ID_Usuario']
        session['user_role'] = user['Rol']
        session['user_name'] = f"{user['Nombre']} {user['Apellido']}"
        session['user_email'] = user['Correo']
        
        print(f"Login exitoso para: {user['Nombre']} {user['Apellido']} - Rol: {user['Rol']}")
        
        # Redireccionar según el rol
        redirects = {
            'Trabajador': '/vista/index-trabajador.html',
            'Agricultor': '/vista/index-agricultor.html',
            'Administrador': '/vista/dashboard-admin.html'
        }
        
        redirect_url = redirects.get(user['Rol'])
        if not redirect_url:
            raise Exception('Rol de usuario no válido.')
        
        return redirect(redirect_url)
        
    except Exception as e:
        print(f"Error en login: {str(e)}")
        
        # Redireccionar con error - determinar la página de login correcta
        referer = request.headers.get('Referer', '')
        if 'login-agricultor.html' in referer:
            login_page = '/vista/login-agricultor.html'
        else:
            login_page = '/vista/login-trabajador.html'
        
        error_message = quote(str(e))
        return redirect(f"{login_page}?message={error_message}&type=error")

# ================================================================
# RUTA PARA OBTENER DATOS DEL USUARIO (API)
# ================================================================

@app.route('/get_user_data.py', methods=['GET'])
def get_user_data():
    """API para obtener datos del usuario logueado"""
    
    # Verificar que el usuario esté logueado
    if 'user_id' not in session:
        return jsonify({
            'error': True,
            'message': 'Usuario no autenticado'
        }), 401
    
    # Devolver datos del usuario
    return jsonify({
        'error': False,
        'data': {
            'user_id': session['user_id'],
            'user_name': session['user_name'],
            'user_email': session['user_email'],
            'user_role': session['user_role'],
            'first_name': session['user_name'].split(' ')[0]
        }
    })

# ================================================================
# RUTA DE LOGOUT
# ================================================================

@app.route('/logout.py', methods=['POST', 'GET'])
def logout():
    """Cierra la sesión del usuario"""
    
    print(f"Cerrando sesión para usuario: {session.get('user_name', 'Desconocido')}")
    
    # Limpiar sesión
    session.clear()
    
    # Devolver respuesta JSON
    return jsonify({
        'success': True,
        'message': 'Sesión cerrada correctamente'
    })

# ================================================================
# RUTAS ADICIONALES PARA REDIRECCIONES
# ================================================================

@app.route('/')
def index():
    """Ruta principal - redirige al login de trabajador"""
    return redirect('/vista/login-trabajador.html')

@app.route('/registro-trabajador')
def registro_trabajador():
    """Redirige al registro de trabajador"""
    return redirect('/vista/registro-trabajador.html')

@app.route('/registro-agricultor')
def registro_agricultor():
    """Redirige al registro de agricultor"""
    return redirect('/vista/registro-agricultor.html')

@app.route('/login-trabajador')
def login_trabajador():
    """Redirige al login de trabajador"""
    return redirect('/vista/login-trabajador.html')

@app.route('/login-agricultor')
def login_agricultor():
    """Redirige al login de agricultor"""
    return redirect('/vista/login-agricultor.html')

# ================================================================
# RUTA DE PRUEBA
# ================================================================

@app.route('/test', methods=['GET'])
def test():
    """Ruta de prueba para verificar que el servidor funciona"""
    return jsonify({
        'message': 'Servidor Flask funcionando correctamente',
        'status': 'OK',
        'rutas_disponibles': [
            '/test',
            '/registro.py',
            '/login.py',
            '/get_user_data.py',
            '/logout.py',
            '/vista/<archivo>',
            '/css/<archivo>',
            '/assent/css/<archivo>',
            '/img/<archivo>',
            '/assent/img/<archivo>',
            '/js/<archivo>',
            '/assent/js/<archivo>'
        ]
    })

# ================================================================
# MANEJO DE ERRORES
# ================================================================

@app.errorhandler(404)
def not_found(error):
    """Maneja errores 404"""
    return jsonify({
        'error': True,
        'message': 'Página no encontrada',
        'status': 404
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Maneja errores 500"""
    print(f"Error interno del servidor: {error}")
    return jsonify({
        'error': True,
        'message': 'Error interno del servidor',
        'status': 500
    }), 500

if __name__ == '__main__':
    print("=" * 60)
    print("INICIANDO SERVIDOR AGROMATCH")
    print("=" * 60)
    print("URL de prueba: http://localhost:5000/test")
    print("Página principal: http://localhost:5000/")
    print("Login trabajador: http://localhost:5000/vista/login-trabajador.html")
    print("Login agricultor: http://localhost:5000/vista/login-agricultor.html")
    print("Registro trabajador: http://localhost:5000/vista/registro-trabajador.html")
    print("Registro agricultor: http://localhost:5000/vista/registro-agricultor.html")
    print("CSS de assent: http://localhost:5000/assent/css/login-trabajador.css")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)