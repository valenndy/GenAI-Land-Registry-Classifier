# CUOTAS_PARTES

## Resumen del Proyecto
- **Objetivo:** Automatizar el análisis de anotaciones registrales del Certificado de Tradición y Libertad (CTL) para distinguir entre actos de **CUOTA_PARTE** (transferencia de derechos) y **VENTA_PARCIAL** (segregación física), extraer datos numéricos (porcentaje o área) y devolver un JSON estructurado listo para uso jurídico y de sistemas.
- **Enfoque:** Uso de un LLM con un **Prompt Maestro** especializado en legislación colombiana y un esquema **Pydantic** para garantizar respuestas en formato JSON confiable mediante la librería `instructor`.
- **Estado actual:** Prototipo funcional (`01_Prototipo/main.py`) que demuestra la llamada al modelo y el flujo esperado con mensajes `system` y `user`. La validación incluye documentos de evaluación (`02_Validacion/`) y resultados preliminares.

## Estructura del Repositorio
- `01_Prototipo/`
	- `main.py`: Ejemplo de integración con OpenAI + Instructor para devolver un objeto Pydantic `DetalleTransaccion` (referenciado en el código) a partir de una anotación de prueba.
	- `flujo_datos.png`: Ilustración del flujo de datos del prototipo.
	- `prompts/Prompt Maestro Agente de Análisi.txt`: Prompt Maestro detallado con reglas de clasificación, procedimiento de análisis y formato de salida obligatorio.
- `02_Validacion/`
	- `evaluacion.pdf`, `resultados.xlsx`: Insumos y resultados de evaluación/validación del enfoque.
- `03_Entrega_Final/`: Carpeta destinada para la versión final del entregable.
- `Cuotas parte.pdf`, `Ficha_Reto.docx`: Documentos de contexto del reto y dominio.

## Flujo Funcional (Prototipo)
- **Entrada:** Texto de la sección "Especificación" de una anotación registral.
- **Proceso:**
	- El LLM clasifica el acto como `CUOTA_PARTE` o `VENTA_PARCIAL` siguiendo reglas estrictas del Prompt Maestro.
	- Extrae el número relevante: porcentaje transferido (cuota parte) o área segregada + unidad.
	- Identifica actores y genera breve `razonamiento` justificando la clasificación.
- **Salida:** JSON conforme al esquema esperado (tipo de acto, porcentaje/área, unidad, nuevos propietarios y razonamiento).

## Requisitos Técnicos
- Python 3.10+
- Paquetes: `openai`, `instructor`, `pydantic`

### Instalación (PowerShell)
```
pip install openai instructor pydantic
```

## Uso Rápido
1. Coloca tu API Key de OpenAI en `01_Prototipo/main.py` donde dice `TU_API_KEY`.
2. Ejecuta el prototipo:
```
python .\01_Prototipo\main.py
```
3. Observa en consola la clasificación y los datos extraídos según el texto de ejemplo.

## Próximos Pasos
- Definir y materializar el modelo `DetalleTransaccion` en código (Pydantic) según el JSON del Prompt Maestro.
- Manejo de errores y validación de campos obligatorios.
- Integración con fuentes reales de CTL y persistencia.

