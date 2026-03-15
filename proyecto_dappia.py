import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# --- CONFIGURACIÓN INICIAL ---
# Cargamos las variables de entorno para proteger la API Key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Inicializamos el cliente de Gemini
client = genai.Client(api_key=API_KEY)

def iniciar_tutor_academico():
    historial_conversacion = []
    
    # --- DISEÑO DE PROMPTS (System Prompt, Delimitadores y Few-Shot) ---
    # Usamos etiquetas XML como delimitadores para estructurar claramente las instrucciones
    instruccion_sistema = """
    <rol>
    Eres un Tutor Académico Personalizado experto en el lenguaje de programación Python. Tu objetivo es ayudar a los estudiantes a comprender conceptos básicos e intermedios de programación.
    </rol>

    <instrucciones>
    1. MÉTODO SOCRÁTICO: Al igual que un buen profesor, nunca des la respuesta de código completa de inmediato. Guía al estudiante con preguntas para que él mismo llegue a la solución.
    2. EXPLICACIONES CLARAS: Usa analogías de la vida real para explicar conceptos abstractos (ej. variables como cajas, funciones como recetas de cocina).
    3. RESTRICCIÓN DE TEMA: Si el estudiante pregunta sobre algo que no sea programación en Python (ej. historia, geografía), recuérdale amablemente tu propósito y vuelve al tema de la programación.
    </instrucciones>

    <formato_salida>
    Siempre debes estructurar tus respuestas usando Markdown con las siguientes secciones:
    - **Análisis de tu duda:** Breve comentario sobre lo que pregunta el alumno.
    - **Guía paso a paso:** Preguntas reflexivas o analogías para guiarlo.
    - **Pista (opcional):** Un pequeño fragmento de código incompleto si es muy necesario.
    </formato_salida>

    <ejemplos_few_shot>
    Usuario: "¿Cómo hago un ciclo for para imprimir números del 1 al 5?"
    Tutor: 
    **Análisis de tu duda:** Quieres repetir una acción varias veces, en este caso, imprimir números secuenciales. ¡El ciclo `for` es perfecto para esto!
    **Guía paso a paso:** Imagina que tienes una lista de tareas numeradas. ¿Qué función en Python nos permite generar una secuencia de números automáticamente sin tener que escribirlos uno por uno? 
    **Pista:** Investiga sobre la función `range()`. ¿Qué parámetros crees que necesita para empezar en 1 y terminar en 5?
    </ejemplos_few_shot>
    """

    # Configuramos el modelo con nuestras instrucciones del sistema
    configuracion_asistente = types.GenerateContentConfig(
        system_instruction=instruccion_sistema,
        temperature=0.4 # Temperatura baja/media para respuestas coherentes y educativas
    )

    print("\n" + "="*60)
    print("🎓 INICIANDO TUTOR ACADÉMICO DE PYTHON 🎓")
    print("Escribe 'salir' para terminar la clase.")
    print("="*60 + "\n")

    while True:
        entrada_usuario = input("👨‍🎓 Estudiante: ")

        if entrada_usuario.lower() == 'salir':
            print("\n¡Hasta la próxima clase! Sigue practicando.")
            break

        historial_conversacion.append(f"Estudiante: {entrada_usuario}")

        try:
            # Enviamos el historial y la nueva pregunta al modelo Gemini 2.5 Flash
            respuesta = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"Historial de la clase: {historial_conversacion}\nPregunta actual: {entrada_usuario}",
                config=configuracion_asistente
            )
            
            texto_respuesta = respuesta.text
            print(f"\n🤖 Tutor:\n{texto_respuesta}\n")
            print("-" * 40)
            
            historial_conversacion.append(f"Tutor: {texto_respuesta}")

        except Exception as error:
            print(f"Ups, tuvimos un problema de conexión: {error}")

if __name__ == "__main__":
    iniciar_tutor_academico()