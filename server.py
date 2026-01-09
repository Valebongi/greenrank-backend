"""
Servidor simple con Flask para chatbot
"""
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Configurar CORS para permitir peticiones desde cualquier origen (para desarrollo)
CORS(app)

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "servicio": "Backend Chatbot - Modo Prueba",
        "version": "1.0.0"
    })

@app.route('/api/chat', methods=['POST', 'OPTIONS'])
def chat():
    # Manejar preflight CORS
    if request.method == 'OPTIONS':
        return '', 200
    
    # Obtener datos del request
    data = request.get_json()
    
    if not data or 'pregunta' not in data:
        return jsonify({
            "error": "Pregunta requerida",
            "detalles": "Debes enviar un JSON con el campo 'pregunta'"
        }), 400
    
    pregunta = data['pregunta']
    
    if not pregunta or pregunta.strip() == '':
        return jsonify({
            "error": "Pregunta vacía",
            "detalles": "La pregunta no puede estar vacía"
        }), 400
    
    # Normalizar pregunta para búsqueda
    pregunta_lower = pregunta.lower()
    
    # Sistema de respuestas automáticas inteligente
    respuesta = obtener_respuesta(pregunta_lower)
    
    print(f"✅ Pregunta recibida: {pregunta[:50]}...")
    
    return jsonify({
        "respuesta": respuesta
    })

def obtener_respuesta(pregunta):
    """
    Sistema de respuestas automáticas basado en palabras clave
    """
    
    # Respuestas para servicios
    if any(palabra in pregunta for palabra in ['servicio', 'servicios', 'ofrecen', 'hacen']):
        return """🌿 **Nuestros Servicios Ambientales**

En GreenRank ofrecemos soluciones integrales de sostenibilidad:

✅ **Consultoría Ambiental**
- Evaluación de impacto ambiental
- Planes de gestión sostenible
- Certificaciones ISO 14001

🌱 **Gestión de Residuos**
- Reciclaje corporativo
- Compostaje industrial
- Economía circular

⚡ **Energías Renovables**
- Instalación de paneles solares
- Auditorías energéticas
- Eficiencia energética

📊 **Medición de Huella de Carbono**
- Cálculo y compensación
- Estrategias de reducción
- Reportes de sostenibilidad

¿Te interesa algún servicio en particular?"""
    
    # Respuestas para productos
    elif any(palabra in pregunta for palabra in ['producto', 'productos', 'venden', 'comprar', 'ecológico']):
        return """🛍️ **Productos Ecológicos GreenRank**

Ofrecemos una línea completa de productos sustentables:

🌾 **Productos Biodegradables**
- Bolsas compostables
- Empaques eco-friendly
- Vajilla biodegradable

♻️ **Productos Reciclados**
- Papel reciclado certificado
- Plástico reciclado post-consumo
- Textiles reciclados

🌿 **Productos de Limpieza Verde**
- Detergentes biodegradables
- Desinfectantes ecológicos
- Libre de químicos tóxicos

🏢 **Soluciones Corporativas**
- Kits de oficina sustentable
- Programas de reciclaje
- Merchandising ecológico

💰 Precios competitivos y descuentos por volumen.

¿Qué producto te interesa?"""
    
    # Respuestas para consultoría
    elif any(palabra in pregunta for palabra in ['consultoría', 'consultoria', 'asesoría', 'asesoria', 'ayuda empresa']):
        return """💼 **Consultoría en Sostenibilidad**

Te ayudamos a transformar tu empresa hacia la sostenibilidad:

📋 **Diagnóstico Ambiental**
- Evaluación completa de operaciones
- Identificación de oportunidades
- Plan de acción personalizado

🎯 **Implementación de Estrategias**
- Reducción de residuos
- Optimización energética
- Cadena de suministro sustentable

📊 **Certificaciones y Reportes**
- ISO 14001 y otras certificaciones
- Reportes de sostenibilidad GRI
- Comunicación de impacto

🏆 **Casos de Éxito**
- +150 empresas asesoradas
- Reducción promedio del 40% en costos
- Mejora de imagen corporativa

¿Quieres agendar una consulta gratuita?"""
    
    # Respuestas para residuos
    elif any(palabra in pregunta for palabra in ['residuo', 'residuos', 'basura', 'reciclaje', 'reciclar']):
        return """♻️ **Gestión Integral de Residuos**

Soluciones completas para manejo de residuos:

🗑️ **Clasificación y Separación**
- Contenedores especializados
- Señalética y capacitación
- Estaciones de reciclaje

🚛 **Recolección y Transporte**
- Servicio programado
- Logística eficiente
- Certificados de disposición

🏭 **Tratamiento y Valorización**
- Reciclaje de materiales
- Compostaje de orgánicos
- Valorización energética

📈 **Reportes y Trazabilidad**
- Medición de residuos
- Metas de reducción
- Cumplimiento normativo

🌍 **Impacto:** Ayudamos a desviar +80% de residuos del relleno sanitario

¿Qué tipo de residuos necesitas gestionar?"""
    
    # Respuestas para energía renovable
    elif any(palabra in pregunta for palabra in ['energía', 'energia', 'solar', 'renovable', 'panel']):
        return """⚡ **Energías Renovables**

Transforma tu consumo energético hacia fuentes limpias:

☀️ **Energía Solar**
- Paneles fotovoltaicos de última generación
- Instalación llave en mano
- Retorno de inversión: 3-5 años
- Ahorro hasta 80% en factura eléctrica

💨 **Eficiencia Energética**
- Auditorías energéticas gratuitas
- Iluminación LED
- Sistemas de gestión inteligente

🔋 **Almacenamiento**
- Baterías de respaldo
- Sistemas híbridos
- Autonomía energética

💰 **Financiamiento**
- Opciones de leasing
- Subsidios disponibles
- Planes de pago flexibles

📊 **Monitoreo en tiempo real** de tu producción y ahorro

¿Quieres una cotización personalizada?"""
    
    # Respuestas para contacto
    elif any(palabra in pregunta for palabra in ['contacto', 'contactar', 'hablar', 'agendar', 'cita', 'teléfono', 'email']):
        return """📞 **Contáctanos**

¡Estamos aquí para ayudarte!

📧 **Email:** contacto@greenrank.com
📱 **WhatsApp:** +52 55 1234 5678
☎️ **Teléfono:** (55) 1234 5678
🌐 **Sitio Web:** www.greenrank.com

🏢 **Oficinas:**
Av. Insurgentes Sur 1234
Col. Del Valle, CDMX, México

⏰ **Horario:**
Lunes a Viernes: 9:00 - 18:00
Sábados: 9:00 - 14:00

📅 **Agenda una consulta gratuita**
Te contactaremos en menos de 24 horas

¿Prefieres que te llamemos o te enviemos información por email?"""
    
    # Respuestas para precios/cotización
    elif any(palabra in pregunta for palabra in ['precio', 'precios', 'costo', 'costos', 'cotización', 'cotizacion', 'cuánto', 'cuanto']):
        return """💰 **Precios y Cotizaciones**

Ofrecemos soluciones a la medida de tu presupuesto:

📊 **Servicios de Consultoría**
- Consulta inicial: GRATIS
- Diagnóstico ambiental: desde $5,000 MXN
- Asesoría mensual: desde $15,000 MXN

🛍️ **Productos Ecológicos**
- Precios competitivos
- Descuentos por volumen (10-30%)
- Envío gratis en pedidos +$2,000

⚡ **Instalación Solar**
- Sistema residencial: desde $80,000 MXN
- Sistema comercial: cotización personalizada
- Financiamiento disponible

♻️ **Gestión de Residuos**
- Desde $3,000 MXN/mes
- Planes corporativos personalizados

✨ **Beneficios:**
- Primera consulta sin costo
- ROI garantizado
- Planes de pago flexibles

¿Quieres una cotización personalizada? Cuéntame más sobre tus necesidades."""
    
    # Respuestas para saludo/inicio
    elif any(palabra in pregunta for palabra in ['hola', 'buenos', 'buenas', 'saludos', 'hey']):
        return """¡Hola! 👋 ¡Bienvenido a GreenRank!

Soy tu asistente virtual de sostenibilidad. Estoy aquí para ayudarte con:

🌿 **Servicios Ambientales**
🛍️ **Productos Ecológicos**
💼 **Consultoría Empresarial**
♻️ **Gestión de Residuos**
⚡ **Energías Renovables**

Puedes usar los botones de abajo para navegar rápidamente o escribir tu pregunta directamente.

¿En qué puedo ayudarte hoy?"""
    
    # Respuesta por defecto
    else:
        return f"""Gracias por tu mensaje: "{pregunta}"

🤔 No tengo una respuesta específica para eso, pero puedo ayudarte con:

✅ Información sobre nuestros **servicios ambientales**
✅ Catálogo de **productos ecológicos**
✅ **Consultoría** en sostenibilidad
✅ Soluciones de **gestión de residuos**
✅ Instalación de **energías renovables**
✅ **Precios y cotizaciones**
✅ Datos de **contacto**

Usa los botones de respuesta rápida o escribe tu pregunta de otra forma. ¡Estoy aquí para ayudarte! 😊"""

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 SERVIDOR BACKEND INICIADO")
    print("="*50)
    print("📡 URL: http://localhost:5000")
    print("📍 Endpoint: POST http://localhost:5000/api/chat")
    print("\n💡 Para probar desde tu frontend Divi, usa:")
    print("   URL: http://localhost:5000/api/chat")
    print("   Método: POST")
    print("   Body: {\"pregunta\": \"tu mensaje\"}")
    print("="*50 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
