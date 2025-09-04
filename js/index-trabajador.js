// Variables globales
let appliedJobs = [];
let userData = null;

// Función para cargar datos del usuario al inicializar la página
async function loadUserData() {
    try {
        console.log('Cargando datos del usuario...');
        
        const response = await fetch('/get_user_session');
        
        if (!response.ok) {
            if (response.status === 401) {
                console.log('No hay sesión activa, redirigiendo al login');
                window.location.href = '/vista/login-trabajador.html';
                return;
            }
            throw new Error(`HTTP ${response.status}`);
        }
        
        const data = await response.json();
        console.log('Datos recibidos:', data);
        
        if (data.success && data.user) {
            userData = data.user;
            updateUIWithUserData(userData);
        } else {
            throw new Error(data.error || 'No se pudieron cargar los datos del usuario');
        }
        
    } catch (error) {
        console.error('Error cargando datos del usuario:', error);
        showErrorMessage('Error al cargar los datos del usuario. Intenta recargar la página.');
        
        setTimeout(() => {
            showDefaultUserData();
        }, 2000);
    }
}

// Función para actualizar la UI con los datos del usuario
function updateUIWithUserData(user) {
    console.log('Actualizando UI con datos del usuario:', user);
    
    const profileNameEl = document.getElementById('profileName');
    const fullName = `${user.first_name} ${user.last_name}`.trim();
    const displayName = fullName || user.username || 'Usuario';
    
    profileNameEl.textContent = displayName;
    profileNameEl.classList.remove('skeleton', 'skeleton-text');
    
    const profileAvatarEl = document.getElementById('profileAvatar');
    const initials = getInitials(user.first_name, user.last_name);
    profileAvatarEl.innerHTML = `<span style="font-size: 24px; font-weight: bold;">${initials}</span>`;
    profileAvatarEl.classList.remove('skeleton', 'skeleton-circle');
    
    if (user.email) {
        console.log('Email del usuario:', user.email);
    }
    
    if (user.role) {
        console.log('Rol del usuario:', user.role);
        if (user.role !== 'Trabajador') {
            console.warn('Usuario no es trabajador:', user.role);
        }
    }
    
    profileNameEl.style.opacity = '0';
    profileAvatarEl.style.opacity = '0';
    
    setTimeout(() => {
        profileNameEl.style.transition = 'opacity 0.5s ease';
        profileAvatarEl.style.transition = 'opacity 0.5s ease';
        profileNameEl.style.opacity = '1';
        profileAvatarEl.style.opacity = '1';
    }, 100);
}

// Función para obtener iniciales del nombre
function getInitials(firstName, lastName) {
    let initials = '';
    
    if (firstName) {
        initials += firstName.charAt(0).toUpperCase();
    }
    
    if (lastName) {
        initials += lastName.charAt(0).toUpperCase();
    }
    
    if (!initials) {
        return '<i class="fas fa-user"></i>';
    }
    
    return initials;
}

// Función para mostrar datos por defecto en caso de error
function showDefaultUserData() {
    const profileNameEl = document.getElementById('profileName');
    const profileAvatarEl = document.getElementById('profileAvatar');
    
    profileNameEl.textContent = 'Usuario';
    profileNameEl.classList.remove('skeleton', 'skeleton-text');
    
    profileAvatarEl.innerHTML = '<i class="fas fa-user"></i>';
    profileAvatarEl.classList.remove('skeleton', 'skeleton-circle');
}

// Función para mostrar mensaje de error
function showErrorMessage(message) {
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error-message';
    errorDiv.textContent = message;
    
    const container = document.querySelector('.container');
    container.insertBefore(errorDiv, container.firstChild);
    
    setTimeout(() => {
        errorDiv.remove();
    }, 5000);
}

// FUNCIÓN PRINCIPAL DEL MENÚ - CORREGIDA PARA FUNCIONAR
function toggleProfileMenu() {
    console.log('Click en menú detectado');
    
    const dropdown = document.getElementById('profileDropdown');
    
    if (!dropdown) {
        console.error('No se encontró profileDropdown');
        return;
    }
    
    const isVisible = dropdown.style.display === 'block';
    
    if (isVisible) {
        // OCULTAR
        dropdown.style.display = 'none';
        dropdown.style.opacity = '0';
        dropdown.style.transform = 'translateY(-10px)';
    } else {
        // MOSTRAR
        dropdown.style.display = 'block';
        dropdown.style.opacity = '1';
        dropdown.style.transform = 'translateY(0)';
        dropdown.style.transition = 'all 0.3s ease';
    }
}

// Cerrar menú de perfil al hacer click fuera
document.addEventListener('click', function(event) {
    const profileMenu = document.querySelector('.profile-menu');
    const dropdown = document.getElementById('profileDropdown');
    
    if (!profileMenu || !dropdown) return;
    
    if (!profileMenu.contains(event.target) && dropdown.style.display === 'block') {
        dropdown.style.display = 'none';
        dropdown.style.opacity = '0';
        dropdown.style.transform = 'translateY(-10px)';
    }
});

// Función mejorada para cerrar sesión
async function logout() {
    try {
        console.log('Cerrando sesión...');
        
        const response = await fetch('/logout', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            console.log('Sesión cerrada correctamente');
            userData = null;
            window.location.href = '/vista/login-trabajador.html';
        } else {
            throw new Error(data.error || 'Error cerrando sesión');
        }
        
    } catch (error) {
        console.error('Error cerrando sesión:', error);
        alert('Error al cerrar sesión. Recargando la página...');
        window.location.reload();
    }
}

// Funciones del menú de perfil
function showProfile() {
    const dropdown = document.getElementById('profileDropdown');
    if (dropdown) {
        dropdown.style.display = 'none';
        dropdown.style.opacity = '0';
        dropdown.style.transform = 'translateY(-10px)';
    }
    
    if (userData) {
        alert(`Perfil de Usuario:\n\nNombre: ${userData.first_name} ${userData.last_name}\nEmail: ${userData.email}\nRol: ${userData.role}\nID: ${userData.user_id}`);
    } else {
        alert('Cargando datos del perfil...');
    }
}

function showStats() {
    const dropdown = document.getElementById('profileDropdown');
    if (dropdown) {
        dropdown.style.display = 'none';
        dropdown.style.opacity = '0';
        dropdown.style.transform = 'translateY(-10px)';
    }
    
    alert('Mis Estadísticas:\n\n• Trabajos completados: 28\n• Horas trabajadas: 156h\n• Calificación promedio: 4.8\n• Trabajos este mes: 5');
}

function showSettings() {
    const dropdown = document.getElementById('profileDropdown');
    if (dropdown) {
        dropdown.style.display = 'none';
        dropdown.style.opacity = '0';
        dropdown.style.transform = 'translateY(-10px)';
    }
    
    alert('Configuración:\n\n• Notificaciones\n• Preferencias de trabajo\n• Radio de búsqueda\n• Configuración de perfil');
}

// Función para aplicar a un trabajo
function applyToJob(button) {
    const jobCard = button.closest('.job-card');
    const jobTitle = jobCard.querySelector('.job-title').textContent;
    
    button.innerHTML = '<div class="loading"></div> Aplicando...';
    button.disabled = true;
    
    setTimeout(() => {
        button.innerHTML = '<i class="fas fa-check"></i> Postulado ✓';
        button.classList.add('success-check');
        appliedJobs.push(jobTitle);
        
        const postulacionesCounter = document.querySelector('.quick-stat-number');
        postulacionesCounter.textContent = parseInt(postulacionesCounter.textContent) + 1;
        
        setTimeout(() => {
            const userName = userData ? userData.first_name : 'Usuario';
            alert(`¡Postulación enviada exitosamente, ${userName}!\n\nTrabajo: ${jobTitle}\n\nEl agricultor revisará tu perfil y te contactará pronto.`);
        }, 500);
        
    }, 2000);
}

// Función para buscar trabajos
function searchJobs() {
    const searchInput = document.querySelector('.search-bar');
    searchInput.focus();
    alert('Sistema de búsqueda avanzada:\n• Por ubicación\n• Por tipo de cultivo\n• Por rango de pago\n• Por disponibilidad');
}

// Función para filtrar por tipo
function filterByType(button, type) {
    document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
    button.classList.add('active');
    
    const jobCards = document.querySelectorAll('.job-card[data-type]');
    jobCards.forEach(card => {
        if (type === 'todos' || card.dataset.type === type) {
            card.style.display = 'block';
            card.style.animation = 'fadeIn 0.5s ease';
        } else {
            card.style.display = 'none';
        }
    });
}

// Función para filtrar trabajos por búsqueda
function filterJobs(searchTerm) {
    const jobCards = document.querySelectorAll('.job-card[data-type]');
    const searchLower = searchTerm.toLowerCase();
    
    jobCards.forEach(card => {
        const title = card.querySelector('.job-title').textContent.toLowerCase();
        const details = card.querySelector('.job-details').textContent.toLowerCase();
        const tags = Array.from(card.querySelectorAll('.job-tag'))
            .map(tag => tag.textContent.toLowerCase()).join(' ');
        
        if (title.includes(searchLower) || details.includes(searchLower) || tags.includes(searchLower)) {
            card.style.display = 'block';
            card.style.animation = 'fadeIn 0.5s ease';
        } else {
            card.style.display = 'none';
        }
    });
}

// Función para ver progreso del trabajo actual
function viewProgress() {
    const userName = userData ? userData.first_name : 'Usuario';
    alert(`Progreso del Trabajo - ${userName}:\n\n• Día 2 de 3 completado\n• 75% de avance\n• 500kg recolectados de 650kg objetivo\n• Calificación actual: 5 estrellas`);
}

// Función para mostrar notificaciones
function showNotifications() {
    alert('Centro de Notificaciones:\n\n• 1 nuevo trabajo disponible\n• 1 recordatorio de trabajo\n• 0 mensajes de agricultores');
}

// Función para abrir mapa de trabajos
function openJobMap() {
    alert('Mapa Interactivo de Trabajos:\n\n• 8 trabajos disponibles en tu área\n• Filtros por distancia y pago\n• Navegación GPS integrada\n• Vista satelital de fincas');
}

// Función para manejar notificaciones
function handleNotification(element) {
    element.style.opacity = '0.7';
    element.style.transform = 'translateX(10px)';
    
    setTimeout(() => {
        element.style.opacity = '1';
        element.style.transform = 'translateX(0)';
        
        const title = element.querySelector('.notification-title').textContent;
        if (title.includes('Nuevo trabajo')) {
            alert('¡Nuevo trabajo encontrado!\n\nSe ha agregado un trabajo de cosecha de aguacate cerca de ti. ¿Deseas ver los detalles?');
        } else {
            alert('Recordatorio guardado\n\nTe enviaremos una notificación 1 hora antes del inicio del trabajo.');
        }
    }, 200);
}

// Inicializar la página cuando se carga
document.addEventListener('DOMContentLoaded', function() {
    console.log('Inicializando dashboard de trabajador...');
    
    loadUserData();
    
    const jobCards = document.querySelectorAll('.job-card');
    jobCards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        
        setTimeout(() => {
            card.style.transition = 'all 0.6s cubic-bezier(0.4, 0, 0.2, 1)';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 150);
    });

    const quickStats = document.querySelectorAll('.quick-stat');
    quickStats.forEach((stat, index) => {
        const number = stat.querySelector('.quick-stat-number');
        const finalNumber = parseInt(number.textContent);
        
        let currentNumber = 0;
        const increment = finalNumber / 30;
        const counter = setInterval(() => {
            currentNumber += increment;
            if (currentNumber >= finalNumber) {
                number.textContent = finalNumber;
                clearInterval(counter);
            } else {
                number.textContent = Math.floor(currentNumber);
            }
        }, 50);
    });

    setInterval(async () => {
        try {
            const response = await fetch('/check_session');
            const data = await response.json();
            
            if (!data.authenticated) {
                console.log('Sesión expirada, redirigiendo al login');
                window.location.href = '/vista/login-trabajador.html';
            }
        } catch (error) {
            console.error('Error verificando sesión:', error);
        }
    }, 5 * 60 * 1000);
});

// Actualización en tiempo real de notificaciones
setInterval(() => {
    const badge = document.querySelector('.notification-badge');
    if (badge && Math.random() > 0.98) {
        const currentCount = parseInt(badge.textContent);
        badge.textContent = currentCount + 1;
        
        badge.style.animation = 'none';
        badge.offsetHeight;
        badge.style.animation = 'pulse 2s infinite';
    }
}, 1000);

// Función para actualizar trabajos disponibles
setInterval(() => {
    const trabajosCercaCount = document.querySelector('.quick-stat-number');
    if (trabajosCercaCount && Math.random() > 0.95) {
        const current = parseInt(trabajosCercaCount.textContent);
        const change = Math.random() > 0.5 ? 1 : -1;
        const newCount = Math.max(0, current + change);
        
        trabajosCercaCount.style.color = change > 0 ? '#4a7c59' : '#e74c3c';
        trabajosCercaCount.textContent = newCount;
        
        setTimeout(() => {
            trabajosCercaCount.style.color = '#4a7c59';
        }, 1000);
    }
}, 5000);

// Atajos de teclado
document.addEventListener('keydown', function(e) {
    if (e.ctrlKey || e.metaKey) {
        switch(e.key) {
            case 'f':
                e.preventDefault();
                const searchBar = document.querySelector('.search-bar');
                if (searchBar) searchBar.focus();
                break;
            case 'n':
                e.preventDefault();
                showNotifications();
                break;
            case 'm':
                e.preventDefault();
                openJobMap();
                break;
        }
    }
});