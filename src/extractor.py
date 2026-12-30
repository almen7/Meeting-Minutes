import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.schema import MinutaReunion

# 1. Carga tu GEMINI_API_KEY desde el archivo .env
load_dotenv()

# 2. Crea el cliente oficial de Gemini (toma la clave automáticamente)
client = genai.Client()


def generar_minuta(transcripcion: str, fecha_reunion: str) -> MinutaReunion:
    prompt = f"""
    Eres un asistente experto en gestión de proyectos y producto.
    Analiza la siguiente transcripción de una reunión realizada el {fecha_reunion}.

    Reglas estrictas:
    1. Convierte todas las fechas relativas (ej. "el próximo martes") a formato YYYY-MM-DD usando {fecha_reunion} como referencia.
    2. Si una tarea no tiene responsable o fecha clara, escribe exactamente "Por definir" (o "TBD" si está en inglés). Nunca inventes datos.
    3. Responde en el mismo idioma en que está escrita la transcripción.

    Transcripción:
    {transcripcion}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=MinutaReunion,
            temperature=0.1,
        ),
    )

    # Valida y convierte la respuesta JSON en nuestro molde MinutaReunion
    return MinutaReunion.model_validate_json(response.text)


# Bloque de prueba rápida en consola
if __name__ == "__main__":
    with open("sample_data/reunion_ejemplo.txt", "r", encoding="utf-8") as f:
        texto_prueba = f.read()

    print("Procesando reunión con Gemini...")
    minuta = generar_minuta(texto_prueba, fecha_reunion="2027-01-11")
    print(json.dumps(minuta.model_dump(), indent=2, ensure_ascii=False))