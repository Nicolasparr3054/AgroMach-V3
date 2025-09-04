# ================================================================
# APLICACIÓN PRINCIPAL FLASK - AGROMATCH PYTHON MODIFICADO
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
# CONFIGURACIÓN DE RUTAS ESTÁTICAS MODIFICADAS PARA TU ESTRUCTURA
# ================================================================

@app.route('/vista/<path:filename>')
def serve_vista(filename):
    """Sirve archivos HTML desde la carpeta vista"""
    try:
        # Obtener la ruta absoluta del directorio actual
        base_dir = os.path.dirname(os.path.abspath(__file__))
        vista_path = os.path.join(base_dir, '..', 'vista')
        vista_path = os.path.abspath(vista_path)
        
        # Verificar que el archivo existe
        file_path = os.path.join(vista_path, filename)
        if not os.path.exists(file_path):
            print(f"❌ Archivo no encontrado: {file_path}")
            return f"Archivo no encontrado: {filename}", 404
            
        print(f"✅ Sirviendo archivo: {file_path}")
        return send_from_directory(vista_path, filename)
    except Exception as e:
        print(f"❌ Error sirviendo vista {filename}: {str(e)}")
        return f"Error sirviendo archivo: {filename}", 500

# NUEVAS RUTAS PARA DASHBOARD DE TRABAJADOR
@app.route('/dashboard-trabajador.css')
def serve_dashboard_trabajador_css():
    """Sirve el archivo dashboard-trabajador.css"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        vista_path = os.path.join(base_dir, '..', 'vista')
        vista_path = os.path.abspath(vista_path)
        
        response = send_from_directory(vista_path, 'index-trabajador.css')
        response.headers['Content-Type'] = 'text/css'
        return response
    except Exception as e:
        return f"Error sirviendo CSS: {str(e)}", 500

@app.route('/dashboard-trabajador.js')
def serve_dashboard_trabajador_js():
    """Sirve el archivo dashboard-trabajador.js"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        vista_path = os.path.join(base_dir, '..', 'vista')
        vista_path = os.path.abspath(vista_path)
        
        response = send_from_directory(vista_path, 'index-trabajador.js')
        response.headers['Content-Type'] = 'application/javascript'
        return response
    except Exception as e:
        return f"Error sirviendo JS: {str(e)}", 500

@app.route('/script.js')
def serve_script():
    """Sirve el archivo script.js desde la carpeta vista"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        vista_path = os.path.join(base_dir, '..', 'vista')
        vista_path = os.path.abspath(vista_path)
        
        file_path = os.path.join(vista_path, 'script.js')
        if not os.path.exists(file_path):
            print(f"❌ script.js no encontrado: {file_path}")
            return "script.js no encontrado", 404
            
        print(f"✅ Sirviendo script.js: {file_path}")
        response = send_from_directory(vista_path, 'script.js')
        response.headers['Content-Type'] = 'application/javascript'
        return response
    except Exception as e:
        print(f"❌ Error sirviendo script.js: {str(e)}")
        return f"Error sirviendo script.js: {str(e)}", 500

@app.route('/css/<path:filename>')
def serve_css(filename):
    """Sirve archivos CSS desde assent/css"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        css_path = os.path.join(base_dir, '..', 'assent', 'css')
        css_path = os.path.abspath(css_path)
        
        if not os.path.exists(os.path.join(css_path, filename)):
            print(f"❌ CSS no encontrado: {filename}")
            return f"CSS no encontrado: {filename}", 404
            
        response = send_from_directory(css_path, filename)
        response.headers['Content-Type'] = 'text/css'
        return response
    except Exception as e:
        print(f"❌ Error sirviendo CSS {filename}: {str(e)}")
        return f"Error sirviendo CSS: {filename}", 500

@app.route('/js/<path:filename>')
def serve_js(filename):
    """Sirve archivos JavaScript desde js/"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        js_path = os.path.join(base_dir, '..', 'js')
        js_path = os.path.abspath(js_path)
        
        if not os.path.exists(os.path.join(js_path, filename)):
            print(f"❌ JS no encontrado: {filename}")
            return f"JS no encontrado: {filename}", 404
            
        response = send_from_directory(js_path, filename)
        response.headers['Content-Type'] = 'application/javascript'
        return response
    except Exception as e:
        print(f"❌ Error sirviendo JS {filename}: {str(e)}")
        return f"Error sirviendo JS: {filename}", 500

@app.route('/assent/css/<path:filename>')
def serve_assent_css(filename):
    """Sirve archivos CSS desde assent/css"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        assent_css_path = os.path.join(base_dir, '..', 'assent', 'css')
        assent_css_path = os.path.abspath(assent_css_path)
        
        if not os.path.exists(os.path.join(assent_css_path, filename)):
            print(f"❌ Assent CSS no encontrado: {filename}")
            return f"Assent CSS no encontrado: {filename}", 404
            
        response = send_from_directory(assent_css_path, filename)
        response.headers['Content-Type'] = 'text/css'
        return response
    except Exception as e:
        print(f"❌ Error sirviendo Assent CSS {filename}: {str(e)}")
        return f"Error sirviendo Assent CSS: {filename}", 500

@app.route('/img/<path:filename>')
def serve_img(filename):
    """Sirve archivos de imágenes"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(base_dir, '..', 'img')
        img_path = os.path.abspath(img_path)
        
        if not os.path.exists(os.path.join(img_path, filename)):
            print(f"❌ Imagen no encontrada: {filename}")
            return f"Imagen no encontrada: {filename}", 404
            
        return send_from_directory(img_path, filename)
    except Exception as e:
        print(f"❌ Error sirviendo imagen {filename}: {str(e)}")
        return f"Error sirviendo imagen: {filename}", 500

@app.route('/assent/img/<path:filename>')
def serve_assent_img(filename):
    """Sirve archivos de imágenes desde assent/img"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        assent_img_path = os.path.join(base_dir, '..', 'assent', 'img')
        assent_img_path = os.path.abspath(assent_img_path)
        
        if not os.path.exists(os.path.join(assent_img_path, filename)):
            print(f"❌ Assent imagen no encontrada: {filename}")
            return f"Assent imagen no encontrada: {filename}", 404
            
        return send_from_directory(assent_img_path, filename)
    except Exception as e:
        print(f"❌ Error sirviendo Assent imagen {filename}: {str(e)}")
        return f"Error sirviendo Assent imagen: {filename}", 500

@app.route('/assent/js/<path:filename>')
def serve_assent_js(filename):
    """Sirve archivos JavaScript desde assent/js"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        assent_js_path = os.path.join(base_dir, '..', 'assent', 'js')
        assent_js_path = os.path.abspath(assent_js_path)
        
        if not os.path.exists(os.path.join(assent_js_path, filename)):
            print(f"❌ Assent JS no encontrado: {filename}")
            return f"Assent JS no encontrado: {filename}", 404
            
        response = send_from_directory(assent_js_path, filename)
        response.headers['Content-Type'] = 'application/javascript'
        return response
    except Exception as e:
        print(f"❌ Error sirviendo Assent JS {filename}: {str(e)}")
        return f"Error sirviendo Assent JS: {filename}", 500

# RUTA ESPECIAL PARA EL DASHBOARD DE AGRICULTOR
@app.route('/vista/dashboard-agricultor.html')
def serve_dashboard_agricultor():
    """Sirve el dashboard del agricultor con archivos separados"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        vista_path = os.path.join(base_dir, '..', 'vista')
        vista_path = os.path.abspath(vista_path)
        
        # Verificar que existen los archivos necesarios
        html_file = os.path.join(vista_path, 'dashboard-agricultor.html')
        css_file = os.path.join(vista_path, 'styles.css')
        js_file = os.path.join(vista_path, 'script.js')
        
        if not os.path.exists(html_file):
            print(f"❌ dashboard-agricultor.html no encontrado: {html_file}")
            return "Dashboard de agricultor no encontrado", 404
            
        print(f"✅ Sirviendo dashboard del agricultor")
        print(f"   HTML: {'✅' if os.path.exists(html_file) else '❌'}")
        print(f"   CSS:  {'✅' if os.path.exists(css_file) else '❌'}")
        print(f"   JS:   {'✅' if os.path.exists(js_file) else '❌'}")
        
        return send_from_directory(vista_path, 'dashboard-agricultor.html')
        
    except Exception as e:
        print(f"❌ Error sirviendo dashboard del agricultor: {str(e)}")
        return f"Error sirviendo dashboard: {str(e)}", 500

# ================================================================
# RUTA PARA VERIFICAR ARCHIVOS (DEBUGGING MEJORADO)
# ================================================================

# ...existing code...
@app.route('/check_files')
def check_files():
    """Verifica qué archivos existen en las carpetas"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Verificar carpetas
        folders_to_check = ['vista', 'css', 'js', 'img', 'assent/css', 'assent/js', 'assent/img']
        result = {
            'base_dir': base_dir,
            'folders': {},
            'dashboard_files': {}
        }
        
        for folder in folders_to_check:
            folder_path = os.path.join(base_dir, '..', folder)
            folder_path = os.path.abspath(folder_path)
            
            if os.path.exists(folder_path):
                files = os.listdir(folder_path)
                result['folders'][folder] = {
                    'exists': True,
                    'path': folder_path,
                    'files': files
                }
            else:
                result['folders'][folder] = {
                    'exists': False,
                    'path': folder_path,
                    'files': []
                }
        
        # Verificar específicamente los archivos del dashboard de agricultor
        vista_path = os.path.join(base_dir, '..', 'vista')
        dashboard_files = {
            'dashboard-agricultor.html': os.path.join(vista_path, 'dashboard-agricultor.html'),
            'styles.css': os.path.join(vista_path, 'styles.css'),
            'script.js': os.path.join(vista_path, 'script.js')
        }
        
        for file_name, file_path in dashboard_files.items():
            result['dashboard_files'][file_name] = {
                'exists': os.path.exists(file_path),
                'path': file_path
            }
        
        # Verificar archivos del dashboard de trabajador
        trabajador_files = {
            'index-trabajador.html': os.path.join(vista_path, 'index-trabajador.html'),
            'dashboard-trabajador.css': os.path.join(vista_path, 'index-trabajador.css'),
            'dashboard-trabajador.js': os.path.join(vista_path, 'index-trabajador.js')
        }

        result['trabajador_files'] = {}
        for file_name, file_path in trabajador_files.items():
            result['trabajador_files'][file_name] = {
                'exists': os.path.exists(file_path),
                'path': file_path
            }

        return jsonify(result)
# ...existing code...
        
        # Verificar específicamente los archivos del dashboard
        vista_path = os.path.join(base_dir, '..', 'vista')
        dashboard_files = {
            'dashboard-agricultor.html': os.path.join(vista_path, 'dashboard-agricultor.html'),
            'styles.css': os.path.join(vista_path, 'styles.css'),
            'script.js': os.path.join(vista_path, 'script.js')
        }
        
        for file_name, file_path in dashboard_files.items():
            result['dashboard_files'][file_name] = {
                'exists': os.path.exists(file_path),
                'path': file_path
            }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'base_dir': os.path.dirname(os.path.abspath(__file__))
        })
        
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
# RUTA DE REGISTRO MEJORADA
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
        
        # Debug: Imprimir información del registro
        print(f"=== NUEVO REGISTRO ===")
        print(f"Nombre: {nombre}")
        print(f"Apellido: {apellido}")
        print(f"Correo: {correo}")
        print(f"Rol recibido: '{rol}'")
        print(f"Tipo de rol: {type(rol)}")
        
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
            print(f"Errores encontrados: {errores}")
            raise Exception('<br>'.join(errores))
        
        # Verificar si el email ya existe
        existing_user = execute_query(
            "SELECT ID_Usuario FROM Usuario WHERE Correo = %s",
            (correo,),
            fetch_one=True
        )
        
        if existing_user:
            # Determinar el enlace de login según el rol
            login_link = '/vista/login-trabajador.html' if rol == 'Agricultor' else '/vista/login-trabajador.html'
            raise Exception(f'El correo electrónico ya está registrado. <a href="{login_link}">¿Ya tienes cuenta? Inicia sesión aquí</a>')
        
        # Encriptar contraseña
        hashed_password = hash_password(password)
        
        # Insertar usuario en la base de datos
        user_id = execute_query(
            "INSERT INTO Usuario (Nombre, Apellido, Correo, Contrasena, Telefono, Rol) VALUES (%s, %s, %s, %s, %s, %s)",
            (nombre, apellido, correo, hashed_password, telefono, rol)
        )
        
        print(f"Usuario registrado exitosamente con ID: {user_id}")
        
        # VERIFICAR QUE EL ARCHIVO DE LOGIN EXISTE ANTES DE REDIRIGIR
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        if rol == 'Trabajador':
            login_file = 'login-trabajador.html'
            tipo_usuario = 'trabajador'
            print("🔄 Preparando redirección a login de TRABAJADOR")
        elif rol == 'Agricultor':
            login_file = 'login-trabajador.html'
            tipo_usuario = 'agricultor'
            print("🔄 Preparando redirección a login de AGRICULTOR")
        else:
            print(f"❌ Rol no reconocido: '{rol}'")
            login_file = 'login-trabajador.html'
            tipo_usuario = 'trabajador'
        
        # Verificar que el archivo existe
        login_file_path = os.path.join(base_dir, '..', 'vista', login_file)
        login_file_path = os.path.abspath(login_file_path)
        
        if not os.path.exists(login_file_path):
            print(f"❌ ARCHIVO DE LOGIN NO EXISTE: {login_file_path}")
            # Si no existe el archivo específico, usar el genérico
            login_file = 'login-trabajador.html'
            tipo_usuario = 'trabajador'
        else:
            print(f"✅ Archivo de login encontrado: {login_file_path}")
        
        redirect_url = f'/vista/{login_file}'
        
        mensaje_exito = f"¡Registro exitoso {nombre}! Tu cuenta como {tipo_usuario} fue creada. Ahora puedes iniciar sesión con tu correo y contraseña."
        
        print(f"✅ Mensaje: {mensaje_exito}")
        print(f"🎯 Redirigiendo a: {redirect_url}")
        
        # Redireccionar con mensaje de éxito
        return redirect(f"{redirect_url}?message={quote(mensaje_exito)}&type=success")
        
    except Exception as e:
        print(f"❌ Error en registro: {str(e)}")
        
        # Determinar la URL de retorno según el rol
        return_url = '/vista/registro-trabajador.html'  # Por defecto
        
        if rol:
            if rol == 'Agricultor':
                # Verificar que existe el archivo de registro de agricultor
                base_dir = os.path.dirname(os.path.abspath(__file__))
                reg_file_path = os.path.join(base_dir, '..', 'vista', 'registro-agricultor.html')
                if os.path.exists(reg_file_path):
                    return_url = '/vista/registro-agricultor.html'
                else:
                    print(f"❌ Archivo de registro de agricultor no existe: {reg_file_path}")
                    return_url = '/vista/registro-trabajador.html'
            else:
                return_url = '/vista/registro-trabajador.html'
        else:
            # Si no hay rol, usar el referer para determinar dónde regresar
            referer = request.headers.get('Referer', '')
            if 'registro-agricultor.html' in referer:
                return_url = '/vista/registro-agricultor.html'
        
        print(f"🔙 Redirigiendo con error a: {return_url}")
        
        # Redireccionar de vuelta al formulario con el mensaje de error
        error_message = quote(str(e))
        return redirect(f"{return_url}?message={error_message}&type=error")

# ================================================================
# RUTA DE LOGIN MEJORADA
# ================================================================

@app.route('/login.py', methods=['POST'])
def login():
    """Procesa el login de usuarios"""
    
    try:
        # Recoger datos del formulario
        email = request.form.get('email', '').strip()
        password = request.form.get('contrasena', '')
        
        print(f"🔐 Intento de login para: {email}")
        
        # Validaciones básicas
        if not email or not password:
            raise Exception('Por favor completa todos los campos.')
        
        # Buscar usuario en la base de datos
        user = execute_query(
            """SELECT u.ID_Usuario, u.Nombre, u.Apellido, u.Correo, u.Contrasena, u.Rol, u.Estado, u.Telefono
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
        
        # Crear sesión con todos los datos necesarios
        session['user_id'] = user['ID_Usuario']
        session['username'] = user['Correo']  # Usamos el email como username
        session['first_name'] = user['Nombre']
        session['last_name'] = user['Apellido']
        session['email'] = user['Correo']
        session['user_role'] = user['Rol']
        session['user_name'] = f"{user['Nombre']} {user['Apellido']}"
        session['telefono'] = user.get('Telefono', '')
        
        print(f"✅ Login exitoso para: {user['Nombre']} {user['Apellido']} - Rol: {user['Rol']}")
        print(f"📊 Datos de sesión guardados: ID={user['ID_Usuario']}, Role={user['Rol']}")
        
        # Redireccionar según el rol - ACTUALIZADO PARA USAR LOS NUEVOS DASHBOARDS
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        if user['Rol'] == 'Agricultor':
            # Para agricultor, usar el nuevo dashboard separado
            dashboard_file = 'dashboard-agricultor.html'
            redirect_url = '/vista/dashboard-agricultor.html'
            
            dashboard_path = os.path.join(base_dir, '..', 'vista', dashboard_file)
            if not os.path.exists(dashboard_path):
                print(f"❌ Dashboard de agricultor no existe: {dashboard_path}")
                redirect_url = '/vista/index-agricultor.html'
            
        elif user['Rol'] == 'Trabajador':
            redirect_url = '/vista/index-trabajador.html'
            
        elif user['Rol'] == 'Administrador':
            redirect_url = '/vista/dashboard-admin.html'
            
        else:
            raise Exception('Rol de usuario no válido.')
        
        print(f"🎯 Redirigiendo a: {redirect_url}")
        return redirect(redirect_url)
        
    except Exception as e:
        print(f"❌ Error en login: {str(e)}")
        
        # Redireccionar con error - determinar la página de login correcta
        referer = request.headers.get('Referer', '')
        if 'login-trabajador.html' in referer:
            login_page = '/vista/login-trabajador.html'
        else:
            login_page = '/vista/login-trabajador.html'
        
        error_message = quote(str(e))
        return redirect(f"{login_page}?message={error_message}&type=error")

# ================================================================
# NUEVOS ENDPOINTS PARA MANEJO DE SESIÓN
# ================================================================

@app.route('/get_user_session')
def get_user_session():
    """Obtiene los datos de la sesión actual del usuario"""
    try:
        if 'user_id' in session:
            print(f"📊 Obteniendo datos de sesión para usuario ID: {session['user_id']}")
            
            # Datos del usuario desde la sesión
            user_data = {
                'success': True,
                'user': {
                    'user_id': session.get('user_id'),
                    'first_name': session.get('first_name', ''),
                    'last_name': session.get('last_name', ''),
                    'username': session.get('username', ''),
                    'email': session.get('email', ''),
                    'role': session.get('user_role', 'Agricultor'),
                    'full_name': session.get('user_name', ''),
                    'telefono': session.get('telefono', '')
                }
            }
            
            print(f"✅ Datos de sesión enviados: {user_data['user']['first_name']} {user_data['user']['last_name']}")
            return jsonify(user_data)
        else:
            print("❌ No hay sesión activa")
            return jsonify({'success': False, 'error': 'No hay sesión activa'}), 401
            
    except Exception as e:
        print(f"❌ Error obteniendo sesión: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/get_user_data.py', methods=['GET'])
def get_user_data():
    """API para obtener datos del usuario logueado (mantener compatibilidad)"""
    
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
            'user_email': session['email'],
            'user_role': session['user_role'],
            'first_name': session['first_name'],
            'last_name': session['last_name'],
            'username': session['username'],
            'telefono': session.get('telefono', '')
        }
    })

# ================================================================
# RUTAS DE DASHBOARD ACTUALIZADAS
# ================================================================

@app.route('/dashboard-agricultor')
def dashboard_agricultor():
    """Ruta para el dashboard del agricultor"""
    if 'user_id' not in session:
        print("❌ Usuario no autenticado, redirigiendo a login")
        return redirect('/vista/login-trabajador.html')
    
    # Verificar que el usuario sea agricultor
    if session.get('user_role') != 'Agricultor':
        print(f"❌ Usuario no es agricultor: {session.get('user_role')}")
        return redirect('/vista/index-trabajador.html')
    
    print(f"✅ Acceso autorizado al dashboard de agricultor: {session.get('user_name')}")
    return redirect('/vista/dashboard-agricultor.html')

@app.route('/dashboard-trabajador')
def dashboard_trabajador():
    """Ruta para el dashboard del trabajador"""
    if 'user_id' not in session:
        print("❌ Usuario no autenticado, redirigiendo a login")
        return redirect('/vista/login-trabajador.html')
    
    # Verificar que el usuario sea trabajador
    if session.get('user_role') != 'Trabajador':
        print(f"❌ Usuario no es trabajador: {session.get('user_role')}")
        return redirect('/vista/index-agricultor.html')
    
    print(f"✅ Acceso autorizado al dashboard de trabajador: {session.get('user_name')}")
    return redirect('/vista/index-trabajador.html')

@app.route('/dashboard-admin')
def dashboard_admin():
    """Ruta para el dashboard del administrador"""
    if 'user_id' not in session:
        print("❌ Usuario no autenticado, redirigiendo a login")
        return redirect('/vista/login-trabajador.html')
    
    # Verificar que el usuario sea administrador
    if session.get('user_role') != 'Administrador':
        print(f"❌ Usuario no es administrador: {session.get('user_role')}")
        return redirect('/vista/index-trabajador.html')
    
    print(f"✅ Acceso autorizado al dashboard de administrador: {session.get('user_name')}")
    return redirect('/vista/dashboard-admin.html')

# ================================================================
# RUTA DE LOGOUT MEJORADA
# ================================================================

@app.route('/logout', methods=['POST'])
def logout():
    """Cierra la sesión del usuario (nueva ruta)"""
    try:
        user_name = session.get('user_name', 'Desconocido')
        print(f"👋 Cerrando sesión para usuario: {user_name}")
        
        # Limpiar toda la sesión
        session.clear()
        
        return jsonify({
            'success': True, 
            'message': 'Sesión cerrada correctamente'
        })
        
    except Exception as e:
        print(f"❌ Error cerrando sesión: {str(e)}")
        return jsonify({
            'success': False, 
            'error': str(e)
        }), 500

@app.route('/logout.py', methods=['POST', 'GET'])
def logout_legacy():
    """Cierra la sesión del usuario (ruta legacy para compatibilidad)"""
    
    print(f"👋 Cerrando sesión para usuario: {session.get('user_name', 'Desconocido')}")
    
    # Limpiar sesión
    session.clear()
    
    # Devolver respuesta JSON
    return jsonify({
        'success': True,
        'message': 'Sesión cerrada correctamente'
    })

# ================================================================
# VERIFICACIÓN DE SESIÓN
# ================================================================

@app.route('/check_session', methods=['GET'])
def check_session():
    """Verifica si hay una sesión activa"""
    try:
        if 'user_id' in session:
            return jsonify({
                'authenticated': True,
                'user_id': session['user_id'],
                'user_role': session.get('user_role'),
                'user_name': session.get('user_name')
            })
        else:
            return jsonify({
                'authenticated': False
            })
    except Exception as e:
        return jsonify({
            'authenticated': False,
            'error': str(e)
        }), 500

@app.route('/validate_session', methods=['GET'])
def validate_session():
    """Valida que la sesión sea válida y el usuario exista"""
    try:
        if 'user_id' not in session:
            return jsonify({
                'valid': False,
                'message': 'No hay sesión activa'
            }), 401
        
        # Verificar que el usuario aún existe en la base de datos
        user = execute_query(
            "SELECT ID_Usuario, Nombre, Apellido, Rol, Estado FROM Usuario WHERE ID_Usuario = %s",
            (session['user_id'],),
            fetch_one=True
        )
        
        if not user:
            # Usuario no existe, limpiar sesión
            session.clear()
            return jsonify({
                'valid': False,
                'message': 'Usuario no encontrado'
            }), 401
        
        if user['Estado'] != 'Activo':
            # Usuario inactivo, limpiar sesión
            session.clear()
            return jsonify({
                'valid': False,
                'message': 'Usuario inactivo'
            }), 401
        
        return jsonify({
            'valid': True,
            'user': {
                'id': user['ID_Usuario'],
                'nombre': user['Nombre'],
                'apellido': user['Apellido'],
                'rol': user['Rol']
            }
        })
        
    except Exception as e:
        print(f"❌ Error validando sesión: {str(e)}")
        return jsonify({
            'valid': False,
            'error': str(e)
        }), 500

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
    return redirect('/vista/login-trabajador.html')

# ================================================================
# RUTA DE PRUEBA MEJORADA
# ================================================================

@app.route('/test', methods=['GET'])
def test():
    """Ruta de prueba para verificar que el servidor funciona"""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        return jsonify({
            'message': 'Servidor Flask funcionando correctamente',
            'status': 'OK',
            'base_directory': base_dir,
            'session_active': 'user_id' in session,
            'session_user': session.get('user_name', 'No logueado'),
            'rutas_disponibles': [
                '/test',
                '/check_files',
                '/check_session',
                '/validate_session',
                '/get_user_session',
                '/get_user_data.py',
                '/registro.py',
                '/login.py',
                '/logout',
                '/logout.py',
                '/dashboard-agricultor',
                '/dashboard-trabajador', 
                '/dashboard-admin',
                '/vista/<archivo>',
                '/css/<archivo>',
                '/assent/css/<archivo>',
                '/img/<archivo>',
                '/assent/img/<archivo>',
                '/js/<archivo>',
                '/assent/js/<archivo>',
                '/styles.css',
                '/script.js'
            ],
            'dashboard_files': {
                'html': '/vista/dashboard-agricultor.html',
                'css': '/styles.css',
                'js': '/script.js'
            }
        })
    except Exception as e:
        return jsonify({
            'message': 'Error en el servidor',
            'status': 'ERROR',
            'error': str(e)
        }), 500

# ================================================================
# MANEJO DE ERRORES MEJORADO
# ================================================================

@app.errorhandler(404)
def not_found(error):
    """Maneja errores 404 con más información"""
    requested_url = request.url
    print(f"❌ Error 404: Página no encontrada - {requested_url}")
    
    # Si es una solicitud de archivo HTML, intentar sugerir alternativas
    if '.html' in requested_url:
        print(f"🔍 Intentando encontrar alternativas para: {requested_url}")
        
        # Obtener información de archivos disponibles
        try:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            vista_path = os.path.join(base_dir, '..', 'vista')
            
            if os.path.exists(vista_path):
                available_files = os.listdir(vista_path)
                html_files = [f for f in available_files if f.endswith('.html')]
                
                return jsonify({
                    'error': True,
                    'message': 'Página no encontrada',
                    'status': 404,
                    'requested_url': requested_url,
                    'suggestion': 'Verifica que el archivo exists en la carpeta vista/',
                    'available_html_files': html_files,
                    'vista_path': vista_path
                }), 404
        except:
            pass
    
    return jsonify({
        'error': True,
        'message': 'Página no encontrada',
        'status': 404,
        'requested_url': requested_url
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Maneja errores 500"""
    print(f"❌ Error interno del servidor: {error}")
    return jsonify({
        'error': True,
        'message': 'Error interno del servidor',
        'status': 500,
        'details': str(error)
    }), 500

# ================================================================
# MIDDLEWARE PARA LOGS DE SESIÓN
# ================================================================

@app.before_request
def log_request_info():
    """Log información de cada request (solo para debugging)"""
    # Solo loguear requests importantes, no archivos estáticos
    if request.endpoint and not any(static in request.path for static in ['/css/', '/js/', '/img/', '/assent/']):
        print(f"🔍 Request: {request.method} {request.path} | Session: {'✅' if 'user_id' in session else '❌'} | User: {session.get('user_name', 'Anónimo')}")

# ================================================================
# FUNCIONES ADICIONALES DE UTILIDAD
# ================================================================

def require_login(f):
    """Decorador para rutas que requieren autenticación"""
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            if request.is_json:
                return jsonify({'error': True, 'message': 'Autenticación requerida'}), 401
            else:
                return redirect('/vista/login-trabajador.html')
        return f(*args, **kwargs)
    return decorated_function

def require_role(required_role):
    """Decorador para rutas que requieren un rol específico"""
    from functools import wraps
    
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                if request.is_json:
                    return jsonify({'error': True, 'message': 'Autenticación requerida'}), 401
                else:
                    return redirect('/vista/login-trabajador.html')
            
            if session.get('user_role') != required_role:
                if request.is_json:
                    return jsonify({'error': True, 'message': 'Permisos insuficientes'}), 403
                else:
                    # Redireccionar a la página apropiada según el rol actual
                    current_role = session.get('user_role', 'Trabajador')
                    if current_role == 'Agricultor':
                        return redirect('/vista/dashboard-agricultor.html')
                    elif current_role == 'Administrador':
                        return redirect('/vista/dashboard-admin.html')
                    else:
                        return redirect('/vista/index-trabajador.html')
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# ================================================================
# RUTAS PROTEGIDAS DE EJEMPLO (usar los decoradores)
# ================================================================

@app.route('/api/user/profile', methods=['GET'])
@require_login
def get_user_profile():
    """Obtiene el perfil completo del usuario"""
    try:
        user_id = session['user_id']
        
        # Obtener datos completos del usuario desde la base de datos
        user = execute_query(
            """SELECT ID_Usuario, Nombre, Apellido, Correo, Telefono, Rol, 
                      Estado, Fecha_Registro 
               FROM Usuario WHERE ID_Usuario = %s""",
            (user_id,),
            fetch_one=True
        )
        
        if not user:
            return jsonify({'error': True, 'message': 'Usuario no encontrado'}), 404
        
        return jsonify({
            'error': False,
            'user': {
                'id': user['ID_Usuario'],
                'nombre': user['Nombre'],
                'apellido': user['Apellido'],
                'correo': user['Correo'],
                'telefono': user.get('Telefono', ''),
                'rol': user['Rol'],
                'estado': user['Estado'],
                'fecha_registro': user['Fecha_Registro'].isoformat() if user['Fecha_Registro'] else None
            }
        })
        
    except Exception as e:
        print(f"❌ Error obteniendo perfil: {str(e)}")
        return jsonify({'error': True, 'message': str(e)}), 500

@app.route('/api/admin/users', methods=['GET'])
@require_role('Administrador')
def get_all_users():
    """Obtiene todos los usuarios (solo administradores)"""
    try:
        users = execute_query(
            """SELECT ID_Usuario, Nombre, Apellido, Correo, Telefono, Rol, 
                      Estado, Fecha_Registro 
               FROM Usuario ORDER BY Fecha_Registro DESC"""
        )
        
        return jsonify({
            'error': False,
            'users': users
        })
        
    except Exception as e:
        print(f"❌ Error obteniendo usuarios: {str(e)}")
        return jsonify({'error': True, 'message': str(e)}), 500

if __name__ == '__main__':
    print("=" * 70)
    print("🌱 INICIANDO SERVIDOR AGROMATCH - VERSIÓN DASHBOARD SEPARADO")
    print("=" * 70)
    
    # Verificar estructura de archivos al inicio
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        print(f"📁 Directorio base: {base_dir}")
        
        # Verificar carpetas importantes
        folders_to_check = ['../vista', '../assent/css', '../js', '../img']
        
        for folder in folders_to_check:
            folder_path = os.path.join(base_dir, folder)
            folder_path = os.path.abspath(folder_path)
            
            if os.path.exists(folder_path):
                files_count = len(os.listdir(folder_path))
                print(f"✅ {folder}: {folder_path} ({files_count} archivos)")
            else:
                print(f"❌ {folder}: {folder_path} (NO EXISTE)")
        
        # Verificar específicamente los archivos del dashboard
        print("\n📊 Verificando archivos del dashboard:")
        dashboard_files = {
            'HTML': '../vista/dashboard-agricultor.html',
            'CSS': '../vista/styles.css',
            'JS': '../vista/script.js'
        }
        
        for file_type, file_path in dashboard_files.items():
            full_path = os.path.join(base_dir, file_path)
            full_path = os.path.abspath(full_path)
            
            if os.path.exists(full_path):
                print(f"✅ {file_type}: {full_path}")
            else:
                print(f"❌ {file_type}: {full_path} (NO EXISTE)")
        
    except Exception as e:
        print(f"⚠️ Error verificando estructura: {e}")
    
    print("\n" + "=" * 70)
    print("📍 URLs principales:")
    print("🧪 http://localhost:5000/test")
    print("🔍 http://localhost:5000/check_files")
    print("🔐 http://localhost:5000/check_session")
    print("✅ http://localhost:5000/validate_session")
    print("👤 http://localhost:5000/get_user_session")
    print("🏠 http://localhost:5000/")
    print("👷 http://localhost:5000/vista/login-trabajador.html")
    print("🌾 http://localhost:5000/vista/login-trabajador.html")
    print("📝 http://localhost:5000/vista/registro-trabajador.html")
    print("📝 http://localhost:5000/vista/registro-agricultor.html")
    print("\n🎯 NUEVO DASHBOARD SEPARADO:")
    print("🌱 http://localhost:5000/vista/dashboard-agricultor.html")
    print("📄 http://localhost:5000/styles.css")
    print("⚙️ http://localhost:5000/script.js")
    print("👷 http://localhost:5000/vista/index-trabajador.html")
    print("📄 http://localhost:5000/index-trabajador.css")
    print("⚙️ http://localhost:5000/index-trabajador.js")
    print("=" * 70)
    print("🔧 Funcionalidades del dashboard:")
    print("• Archivos HTML, CSS y JS separados")
    print("• Menú de usuario completo con dropdown")
    print("• Modal de confirmación para logout")
    print("• Integración completa con backend Python")
    print("• Validación de sesiones en tiempo real")
    print("• Responsive design")
    print("=" * 70)
    print("💡 Para probar:")
    print("1. Registra un usuario como 'Agricultor'")
    print("2. Inicia sesión")
    print("3. Accede al dashboard del agricultor")
    print("4. Prueba el menú de usuario (clic en avatar)")
    print("5. Prueba el logout con confirmación")
    print("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=5000)