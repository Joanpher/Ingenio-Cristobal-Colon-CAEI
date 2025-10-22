from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from datetime import datetime, timedelta
import json
import random

app = Flask(__name__)
app.secret_key = 'ingenio-cristobal-colon-2025'

# DATOS DE EQUIPOS
# Lista completa de maquinaria del Ingenio Cristóbal Colón
# Incluye 55 equipos (48 originales + 7 adicionales = 15% expansión)
EQUIPOS_DATA = [
    {'id': 1, 'nombre': 'Mesa de Caña', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 2, 'nombre': 'COGENERACION', 'tipo': 'Generación', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 3, 'nombre': 'TANQUE JUGO FILTRADO', 'tipo': 'Almacenamiento', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 4, 'nombre': 'TANQUE JUGO PRIMARIO', 'tipo': 'Almacenamiento', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 5, 'nombre': 'AGRICOLA', 'tipo': 'Agrícola', 'estado': 'Mantenimiento', 'fallas_año': 6},
    {'id': 6, 'nombre': 'Tanque filtrado', 'tipo': 'Almacenamiento', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 7, 'nombre': 'NIVELADOR DE CAÑA 01', 'tipo': 'Nivelación', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 8, 'nombre': 'CHUTER 04', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 9, 'nombre': 'CONDUCTOR METALICO DE CAÑA 01', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 1},
    {'id': 10, 'nombre': 'CHUTER 03', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 11, 'nombre': 'MOLINO 03', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 12, 'nombre': 'TQ DEL PRIMARIO', 'tipo': 'Almacenamiento', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 13, 'nombre': 'CHUTER 02', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 14, 'nombre': 'Tanque Primario', 'tipo': 'Almacenamiento', 'estado': 'Operativo', 'fallas_año': 1},
    {'id': 15, 'nombre': 'Caldera', 'tipo': 'Generación', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 16, 'nombre': 'CONDUCTOR DE CAÑA 02', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 17, 'nombre': 'PICADORA DE CAÑA', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 6},
    {'id': 18, 'nombre': 'Fermentadores', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 19, 'nombre': 'MOLINO 02', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 20, 'nombre': 'MOLINO 04', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 21, 'nombre': 'PUENTE GRUA 01', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 22, 'nombre': 'DESFIBRADORA DE CAÑA', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 6},
    {'id': 23, 'nombre': 'FERMENTACION', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 24, 'nombre': 'CONDUCTOR DE BAGAZO 01', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 25, 'nombre': 'INTERMEDIO 01', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 26, 'nombre': 'GRUA DE HILO', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 27, 'nombre': 'INTERMEDIO 03', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 28, 'nombre': 'PRE-PICADORA', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 29, 'nombre': 'Molino 1', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 30, 'nombre': 'Conductor de caña 1', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 6},
    {'id': 31, 'nombre': 'MOLINO 01', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 32, 'nombre': 'Picadora y Desfibradora', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 33, 'nombre': 'BOMBA DE JUGO MIXTO 01', 'tipo': 'Bombeo', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 34, 'nombre': 'INTERMEDIO 02', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 35, 'nombre': 'CHUTER 05', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 36, 'nombre': 'PUENTE GRUA 02', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 37, 'nombre': 'MOLINO 05', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 38, 'nombre': 'Bomba filtrado B', 'tipo': 'Bombeo', 'estado': 'Operativo', 'fallas_año': 1},
    {'id': 39, 'nombre': 'BANDA 50', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 40, 'nombre': 'FILTRO ESTATICO', 'tipo': 'Filtración', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 41, 'nombre': 'Molino 3', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 42, 'nombre': 'BOMBA DE JUGO FILTRADO 1', 'tipo': 'Bombeo', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 43, 'nombre': 'BANDA DE BAGAZO 1', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 44, 'nombre': 'Turbina 1', 'tipo': 'Generación', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 45, 'nombre': 'CALDERA', 'tipo': 'Generación', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 46, 'nombre': 'GRUA 1', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 47, 'nombre': 'Nivelador', 'tipo': 'Nivelación', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 48, 'nombre': 'TQ DEL JUGO FILTRADO', 'tipo': 'Almacenamiento', 'estado': 'Operativo', 'fallas_año': 6},
    # Equipos adicionales (15% expansión)
    {'id': 49, 'nombre': 'CHUTER 06', 'tipo': 'Transporte', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 50, 'nombre': 'MOLINO 06', 'tipo': 'Molino', 'estado': 'Operativo', 'fallas_año': 4},
    {'id': 51, 'nombre': 'BOMBA CENTRIFUGA 02', 'tipo': 'Bombeo', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 52, 'nombre': 'EVAPORADOR 01', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 2},
    {'id': 53, 'nombre': 'CRISTALIZADOR 01', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 3},
    {'id': 54, 'nombre': 'CENTRIFUGA 01', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 5},
    {'id': 55, 'nombre': 'SECADOR DE AZUCAR', 'tipo': 'Procesamiento', 'estado': 'Operativo', 'fallas_año': 2},
]

# DATOS DE FALLAS
# Registro histórico de fallas con información detallada
# Incluye: equipo afectado, descripción, tiempo de reparación, costo y estado
FALLAS_DATA = [
    {'id': 1, 'equipo': 'Mesa de Caña', 'falla': 'Atasco por acumulación de hoja y tierra', 'tiempo_reparacion': 16, 'costo': 60000, 'fecha': '2025-01-15', 'estado': 'Reparado'},
    {'id': 2, 'equipo': 'COGENERACION', 'falla': 'Baja generación eléctrica intermitente', 'tiempo_reparacion': 96, 'costo': 600000, 'fecha': '2025-02-03', 'estado': 'En reparación'},
    {'id': 3, 'equipo': 'TANQUE JUGO FILTRADO', 'falla': 'Fugas en bridas', 'tiempo_reparacion': 24, 'costo': 89700, 'fecha': '2025-01-28', 'estado': 'Reparado'},
    {'id': 4, 'equipo': 'TANQUE JUGO PRIMARIO', 'falla': 'Sedimentación excesiva', 'tiempo_reparacion': 21, 'costo': 78000, 'fecha': '2025-02-10', 'estado': 'Reparado'},
    {'id': 5, 'equipo': 'Tanque filtrado', 'falla': 'Obstrucción en salida de filtro', 'tiempo_reparacion': 21, 'costo': 78000, 'fecha': '2025-02-18', 'estado': 'Reparado'},
    {'id': 6, 'equipo': 'NIVELADOR DE CAÑA 01', 'falla': 'Nivel irregular / atascos', 'tiempo_reparacion': 16, 'costo': 60000, 'fecha': '2024-11-20', 'estado': 'Reparado'},
    {'id': 7, 'equipo': 'CHUTER 04', 'falla': 'Caída irregular de caña', 'tiempo_reparacion': 6, 'costo': 12000, 'fecha': '2024-12-05', 'estado': 'Reparado'},
    {'id': 8, 'equipo': 'MOLINO 03', 'falla': 'Aumento de vibración y calor', 'tiempo_reparacion': 86, 'costo': 540000, 'fecha': '2024-10-15', 'estado': 'Reparado'},
    {'id': 9, 'equipo': 'Caldera', 'falla': 'Pérdida de presurización / baja eficiencia', 'tiempo_reparacion': 120, 'costo': 750000, 'fecha': '2024-09-22', 'estado': 'Reparado'},
    {'id': 10, 'equipo': 'PICADORA DE CAÑA', 'falla': 'Cuchillas se rompen o embotan rápido', 'tiempo_reparacion': 22, 'costo': 84000, 'fecha': '2024-11-08', 'estado': 'Reparado'},
    {'id': 11, 'equipo': 'MOLINO 02', 'falla': 'Ruidos y pérdida de presión en rollos', 'tiempo_reparacion': 86, 'costo': 540000, 'fecha': '2024-12-12', 'estado': 'Reparado'},
    {'id': 12, 'equipo': 'DESFIBRADORA DE CAÑA', 'falla': 'Rendimiento bajo en desfibrado', 'tiempo_reparacion': 22, 'costo': 84000, 'fecha': '2025-01-05', 'estado': 'Reparado'},
]

def calcular_metricas():
    """
    CÁLCULO DE MÉTRICAS PRINCIPALES
    Calcula los KPIs del dashboard:
    - Disponibilidad: % de equipos operativos
    - Confiabilidad: Basada en frecuencia de fallas
    - MTBF: Tiempo promedio entre fallas (Mean Time Between Failures)
    - MTTA: Tiempo promedio de reconocimiento (Mean Time To Acknowledge)
    - MTTR: Tiempo promedio de reparación (Mean Time To Repair)
    """
    fallas = FALLAS_DATA
    equipos = EQUIPOS_DATA
    
    # Conteo de equipos por estado
    total_equipos = len(equipos)
    equipos_operativos = len([e for e in equipos if e['estado'] == 'Operativo'])
    equipos_mantenimiento = len([e for e in equipos if e['estado'] == 'Mantenimiento'])
    
    # Disponibilidad: porcentaje de equipos funcionando
    disponibilidad = (equipos_operativos / total_equipos) * 100
    
    # Confiabilidad: basada en el promedio de fallas por equipo
    total_fallas_año = sum(e['fallas_año'] for e in equipos)
    confiabilidad = max(0, 100 - (total_fallas_año / total_equipos))
    
    # MTBF: horas promedio entre fallas
    horas_año = 8760  # 365 días * 24 horas
    mtbf_horas = horas_año / (total_fallas_año / total_equipos) if total_fallas_año > 0 else horas_año
    
    # MTTA: tiempo promedio de reconocimiento (simulado)
    mtta_horas = 2.5
    
    # MTTR: tiempo promedio de reparación (basado en datos reales)
    tiempo_total = sum(f['tiempo_reparacion'] for f in fallas)
    mttr_horas = tiempo_total / len(fallas) if fallas else 0
    
    # Costo total de reparaciones
    costo_total = sum(f['costo'] for f in fallas)
    
    # Conteo de fallas por año
    fallas_2024 = len([f for f in fallas if f['fecha'].startswith('2024')])
    fallas_2025 = len([f for f in fallas if f['fecha'].startswith('2025')])
    
    return {
        'disponibilidad': round(disponibilidad, 2),
        'confiabilidad': round(confiabilidad, 2),
        'mtbf': round(mtbf_horas, 1),
        'mtta': round(mtta_horas, 1),
        'mttr': round(mttr_horas, 1),
        'costo_total': costo_total,
        'fallas_2024': fallas_2024,
        'fallas_2025': fallas_2025,
        'total_equipos': total_equipos,
        'equipos_operativos': equipos_operativos,
        'equipos_mantenimiento': equipos_mantenimiento
    }

def generar_datos_graficos():
    """
    GENERACIÓN DE DATOS PARA GRÁFICOS
    Crea datos mensuales para los 5 gráficos del dashboard:
    - Disponibilidad, Confiabilidad, MTBF, MTTR, MTTA
    Datos basados en tendencias reales del ingenio
    """
    meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
    
    # Datos mensuales de disponibilidad (%)
    disponibilidad_mensual = [95.2, 96.8, 94.5, 97.1, 95.8, 96.3, 97.5, 95.9, 96.7, 94.8, 97.2, 96.5]
    
    # Datos mensuales de confiabilidad (%)
    confiabilidad_mensual = [88.5, 89.2, 87.8, 90.1, 88.9, 89.5, 91.2, 88.7, 89.8, 87.5, 90.5, 89.3]
    
    # MTBF mensual (horas entre fallas)
    mtbf_mensual = [145, 156, 138, 165, 152, 158, 172, 149, 161, 142, 168, 155]
    
    # MTTR mensual (horas de reparación)
    mttr_mensual = [48.5, 42.2, 51.8, 38.5, 45.8, 47.2, 39.9, 49.7, 43.1, 52.5, 40.8, 44.5]
    
    # MTTA mensual (horas de reconocimiento)
    mtta_mensual = [2.8, 2.3, 3.1, 1.9, 2.5, 2.4, 2.0, 2.7, 2.2, 3.0, 2.1, 2.4]
    
    return {
        'meses': meses,
        'disponibilidad': disponibilidad_mensual,
        'confiabilidad': confiabilidad_mensual,
        'mtbf': mtbf_mensual,
        'mttr': mttr_mensual,
        'mtta': mtta_mensual
    }

# RUTAS PRINCIPALES

@app.route('/')
def index():
    """Ruta raíz - redirige al dashboard si hay sesión activa"""
    if 'user' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    PÁGINA DE LOGIN
    Maneja autenticación de usuarios
    Credenciales por defecto: admin/admin
    """
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        username = data.get('username')
        password = data.get('password')
        
        # Autenticación simple (en producción usar base de datos y hash)
        if username == 'admin' and password == 'admin':
            session['user'] = username
            if request.is_json:
                return jsonify({'success': True})
            return redirect(url_for('dashboard'))
        else:
            if request.is_json:
                return jsonify({'success': False, 'error': 'Usuario o contraseña incorrectos'}), 401
            return render_template('login.html', error='Usuario o contraseña incorrectos')
    
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    """Endpoint para registro de nuevos usuarios"""
    data = request.get_json() if request.is_json else request.form
    # Aquí iría la lógica de registro real con base de datos
    return jsonify({'success': True, 'message': 'Registro exitoso'})

@app.route('/logout')
def logout():
    """Cierra la sesión del usuario"""
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    """
    DASHBOARD PRINCIPAL
    Muestra métricas, gráficos y resumen del sistema
    """
    if 'user' not in session:
        return redirect(url_for('login'))
    
    metricas = calcular_metricas()
    datos_graficos = generar_datos_graficos()
    
    return render_template('dashboard.html', 
                         metricas=metricas, 
                         datos_graficos=datos_graficos,
                         equipos=EQUIPOS_DATA,
                         fallas=FALLAS_DATA)

@app.route('/equipos')
def equipos():
    """PÁGINA DE EQUIPOS - Lista y gestión de maquinaria"""
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('equipos.html', equipos=EQUIPOS_DATA)

@app.route('/mantenimiento')
def mantenimiento():
    """PÁGINA DE MANTENIMIENTO - Registro y seguimiento de fallas"""
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('mantenimiento.html', fallas=FALLAS_DATA)

@app.route('/monitoreo')
def monitoreo():
    """PÁGINA DE MONITOREO IOT - Sensores y datos en tiempo real"""
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('monitoreo.html')

@app.route('/reportes')
def reportes():
    """PÁGINA DE REPORTES - Generación de informes"""
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('reportes.html')

@app.route('/alertas')
def alertas():
    """PÁGINA DE ALERTAS - Notificaciones del sistema"""
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('alertas.html')

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    """
    PÁGINA DE AJUSTES
    Configuración de tema, colores y preferencias
    """
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        # Guardar configuración de tema y color
        theme = request.form.get('theme', 'dark')
        primary_color = request.form.get('primary_color', '#3b82f6')
        
        session['theme'] = theme
        session['primary_color'] = primary_color
        
        return redirect(url_for('settings'))
    
    return render_template('settings.html')

@app.route('/perfil')
def perfil():
    """PÁGINA DE PERFIL - Información personal y foto de perfil"""
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('perfil.html')

# API ENDPOINTS

@app.route('/api/equipos')
def api_equipos():
    """API: Obtener lista completa de equipos"""
    return jsonify(EQUIPOS_DATA)

@app.route('/api/fallas')
def api_fallas():
    """API: Obtener lista completa de fallas"""
    return jsonify(FALLAS_DATA)

@app.route('/api/metricas')
def api_metricas():
    """API: Obtener métricas calculadas del sistema"""
    return jsonify(calcular_metricas())

@app.route('/api/equipos/agregar', methods=['POST'])
def agregar_equipo():
    """
    API: AGREGAR NUEVO EQUIPO
    Recibe datos del formulario y agrega un equipo a la lista
    """
    if 'user' not in session:
        return jsonify({'success': False, 'error': 'No autorizado'}), 401
    
    data = request.get_json()
    nuevo_equipo = {
        'id': len(EQUIPOS_DATA) + 1,
        'nombre': data.get('nombre'),
        'tipo': data.get('tipo'),
        'estado': data.get('estado', 'Operativo'),
        'fallas_año': int(data.get('fallas_año', 0))
    }
    EQUIPOS_DATA.append(nuevo_equipo)
    return jsonify({'success': True, 'equipo': nuevo_equipo})

@app.route('/api/fallas/agregar', methods=['POST'])
def agregar_falla():
    """
    API: AGREGAR NUEVA FALLA
    Recibe datos del formulario y registra una nueva falla
    """
    if 'user' not in session:
        return jsonify({'success': False, 'error': 'No autorizado'}), 401
    
    data = request.get_json()
    nueva_falla = {
        'id': len(FALLAS_DATA) + 1,
        'equipo': data.get('equipo'),
        'falla': data.get('falla'),
        'tiempo_reparacion': int(data.get('tiempo_reparacion', 0)),
        'costo': float(data.get('costo', 0)),
        'fecha': data.get('fecha'),
        'estado': data.get('estado', 'Pendiente')
    }
    FALLAS_DATA.append(nueva_falla)
    return jsonify({'success': True, 'falla': nueva_falla})

@app.route('/api/fallas/<int:falla_id>/estado', methods=['PUT'])
def actualizar_estado_falla(falla_id):
    """
    API: ACTUALIZAR ESTADO DE FALLA
    Permite cambiar el estado de una falla (Pendiente/En reparación/Reparado)
    """
    if 'user' not in session:
        return jsonify({'success': False, 'error': 'No autorizado'}), 401
    
    data = request.get_json()
    nuevo_estado = data.get('estado')
    
    # Buscar y actualizar la falla
    for falla in FALLAS_DATA:
        if falla['id'] == falla_id:
            falla['estado'] = nuevo_estado
            return jsonify({'success': True, 'falla': falla})
    
    return jsonify({'success': False, 'error': 'Falla no encontrada'}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
