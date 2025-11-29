import openai
import instructor
from pydantic import BaseModel

# 1. Configurar el cliente con Instructor para asegurar JSON
client = instructor.patch(openai.OpenAI(api_key="TU_API_KEY"))

# 2. Definir el texto de una anotación problemática (Ejemplo del PDF)
texto_anotacion = """
ESPECIFICACION: VENTA DE DERECHOS DE CUOTA PARTE. 
El señor Juan vende el 50% de sus derechos a Sergio R.
""" 
# [cite: 59, 60]

# 3. Llamar al LLM
resultado = client.chat.completions.create(
    model="gpt-4-turbo",
    response_model=DetalleTransaccion, # Aquí usas tu esquema Pydantic
    messages=[
        {"role": "system", "content": "Eres un experto jurídico inmobiliario..."}, # Aquí irá el Prompt Maestro
        {"role": "user", "content": f"Analiza esta anotación: {texto_anotacion}"}
    ]
)

# 4. Usar el resultado estructurado
if resultado.tipo_acto == "CUOTA_PARTE":
    print(f"Calculando nuevos porcentajes. Se transfiere {resultado.porcentaje_transferido}%")
    # Lógica matemática aquí
elif resultado.tipo_acto == "VENTA_PARCIAL":
    print("ALERTA: Segregación física detectada. No agregar comprador al folio actual.")