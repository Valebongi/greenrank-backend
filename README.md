# 🤖 Backend Chatbot - WordPress + Google Gemini

Backend robusto desarrollado con **FastAPI** que sirve como puente entre un frontend WordPress (Divi) y la API de Google Gemini para procesamiento de mensajes de chatbot con IA.

---

## 📋 Características

✅ **CORS Configurado**: Maneja preflight requests y permite peticiones desde dominios específicos  
✅ **Google Gemini AI**: Integración con SDK oficial usando `gemini-1.5-flash`  
✅ **Seguridad**: API Key desde variables de entorno (.env)  
✅ **System Instructions**: Personalización del comportamiento del asistente  
✅ **Manejo de Errores**: Respuestas amigables ante fallos o límites de cuota  
✅ **Validación de Datos**: Con Pydantic para garantizar integridad  
✅ **Logging**: Sistema de logs para monitoreo y debugging  

---

## 🚀 Instalación y Configuración

### Prerrequisitos

- **Python 3.9+**
- Cuenta de Google Cloud con acceso a Gemini API
- Editor de código (VS Code, PyCharm, etc.)

### Paso 1: Clonar o descargar el proyecto

```bash
cd BackGreenRank
```

### Paso 2: Crear entorno virtual

#### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### Windows (CMD)
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

#### Linux/Mac
```bash
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 4: Configurar variables de entorno

1. Copia el archivo `.env.example` y renómbralo a `.env`:
   ```bash
   copy .env.example .env
   ```

2. Obtén tu API Key de Gemini:
   - Visita: https://makersuite.google.com/app/apikey
   - Genera una nueva API Key
   - Cópiala

3. Edita el archivo `.env` y pega tu API Key:
   ```env
   GEMINI_API_KEY=tu_api_key_real_aqui
   ```

### Paso 5: Configurar CORS

Abre `main.py` y modifica la línea con tu dominio de WordPress:

```python
ALLOWED_ORIGINS = [
    "https://tu-sitio-wordpress.com",  # ⬅️ REEMPLAZA CON TU DOMINIO
    "http://localhost:3000",
]
```

### Paso 6: Personalizar System Instruction (Opcional)

En `main.py`, busca la variable `SYSTEM_INSTRUCTION` y personalízala según tu negocio:

```python
SYSTEM_INSTRUCTION = """
Eres un asistente experto de [TU EMPRESA]...
"""
```

---

## ▶️ Ejecutar el Servidor

### Modo Desarrollo (con hot-reload)

```bash
python main.py
```

O usando uvicorn directamente:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

El servidor estará disponible en:
- **API**: http://localhost:8000
- **Documentación interactiva**: http://localhost:8000/docs
- **Documentación alternativa**: http://localhost:8000/redoc

### Modo Producción

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

---

## 📡 API Endpoints

### 1. Verificación del servidor
```http
GET /
```

**Respuesta:**
```json
{
  "status": "online",
  "servicio": "Backend Chatbot Gemini",
  "version": "1.0.0",
  "endpoints": {
    "chat": "/api/chat [POST]",
    "health": "/health [GET]"
  }
}
```

### 2. Health Check
```http
GET /health
```

**Respuesta:**
```json
{
  "status": "healthy",
  "gemini_api_configured": true
}
```

### 3. Chat con IA (Endpoint Principal)
```http
POST /api/chat
Content-Type: application/json
```

**Request Body:**
```json
{
  "pregunta": "¿Qué servicios ambientales ofrecen?"
}
```

**Respuesta Exitosa (200):**
```json
{
  "respuesta": "En GreenRank ofrecemos los siguientes servicios ambientales..."
}
```

**Respuesta de Error (500):**
```json
{
  "error": "Límite de uso alcanzado",
  "detalles": "Hemos alcanzado el límite de uso de la API. Por favor, intenta más tarde."
}
```

---

## 🌐 Integración con WordPress (Divi)

### Código JavaScript para Divi

Agrega este código en tu tema Divi (en el código personalizado del chatbot):

```javascript
async function enviarMensaje(pregunta) {
    const BACKEND_URL = 'https://tu-backend.com/api/chat'; // Reemplaza con tu URL
    
    try {
        const response = await fetch(BACKEND_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ pregunta: pregunta })
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            console.error('Error del servidor:', errorData);
            return `Error: ${errorData.error}`;
        }
        
        const data = await response.json();
        return data.respuesta;
        
    } catch (error) {
        console.error('Error de conexión:', error);
        return 'Lo sentimos, no pudimos conectar con el servidor. Por favor, intenta más tarde.';
    }
}

// Uso
const respuesta = await enviarMensaje('Hola, ¿cómo están?');
console.log(respuesta);
```

---

## 🚀 Deployment (Producción)

### Opciones Recomendadas con HTTPS Automático:

#### 1. **Render** (Gratis para empezar)
- Crea cuenta en https://render.com
- Conecta tu repositorio Git
- Configura variables de entorno
- Deploy automático

#### 2. **Railway** (Gratis para empezar)
- https://railway.app
- Deploy con un click
- SSL automático

#### 3. **Vercel** (Con configuración adicional para FastAPI)
- https://vercel.com
- Requiere archivo `vercel.json`

#### 4. **Google Cloud Run**
- Alta escalabilidad
- Pago por uso

### Configuración para Deploy

Crea un archivo `Procfile` (para Render/Heroku):
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

Crea `runtime.txt`:
```
python-3.11.0
```

---

## 🔒 Seguridad Adicional (Recomendado)

### Implementar Token de Autorización

En `main.py`, añade:

```python
from fastapi import Header

AUTH_TOKEN = os.getenv("AUTH_TOKEN")  # Añade esto a .env

@app.post("/api/chat")
async def chat_endpoint(
    request: ChatRequest,
    authorization: str = Header(None)
):
    # Verificar token
    if authorization != f"Bearer {AUTH_TOKEN}":
        raise HTTPException(status_code=401, detail="No autorizado")
    
    # ... resto del código
```

En tu frontend WordPress:
```javascript
headers: {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer tu_token_secreto'
}
```

---

## 🧪 Testing

Puedes probar el endpoint con:

### cURL
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d "{\"pregunta\": \"Hola, ¿cómo estás?\"}"
```

### Python
```python
import requests

response = requests.post(
    "http://localhost:8000/api/chat",
    json={"pregunta": "¿Qué es la sostenibilidad?"}
)
print(response.json())
```

### Postman / Thunder Client
Importa la colección desde `/docs` (Swagger UI)

---

## 📊 Monitoreo y Logs

Los logs se muestran en la consola. Para producción, considera:

- **Sentry**: Monitoreo de errores
- **Loguru**: Logging avanzado
- **Grafana + Prometheus**: Métricas

---

## 🔧 Troubleshooting

### Error: "GEMINI_API_KEY no está configurada"
- Verifica que el archivo `.env` existe
- Confirma que la variable está definida correctamente
- Reinicia el servidor

### Error CORS: "Access-Control-Allow-Origin"
- Verifica que el dominio de WordPress está en `ALLOWED_ORIGINS`
- Asegúrate de usar HTTPS en producción
- Revisa que no hay typos en la URL

### Error: "Límite de cuota alcanzado"
- Verifica tu cuota en Google Cloud Console
- Considera upgrade de plan
- Implementa rate limiting

### El frontend no conecta
- Verifica que el backend usa HTTPS
- Confirma que el dominio está correcto
- Revisa la consola del navegador para errores

---

## 📚 Recursos Adicionales

- [Documentación FastAPI](https://fastapi.tiangolo.com/)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [CORS Explained](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)

---

## 📝 Licencia

Este proyecto es de código abierto y está disponible para uso personal y comercial.

---

## 👨‍💻 Soporte

Para dudas o problemas:
1. Revisa la sección de Troubleshooting
2. Consulta los logs del servidor
3. Verifica la documentación de Gemini API

---

**¡Tu backend está listo para conectar WordPress con Gemini AI! 🎉**
