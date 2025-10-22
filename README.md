<<<<<<< HEAD
# Sistema de Mantenimiento - Ingenio Cristóbal Colón

Sistema web de gestión de mantenimiento de maquinarias para el Ingenio Cristóbal Colón, desarrollado con Flask, HTML, CSS y Python.

## Características

- 📊 Dashboard interactivo con métricas clave (Disponibilidad, Confiabilidad, MTBF, MTTA, MTTR)
- 📈 Gráficos visuales con Chart.js
- 🎨 Temas personalizables (oscuro/claro)
- 🎨 Colores personalizables
- 📱 Diseño responsive
- 🔐 Sistema de autenticación
- 💰 Seguimiento de costos en DOP (Pesos Dominicanos)
- ⚙️ Gestión de equipos y fallas

## Instalación

1. Instalar dependencias:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

2. Ejecutar la aplicación:
\`\`\`bash
python app.py
\`\`\`

3. Abrir en el navegador:
\`\`\`
http://localhost:5000
\`\`\`

## Credenciales de Prueba

- Usuario: `admin`
- Contraseña: `admin`

## Estructura del Proyecto

\`\`\`
├── app.py                 # Aplicación Flask principal
├── templates/
│   ├── base.html         # Template base
│   ├── login.html        # Página de login
│   ├── dashboard.html    # Dashboard principal
│   └── settings.html     # Configuración
├── static/
│   └── css/
│       └── style.css     # Estilos CSS
└── requirements.txt      # Dependencias Python
\`\`\`

## Métricas del Dashboard

- **Disponibilidad**: Porcentaje de tiempo que los equipos están operativos
- **Confiabilidad**: Porcentaje de operación sin fallas
- **MTBF**: Mean Time Between Failures (Tiempo medio entre fallas)
- **MTTA**: Mean Time To Acknowledge (Tiempo medio de reconocimiento)
- **MTTR**: Mean Time To Repair (Tiempo medio de reparación)

## Integración con Sensores

Flask facilita la integración con sensores IoT. Para agregar sensores:

1. Crear endpoints API en `app.py`:
\`\`\`python
@app.route('/api/sensor/data', methods=['POST'])
def recibir_datos_sensor():
    datos = request.json
    # Procesar datos del sensor
    return jsonify({'status': 'ok'})
\`\`\`

2. Los sensores pueden enviar datos vía HTTP POST a estos endpoints

## Personalización

- **Temas**: Cambiar entre tema oscuro y claro en Configuración
- **Colores**: Seleccionar color principal personalizado
- **Datos**: Modificar `SAMPLE_DATA` en `app.py` para usar datos reales

## Próximos Pasos

- Integrar base de datos (PostgreSQL/MySQL)
- Conectar sensores IoT reales
- Agregar reportes PDF
- Implementar notificaciones por email
- Sistema de roles y permisos
=======
# Ingenio-Cristobal-Colon-CAEI
>>>>>>> origin/main
