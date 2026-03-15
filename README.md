# 🎓 Proyecto: Desarrollo de un Asistente Experto (RAG y Agentes)

**Autor:** Salim Ferez Mendez  
**Curso:** Desarrollo de Aplicaciones con IA  
**Fase:** Avance 1 - Diseño de Prompts y Configuración Base

---

## 📖 Descripción del Proyecto

Este proyecto consiste en el desarrollo de un **Tutor Académico Personalizado** enfocado en la enseñanza del lenguaje de programación Python. El asistente no solo responde preguntas, sino que actúa como un **tutor socrático**, guiando al estudiante a través de analogías y razonamiento lógico para asegurar un aprendizaje profundo.

Para este primer avance, el sistema se ha construido utilizando la **API de Google Gemini**. Se han implementado técnicas avanzadas de *Prompt Engineering*, incluyendo:

* **System Prompts:** Definición estricta del rol (Tutor Socrático).
* **Estrategia de Delimitadores:** Uso de etiquetas XML (`<rol>`, `<instrucciones>`, `<ejemplos>`) para separar claramente el contexto de las instrucciones.
* **Few-Shot Prompting:** Inclusión de ejemplos de interacción para forzar al modelo a responder siempre con una estructura Markdown específica (Análisis, Guía, Pista).

---

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.8+
* **Modelo de IA:** Google Gemini (vía `google-genai`)
* **Gestión de Entorno:** `python-dotenv` para la lectura segura de variables de entorno.

---

## 📸 Demostración de Funcionamiento

A continuación, se observa el flujo de trabajo del asistente desde la terminal:

### 1. Inicialización y Selección de Temas
El tutor inicia la sesión identificando al estudiante y ofreciendo una hoja de ruta clara sobre los temas a tratar.
![Inicio del Tutor](./1.png)

### 2. Metodología de Enseñanza (Analogías)
En lugar de dar la solución o el código directamente, el tutor utiliza analogías del mundo real (como un chef y su receta) para explicar conceptos abstractos como las funciones.
![Explicación de Conceptos](./2.png)

### 3. Corrección y Pistas
Cuando el usuario se confunde (por ejemplo, sugiriendo un bucle `for` en lugar de una función), el asistente proporciona pistas clave para que el alumno descubra el error y llegue a la respuesta correcta por sí mismo.
![Manejo de Errores](./3.png)

---

## 🚀 Instalación y Configuración

1. Clonar o descargar el proyecto:
   Abre tu terminal y ubícate en la carpeta donde deseas guardar el proyecto.

2. Crear y activar un entorno virtual:
   En Windows:
      python -m venv env
      .\env\Scripts\activate
   
   En Linux/Mac:
      python3 -m venv env
      source env/bin/activate

3. Instalar dependencias:
   Asegúrate de tener el entorno activado e instala las librerías necesarias:
      pip install google-genai python-dotenv
      pip freeze > requirements.txt

4. Configurar API Key:
   Crea un archivo llamado `.env` en la raíz del proyecto y añade tu clave de Gemini:
      GEMINI_API_KEY=Tu_Clave_API_Aqui
   
   *⚠️ Nota de Seguridad: Nunca compartas tu clave API públicamente ni subas el archivo `.env` a GitHub.*

---

## 💻 Uso del Asistente

Para iniciar el tutor académico, ejecuta el siguiente comando en tu terminal asegurándote de tener el entorno virtual activado:

   python .\proyecto_dappia.py

*Tip: Escribe 'salir' durante la conversación en cualquier momento para terminar la clase.*

---

## 📈 Próximos Avances (Roadmap)
- [ ] Implementación de **RAG (Retrieval-Augmented Generation)** para permitir consultas directas sobre la documentación oficial de Python.
- [ ] Persistencia de memoria para mantener el historial de la conversación entre sesiones.
- [ ] Desarrollo de una interfaz gráfica (GUI).