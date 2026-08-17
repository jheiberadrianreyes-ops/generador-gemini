from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
# Permitir conexiones desde tu web de Site123
CORS(app, resources={r"/*": {"origins": "*"}})

# Coloca tu API Key de Google AI Studio
client = genai.Client(api_key="TU_API_KEY_AQUI")

SYSTEM_PROMPT = """
Eres un asistente experto en Luau (Roblox), Python y HTML/JS.
Si te piden generar código, entrégalo optimizado y bien comentado.
Si te piden depurar, explica brevemente el error y entrega el código corregido.
Responde SIEMPRE dentro de bloques de código Markdown (```lua o ```python).
"""

@app.route('/api/procesar', methods=['POST', 'OPTIONS'])
def procesar():
    if request.method == 'OPTIONS':
        return jsonify({}), 200
        
    try:
        datos = request.json or {}
        peticion = datos.get("prompt", "")
        modo = datos.get("modo", "generar")
        
        prompt_final = f"{SYSTEM_PROMPT}\n\n[MODO: {modo.upper()}]\n{peticion}"
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt_final
        )
        return jsonify({"respuesta": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Usar puerto 5000 en todas las interfaces de red locales
    app.run(host='0.0.0.0', port=5000)
  
