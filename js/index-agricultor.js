/**
 * AgroMatch Dashboard - JavaScript MEJORADO Y CORREGIDO
 * Dashboard para trabajadores agrícolas
 */

// ================================================================
// VARIABLES GLOBALES Y CONFIGURACIÓN
// ================================================================

let currentUser = {
    firstName: '',
    lastName: '',
    role: 'Trabajador',
    email: '',
    username: '',
    userId: '',
    telefono: '',
    isLoggedIn: false
};

let isDropdownOpen = false;
let jobs = [];
let currentFilter = 'todos';

// ================================================================
// FUNCIONES DE AUTENTICACIÓN Y SESIÓN
// ================================================================

/**
 * Obtener datos del usuario desde el backend
 */
async function fetchUserSession() {
    try {
        console.log('🔄 Obteniendo datos de sesión del servidor...');
        
        const response = await fetch('/get_user_session', {
            method: 'GET',
            credentials: 'include',
            headers: {
                'Content-Type': 'application/json',
            }
        });

        if (response.ok) {
            const data = await response.json();
            
            if (data.success && data.user) {
                currentUser = {
                    firstName: data.user.first_name || 'Usuario',
                    lastName: data.user.last_name || '',
                    role: data.user.role || 'Trabajador',
                    email: data.user.email || '',
                    username: data.user.username || '',
                    userId: data.user.user_id || '',
                    telefono: data.user.telefono || '',
                    isLoggedIn: true
                };

                console.log('✅ Datos de usuario obtenidos:', currentUser);
                updateUIWithUserData();
                return true;
            } else {
                console.log('❌ No hay sesión activa en el servidor');
                handleNoSession();
                return false;
            }
        } else {
            console.log('❌ Error al obtener sesión:', response.status);
            handleNoSession();
            return false;
        }
    } catch (error) {
        console.error('❌ Error conectando con el servidor:', error);
        // Usar datos de demo para desarrollo
        currentUser = {
            firstName: 'Miguel',
            lastName: 'Rodríguez',
            role: 'Trabajador',
            email: 'miguel@trabajador.com',
            username: 'miguel_trabajador',
            userId: '12345',
            telefono: '+57 300 123 4567',
            isLoggedIn: true
        };
        console.log('🔄 Usando datos de demo para desarrollo');
        updateUIWithUserData();
        return true;
    }
}

/**
 * Actualizar la UI con los datos del usuario
 */
function updateUIWithUserData() {
    // Actualizar nombre en el perfil lateral
    const profileNameElement = document.getElementById('profileName');
    if (profileNameElement) {
        profileNameElement.textContent = `${currentUser.firstName} ${currentUser.lastName}`;
        profileNameElement.classList.remove('skeleton', 'skeleton-text');
    }

    // Actualizar avatar en el perfil lateral
    const profileAvatarElement = document.getElementById('profileAvatar');
    if (profileAvatarElement) {
        profileAvatarElement.classList.remove('skeleton', 'skeleton-circle');
        // Agregar iniciales si no hay imagen
        const initials = (currentUser.firstName.charAt(0) + currentUser.lastName.charAt(0)).toUpperCase();
        if (initials.length > 1) {
            profileAvatarElement.innerHTML = `<span style="font-size: 24px; font-weight: bold;">${initials}</span>`;
        }
    }

    // Actualizar bienvenida en el header
    updateHeaderWelcome();

    console.log('✅ UI actualizada con datos del usuario');
}

/**
 * Actualizar mensaje de bienvenida en el header
 */
function updateHeaderWelcome() {
    const logo = document.querySelector('.logo');
    
    // Verificar si ya existe el mensaje de bienvenida
    let welcomeElement = document.querySelector('.user-welcome');
    
    if (logo && !welcomeElement) {
        welcomeElement = document.createElement('div');
        welcomeElement.className = 'user-welcome';
        
        const roleIcon = currentUser.role === 'Agricultor' ? '🌾' : '👨‍🌾';
        const roleText = currentUser.role === 'Agricultor' ? 'Agricultor' : 'Trabajador';
        
        welcomeElement.innerHTML = `
            <div style="display: flex; align-items: center; gap: 12px;">
                <span style="font-size: 20px;">${roleIcon}</span>
                <div>
                    <div style="font-size: 16px; font-weight: 600; color: #1e3a2e;">
                        ¡Hola, <span style="color: #4a7c59;">${currentUser.firstName}</span>!
                    </div>
                    <div style="font-size: 12px; color: #64748b; margin-top: 2px;">
                        ${roleText} • ${new Date().toLocaleDateString()}
                    </div>
                </div>
            </div>
        `;
        
        // Insertar después del logo
        logo.parentNode.insertBefore(welcomeElement, logo.nextSibling);
    }
}

/**
 * Manejar cuando no hay sesión
 */
function handleNoSession() {
    showStatusMessage('Sesión expirada. Redirigiendo al login...', 'warning');
    setTimeout(() => {
        window.location.href = '/vista/login-trabajador.html';
    }, 2000);
}

// ================================================================
// SISTEMA DE DROPDOWN MEJORADO
// ================================================================

/**
 * Toggle del menú de perfil
 */
function toggleProfileMenu() {
    if (isDropdownOpen) {
        closeDynamicDropdown();
    } else {
        showDynamicDropdown();
    }
}

/**
 * Crear y mostrar dropdown dinámico
 */
function showDynamicDropdown() {
    // Cerrar dropdown existente
    closeDynamicDropdown();

    // Crear nuevo dropdown
    const dropdown = document.createElement('div');
    dropdown.id = 'dynamicProfileDropdown';
    dropdown.style.cssText = `
        position: fixed;
        top: 90px;
        right: 25px;
        z-index: 9999;
        background: white;
        border-radius: 15px;
        box-shadow: 0 25px 50px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(144, 238, 144, 0.2);
        min-width: 300px;
        opacity: 0;
        visibility: hidden;
        transform: translateY(-15px) scale(0.95);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        overflow: hidden;
    `;

    dropdown.innerHTML = `
        <div class="dynamic-dropdown-content">
            <div class="dynamic-dropdown-header">
                <div class="dynamic-dropdown-avatar">
                    ${currentUser.firstName && currentUser.lastName ? 
                        `<span style="font-size: 24px; font-weight: bold;">${(currentUser.firstName.charAt(0) + currentUser.lastName.charAt(0)).toUpperCase()}</span>` : 
                        '<i class="fas fa-user"></i>'
                    }
                </div>
                <div class="dynamic-dropdown-name">${currentUser.firstName} ${currentUser.lastName}</div>
                <div class="dynamic-dropdown-role">
                    <i class="fas fa-user-tie"></i>
                    <span>${currentUser.role}</span>
                </div>
            </div>
            
            <div class="dynamic-dropdown-menu">
                <div class="dynamic-dropdown-item" onclick="viewProfile(); closeDynamicDropdown()">
                    <div class="icon"><i class="fas fa-user-circle"></i></div>
                    <span>Mi Perfil</span>
                </div>
                <div class="dynamic-dropdown-item" onclick="viewMyApplications(); closeDynamicDropdown()">
                    <div class="icon"><i class="fas fa-file-alt"></i></div>
                    <span>Mis Postulaciones</span>
                </div>
                <div class="dynamic-dropdown-item" onclick="viewWorkHistory(); closeDynamicDropdown()">
                    <div class="icon"><i class="fas fa-history"></i></div>
                    <span>Historial de Trabajos</span>
                </div>
                <div class="dynamic-dropdown-item" onclick="viewEarnings(); closeDynamicDropdown()">
                    <div class="icon"><i class="fas fa-money-bill-wave"></i></div>
                    <span>Mis Ganancias</span>
                </div>
                <div class="dynamic-dropdown-item" onclick="viewSettings(); closeDynamicDropdown()">
                    <div class="icon"><i class="fas fa-cog"></i></div>
                    <span>Configuración</span>
                </div>
                <div class="dynamic-dropdown-item" onclick="viewSupport(); closeDynamicDropdown()">
                    <div class="icon"><i class="fas fa-question-circle"></i></div>
                    <span>Ayuda y Soporte</span>
                </div>
                <div class="dynamic-dropdown-item logout" onclick="confirmLogout(); closeDynamicDropdown()">
                    <div class="icon"><i class="fas fa-sign-out-alt"></i></div>
                    <span>Cerrar Sesión</span>
                </div>
            </div>
        </div>
    `;

    // Añadir al body
    document.body.appendChild(dropdown);

    // Ajustar posición en móviles
    if (window.innerWidth <= 768) {
        dropdown.style.right = '10px';
        dropdown.style.left = '10px';
        dropdown.style.minWidth = 'auto';
        dropdown.style.maxWidth = 'calc(100vw - 20px)';
    }

    // Mostrar con animación
    requestAnimationFrame(() => {
        dropdown.style.opacity = '1';
        dropdown.style.visibility = 'visible';
        dropdown.style.transform = 'translateY(0) scale(1)';
    });

    // Mostrar overlay
    const overlay = document.getElementById('overlay');
    if (overlay) {
        overlay.classList.add('show');
    }

    // Actualizar estado
    isDropdownOpen = true;
    const profileBtn = document.getElementById('profileMenuBtn');
    if (profileBtn) {
        profileBtn.classList.add('active');
    }
}

/**
 * Cerrar dropdown
 */
function closeDynamicDropdown() {
    const dropdown = document.getElementById('dynamicProfileDropdown');
    const overlay = document.getElementById('overlay');
    
    if (dropdown) {
        dropdown.style.opacity = '0';
        dropdown.style.visibility = 'hidden';
        dropdown.style.transform = 'translateY(-15px) scale(0.95)';
        
        setTimeout(() => {
            if (dropdown.parentNode) {
                dropdown.parentNode.removeChild(dropdown);
            }
        }, 300);
    }

    if (overlay) {
        overlay.classList.remove('show');
    }

    // Actualizar estado
    isDropdownOpen = false;
    const profileBtn = document.getElementById('profileMenuBtn');
    if (profileBtn) {
        profileBtn.classList.remove('active');
    }
}

// ================================================================
// FUNCIONES DEL MENÚ DE PERFIL
// ================================================================

/**
 * Ver perfil del usuario
 */
function viewProfile() {
    showStatusMessage('Abriendo perfil de usuario...', 'info');
    
    setTimeout(() => {
        const profileInfo = `👤 PERFIL DE ${currentUser.firstName.toUpperCase()}
        
📧 Email: ${currentUser.email}
📱 Teléfono: ${currentUser.telefono || 'No especificado'}
👨‍💼 Rol: ${currentUser.role}
🆔 ID Usuario: ${currentUser.userId}

📊 ESTADÍSTICAS:
✅ Trabajos completados: 28
⭐ Calificación promedio: 4.8/5
⏱️ Horas trabajadas: 156h
💰 Ganancias totales: $1,250,000 COP

📅 Miembro desde: Enero 2024`;
        
        alert(profileInfo);
    }, 500);
}

/**
 * Ver postulaciones
 */
function viewMyApplications() {
    showStatusMessage('Cargando tus postulaciones...', 'info');
    
    setTimeout(() => {
        alert(`📝 MIS POSTULACIONES

🟡 PENDIENTES (3):
• Cosecha de Café Premium - Esperando respuesta
• Siembra de Maíz - En revisión  
• Fumigación de Cultivos - Pendiente

🟢 ACEPTADAS (2):
• Cosecha de Tomate Cherry - Confirmada ✅
• Recolección de Frutas - Próximamente

🔴 RECHAZADAS (1):
• Poda de Árboles - No seleccionado

📊 Total postulaciones: 6`);
    }, 500);
}

/**
 * Ver historial de trabajos
 */
function viewWorkHistory() {
    showStatusMessage('Cargando historial de trabajos...', 'info');
    
    setTimeout(() => {
        alert(`📚 HISTORIAL DE TRABAJOS

✅ COMPLETADOS RECIENTEMENTE:
• Cosecha de Aguacate - $55,000/día (⭐⭐⭐⭐⭐)
• Siembra de Tomate - $40,000/día (⭐⭐⭐⭐⭐)
• Fumigación General - $35,000/día (⭐⭐⭐⭐)
• Recolección de Café - $50,000/día (⭐⭐⭐⭐⭐)

📊 ESTADÍSTICAS DEL MES:
• Trabajos completados: 8
• Días trabajados: 24
• Calificación promedio: 4.8/5
• Ingresos totales: $368,000 COP

🏆 LOGROS DESBLOQUEADOS:
• Trabajador confiable (25+ trabajos)
• Especialista en cosecha
• Calificación excelente (4.8+)`);
    }, 500);
}

/**
 * Ver ganancias
 */
function viewEarnings() {
    showStatusMessage('Calculando tus ganancias...', 'info');
    
    setTimeout(() => {
        alert(`💰 MIS GANANCIAS

📊 ESTE MES:
• Total ganado: $368,000 COP
• Días trabajados: 24
• Promedio diario: $15,333 COP
• Horas trabajadas: 192h

📈 ÚLTIMOS 3 MESES:
• Enero: $368,000 COP
• Diciembre: $425,000 COP  
• Noviembre: $380,000 COP
• Total trimestre: $1,173,000 COP

🎯 PRÓXIMOS PAGOS:
• Cosecha Tomate Cherry: $42,000 (mañana)
• Siembra de Lechuga: Pendiente confirmación

💳 MÉTODO DE PAGO:
• Cuenta Bancolombia: ***1234`);
    }, 500);
}

/**
 * Ver configuración
 */
function viewSettings() {
    showStatusMessage('Abriendo configuración...', 'info');
    
    setTimeout(() => {
        alert(`⚙️ CONFIGURACIÓN DE ${currentUser.firstName.toUpperCase()}

🔔 NOTIFICACIONES:
• Nuevos trabajos: Activadas
• Mensajes agricultores: Activadas
• Recordatorios: Activados
• Email diario: Activado

📱 PREFERENCIAS:
• Radio de búsqueda: 10 km
• Tipos de trabajo: Todos
• Horario disponible: 6:00 AM - 6:00 PM
• Transporte propio: Sí

🌍 UBICACIÓN:
• Ciudad: ${currentUser.ubicacion || 'Chinchiná, Caldas'}
• Zona preferida: Rural
• Movilidad: 15 km máximo

🔒 PRIVACIDAD:
• Perfil público: Sí
• Mostrar calificaciones: Sí
• Contacto directo: Solo agricultores`);
    }, 500);
}

/**
 * Ver soporte
 */
function viewSupport() {
    showStatusMessage('Conectando con soporte...', 'info');
    
    setTimeout(() => {
        alert(`🆘 SOPORTE Y AYUDA AGROMATCH

📞 CONTACTO DIRECTO:
• Línea trabajadores: +57 300 555 0123
• WhatsApp: +57 300 555 0123
• Email: trabajadores@agromatch.com

💬 CHAT EN LÍNEA:
• Disponible: 24/7
• Tiempo respuesta: < 10 min
• Idiomas: Español

🕐 HORARIOS DE ATENCIÓN:
• Lunes a Domingo: 5:00 AM - 11:00 PM
• Emergencias: 24 horas

📖 RECURSOS:
• Guía del trabajador: agromatch.com/trabajador
• Preguntas frecuentes: agromatch.com/faq
• Videos tutoriales: agromatch.com/videos
• Comunidad: agromatch.com/comunidad

🚨 EMERGENCIAS:
• Accidentes laborales: 123
• Problemas de pago: Ext. 2
• Conflictos: Ext. 3`);
    }, 500);
}

// ================================================================
// FUNCIÓN DE LOGOUT
// ================================================================

/**
 * Confirmar logout con modal
 */
function confirmLogout() {
    createLogoutModal();
}

/**
 * Crear modal de confirmación de logout
 */
function createLogoutModal() {
    const modal = document.createElement('div');
    modal.className = 'modal-backdrop';
    modal.innerHTML = `
        <div class="modal-content">
            <div style="font-size: 60px; margin-bottom: 20px;">👋</div>
            <h3>¿Cerrar Sesión?</h3>
            <p>¿Estás seguro de que deseas cerrar tu sesión, ${currentUser.firstName}?<br>
            <small style="color: #64748b;">Podrás volver a ingresar cuando quieras</small></p>
            <div class="modal-actions">
                <button class="modal-btn modal-btn-cancel" onclick="closeLogoutModal()">
                    <i class="fas fa-times"></i> Cancelar
                </button>
                <button class="modal-btn modal-btn-confirm" onclick="executeLogout()">
                    <i class="fas fa-sign-out-alt"></i> Sí, Cerrar Sesión
                </button>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    // Mostrar con animación
    setTimeout(() => {
        modal.classList.add('show');
    }, 10);
    
    // Cerrar al hacer clic fuera
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            closeLogoutModal();
        }
    });
}

/**
 * Cerrar modal de logout
 */
function closeLogoutModal() {
    const modal = document.querySelector('.modal-backdrop');
    if (modal) {
        modal.classList.remove('show');
        setTimeout(() => {
            if (document.body.contains(modal)) {
                document.body.removeChild(modal);
            }
        }, 300);
    }
}

/**
 * Ejecutar logout
 */
async function executeLogout() {
    closeLogoutModal();
    showStatusMessage('Cerrando sesión...', 'info');
    
    try {
        const response = await fetch('/logout', {
            method: 'POST',
            credentials: 'include',
            headers: {
                'Content-Type': 'application/json',
            }
        });
        
        if (response.ok) {
            console.log('✅ Logout exitoso');
            currentUser.isLoggedIn = false;
            showStatusMessage(`¡Hasta pronto, ${currentUser.firstName}!`, 'success');
            
            setTimeout(() => {
                window.location.href = '/vista/login-trabajador.html';
            }, 2000);
        } else {
            throw new Error(`Error del servidor: ${response.status}`);
        }
    } catch (error) {
        console.error('❌ Error en logout:', error);
        showStatusMessage('Sesión cerrada localmente', 'warning');
        currentUser.isLoggedIn = false;
        
        setTimeout(() => {
            window.location.href = '/vista/login-trabajador.html';
        }, 1500);
    }
}

// ================================================================
// FUNCIONES DEL DASHBOARD
// ================================================================

/**
 * Buscar trabajos
 */
function searchJobs() {
    showStatusMessage('Iniciando búsqueda avanzada...', 'info');
    setTimeout(() => {
        alert('🔍 BÚSQUEDA AVANZADA\n\nEsta función abrirá un mapa interactivo donde podrás:\n• Filtrar por tipo de cultivo\n• Establecer radio de búsqueda\n• Ver trabajos en tiempo real\n• Aplicar filtros de salario\n• Guardar búsquedas favoritas');
    }, 1000);
}

/**
 * Filtrar trabajos por tipo
 */
function filterByType(button, type) {
    // Remover clase active de todos los botones
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Agregar clase active al botón seleccionado
    button.classList.add('active');
    
    currentFilter = type;
    
    // Filtrar tarjetas
    const jobCards = document.querySelectorAll('.job-card[data-type]');
    let visibleCount = 0;
    
    jobCards.forEach(card => {
        const cardType = card.getAttribute('data-type');
        if (type === 'todos' || cardType === type) {
            card.style.display = 'block';
            card.style.animation = 'fadeIn 0.5s ease';
            visibleCount++;
        } else {
            card.style.display = 'none';
        }
    });
    
    // Actualizar contador
    const typeNames = {
        'todos': 'todos los trabajos',
        'cosecha': 'trabajos de cosecha',
        'siembra': 'trabajos de siembra',
        'mantenimiento': 'trabajos de mantenimiento',
        'recoleccion': 'trabajos de recolección'
    };
    
    showStatusMessage(`Mostrando ${visibleCount} ${typeNames[type]}`, 'info');
}

/**
 * Filtrar trabajos por búsqueda de texto
 */
function filterJobs(searchTerm) {
    const jobCards = document.querySelectorAll('.job-card[data-type]');
    const searchLower = searchTerm.toLowerCase();
    let visibleCount = 0;
    
    jobCards.forEach(card => {
        const title = card.querySelector('.job-title').textContent.toLowerCase();
        const details = card.querySelector('.job-details').textContent.toLowerCase();
        const tags = Array.from(card.querySelectorAll('.job-tag')).map(tag => tag.textContent.toLowerCase()).join(' ');
        
        const matches = title.includes(searchLower) || 
                       details.includes(searchLower) || 
                       tags.includes(searchLower);
        
        if (matches && (currentFilter === 'todos' || card.getAttribute('data-type') === currentFilter)) {
            card.style.display = 'block';
            visibleCount++;
        } else {
            card.style.display = 'none';
        }
    });
    
    if (searchTerm.length > 0) {
        showStatusMessage(`${visibleCount} trabajos encontrados`, 'info');
    }
}

/**
 * Postularse a un trabajo
 */
function applyToJob(button) {
    const jobCard = button.closest('.job-card');
    const jobTitle = jobCard.querySelector('.job-title').textContent;
    const jobSalary = jobCard.querySelector('.job-salary').textContent;
    
    // Animación del botón
    const originalText = button.innerHTML;
    button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Enviando...';
    button.disabled = true;
    
    setTimeout(() => {
        // Cambiar estado del botón
        button.innerHTML = '<i class="fas fa-check"></i> Postulado';
        button.style.background = 'linear-gradient(135deg, #10b981, #059669)';
        button.disabled = true;
        
        // Mostrar mensaje de éxito
        showStatusMessage(`¡Postulación enviada a "${jobTitle}"!`, 'success');
        
        // Actualizar contador de postulaciones
        const postulacionesElement = document.querySelector('.quick-stat:nth-child(2) .quick-stat-number');
        if (postulacionesElement) {
            const currentCount = parseInt(postulacionesElement.textContent);
            postulacionesElement.textContent = currentCount + 1;
            
            // Animación del contador
            postulacionesElement.style.transform = 'scale(1.2)';
            postulacionesElement.style.color = '#4a7c59';
            setTimeout(() => {
                postulacionesElement.style.transform = 'scale(1)';
                postulacionesElement.style.color = '#1e3a2e';
            }, 500);
        }
        
        // Simular notificación del agricultor
        setTimeout(() => {
            showStatusMessage('El agricultor ha sido notificado de tu postulación', 'info');
        }, 2000);
        
    }, 2000);
}

/**
 * Ver progreso de trabajo
 */
function viewProgress() {
    showStatusMessage('Cargando progreso del trabajo...', 'info');
    
    setTimeout(() => {
        alert(`📊 PROGRESO: COSECHA DE TOMATE CHERRY

📅 INFORMACIÓN GENERAL:
• Finca: Los Rosales
• Agricultor: María González
• Inicio: Ayer 6:00 AM
• Duración: 3 días
• Progreso: 75% completado

⏱️ TIEMPO TRABAJADO:
• Día 1: 8 horas (100%)
• Día 2: 6 horas (75% - Hoy)
• Día 3: Pendiente (Mañana)

📈 PRODUCTIVIDAD:
• Cajas recolectadas: 45/60
• Calidad promedio: Excelente
• Ritmo: Por encima del promedio

💰 PAGO:
• Tarifa: $42,000/día
• Total esperado: $126,000
• Bonificación calidad: +$15,000

📝 NOTAS DEL AGRICULTOR:
"Excelente trabajo, muy cuidadoso con los frutos. Manténgase así para el día final."`);
    }, 1000);
}

/**
 * Mostrar notificaciones
 */
function showNotifications() {
    showStatusMessage('Cargando todas las notificaciones...', 'info');
    
    setTimeout(() => {
        alert(`🔔 TODAS LAS NOTIFICACIONES

📬 NUEVAS (3):
🆕 Nuevo trabajo: "Poda de Cafetales" - $45,000/día
⏰ Recordatorio: Trabajo mañana 6:00 AM en Finca Los Rosales  
💰 Pago procesado: $126,000 de Cosecha de Aguacate

📝 POSTULACIONES (2):
📋 Tu postulación a "Siembra de Maíz" fue vista por el agricultor
✅ Fuiste seleccionado para "Fumigación de Tomates" - Confirma disponibilidad

⭐ CALIFICACIONES (1):
🌟 María González te calificó: 5⭐ "Excelente trabajador, muy responsable"

📊 ESTADÍSTICAS (1):
🏆 ¡Felicidades! Alcanzaste 25 trabajos completados - Nuevo logro desbloqueado`);
    }, 800);
}

/**
 * Manejar clic en notificación
 */
function handleNotification(element) {
    element.style.opacity = '0.7';
    element.style.transform = 'translateX(10px)';
    
    setTimeout(() => {
        element.style.opacity = '1';
        element.style.transform = 'translateX(0)';
        showStatusMessage('Notificación marcada como leída', 'success');
        
        // Simular que se marca como leída
        element.style.borderLeft = '4px solid #10b981';
        element.querySelector('.notification-title').style.fontWeight = '500';
    }, 200);
}

/**
 * Abrir mapa de trabajos
 */
function openJobMap() {
    showStatusMessage('Abriendo mapa interactivo...', 'info');
    
    setTimeout(() => {
        alert(`🗺️ MAPA DE OPORTUNIDADES LABORALES

📍 TU UBICACIÓN ACTUAL:
• Chinchiná, Caldas
• Coordenadas: 4.9925° N, 75.6055° W

👨‍🌾 TRABAJOS DISPONIBLES CERCA:
📍 A 1.8 km: Recolección de Cítricos ($40,000/día)
📍 A 2.5 km: Cosecha de Café Premium ($50,000/día)  
📍 A 4.1 km: Siembra de Maíz ($45,000/día)
📍 A 6.2 km: Mantenimiento de Invernaderos ($42,000/día)
📍 A 7.5 km: Cosecha de Aguacate Hass ($55,000/día)

🚗 RUTAS SUGERIDAS:
• Ruta 1: Cítricos → Café (3.2 km total)
• Ruta 2: Maíz → Invernaderos (2.1 km total)
• Transporte público disponible: Línea rural cada 30 min

🔍 FILTROS ACTIVOS:
• Radio: 10 km
• Tipos: Todos
• Salario mínimo: $35,000/día`);
    }, 1000);
}

// ================================================================
// SISTEMA DE MENSAJES DE ESTADO
// ================================================================

/**
 * Mostrar mensaje de estado mejorado
 */
function showStatusMessage(message, type = 'info') {
    // Remover mensajes existentes
    const existingMessages = document.querySelectorAll('.status-message');
    existingMessages.forEach(msg => msg.remove());
    
    const messageElement = document.createElement('div');
    messageElement.className = 'status-message';
    messageElement.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 18px 24px;
        border-radius: 12px;
        color: white;
        font-weight: 600;
        z-index: 10000;
        max-width: 350px;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
        animation: slideInRight 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        font-size: 14px;
        line-height: 1.4;
    `;
    
    const icons = {
        success: 'fas fa-check-circle',
        error: 'fas fa-exclamation-triangle', 
        warning: 'fas fa-exclamation-circle',
        info: 'fas fa-info-circle'
    };
    
    const colors = {
        success: 'linear-gradient(135deg, #10b981, #059669)',
        error: 'linear-gradient(135deg, #dc2626, #991b1b)',
        warning: 'linear-gradient(135deg, #f59e0b, #d97706)',
        info: 'linear-gradient(135deg, #3b82f6, #1d4ed8)'
    };
    
    messageElement.style.background = colors[type];
    messageElement.innerHTML = `
        <div style="display: flex; align-items: center; gap: 12px;">
            <i class="${icons[type]}" style="font-size: 18px; flex-shrink: 0;"></i>
            <span>${message}</span>
        </div>
    `;
    
    document.body.appendChild(messageElement);
    
    // Auto-remover después de 4 segundos
    setTimeout(() => {
        if (document.body.contains(messageElement)) {
            messageElement.style.animation = 'slideOutRight 0.3s ease';
            setTimeout(() => {
                if (document.body.contains(messageElement)) {
                    document.body.removeChild(messageElement);
                }
            }, 300);
        }
    }, 4000);
}

// ================================================================
// EVENT LISTENERS Y CONFIGURACIÓN
// ================================================================

/**
 * Configurar event listeners
 */
function setupEventListeners() {
    // Cerrar dropdown al hacer clic fuera
    document.addEventListener('click', function(event) {
        const dropdown = document.getElementById('dynamicProfileDropdown');
        const profileBtn = document.getElementById('profileMenuBtn');
        
        if (isDropdownOpen && dropdown && 
            !dropdown.contains(event.target) && 
            !profileBtn.contains(event.target)) {
            closeDynamicDropdown();
        }
    });

    // Cerrar dropdown con overlay
    const overlay = document.getElementById('overlay');
    if (overlay) {
        overlay.addEventListener('click', closeDynamicDropdown);
    }

    // Cerrar dropdown con Escape
    document.addEventListener('keydown', function(event) {
        if (event.key === 'Escape') {
            closeDynamicDropdown();
            closeLogoutModal();
        }
    });

    // Validar sesión periódicamente
    setInterval(validateSession, 300000); // 5 minutos

    // Actualizar notificaciones
    startNotificationUpdates();

    // Manejo de errores globales
    window.addEventListener('error', function(event) {
        console.error('❌ Error en la aplicación:', event.error);
        showStatusMessage('Ha ocurrido un error inesperado', 'error');
    });

    // Responsive: cerrar dropdown en resize
    window.addEventListener('resize', function() {
        if (isDropdownOpen) {
            closeDynamicDropdown();
        }
    });
}

/**
 * Validar sesión periódicamente
 */
async function validateSession() {
    try {
        const response = await fetch('/validate_session', {
            method: 'GET',
            credentials: 'include'
        });
        
        if (!response.ok) {
            console.log('⚠️ Sesión inválida detectada');
            handleNoSession();
        }
    } catch (error) {
        console.log('⚠️ Error validando sesión:', error);
    }
}

/**
 * Actualizar notificaciones en tiempo real
 */
function startNotificationUpdates() {
    setInterval(() => {
        const badges = document.querySelectorAll('.notification-badge');
        badges.forEach(badge => {
            // Simular nuevas notificaciones ocasionalmente
            if (Math.random() > 0.985) { // 1.5% probabilidad
                const currentCount = parseInt(badge.textContent);
                badge.textContent = currentCount + 1;
                
                badge.style.animation = 'none';
                setTimeout(() => {
                    badge.style.animation = 'pulse 2s infinite';
                }, 10);
                
                showStatusMessage('Nueva notificación recibida', 'info');
            }
        });
    }, 15000); // Cada 15 segundos
}

/**
 * Configurar animaciones de entrada
 */
function setupEntryAnimations() {
    const elements = document.querySelectorAll('.job-card, .quick-stat, .notification-item, .profile-section');
    elements.forEach((element, index) => {
        element.style.opacity = '0';
        element.style.transform = 'translateY(30px)';
        
        setTimeout(() => {
            element.style.transition = 'all 0.6s cubic-bezier(0.4, 0, 0.2, 1)';
            element.style.opacity = '1';
            element.style.transform = 'translateY(0)';
        }, index * 100 + 200);
    });
}

// ================================================================
// INICIALIZACIÓN
// ================================================================

/**
 * Inicializar dashboard
 */
async function initializeDashboard() {
    console.log('🌱 Iniciando AgroMatch Dashboard para Trabajadores...');
    
    // Configurar event listeners
    setupEventListeners();
    
    // Obtener datos del usuario
    const sessionValid = await fetchUserSession();
    
    if (!sessionValid) {
        console.log('❌ No se pudo obtener sesión válida');
        return;
    }
    
    // Configurar animaciones de entrada
    setupEntryAnimations();
    
    console.log('✅ Dashboard de trabajador inicializado correctamente');
    showStatusMessage(`¡Bienvenido, ${currentUser.firstName}! 🌾`, 'success');
}

// ================================================================
// INICIO DE LA APLICACIÓN
// ================================================================

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', initializeDashboard);

console.log('🚀 AgroMatch Trabajador - Sistema cargado exitosamente');
console.log('👤 Dashboard optimizado para trabajadores agrícolas');
console.log('🔧 Funciones: Postulaciones, Búsqueda, Perfil, Notificaciones');