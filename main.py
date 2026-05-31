import streamlit as st
from google import genai
from docx import Document
import io

# Configuración de la interfaz
st.set_page_config(page_title="Generador Académico APA 7", page_icon="📝")
st.title("📝 Generador de Trabajos Académicos")

# Inicializa el cliente
API_KEY = st.secrets["API_KEY"]
client = genai.Client(api_key=API_KEY)

def generar_trabajo(tema, tipo):
    if tipo == "ensayo":
        prompt = f"""
Actúa como un investigador académico experto.
Redacta un ensayo académico formal sobre el tema: "{tema}".
El documento debe cumplir estrictamente normas APA 7ma edición y tener una extensión máxima de 100000 caracteres.

Estructura obligatoria:
1. INTRODUCCIÓN: Exactamente 4 párrafos, cada uno entre 80-90 palabras, con cita APA 7 en cada uno.
2. DESARROLLO: Subtemas relacionados, cada párrafo entre 80-90 palabras, con citas APA 7, uso de conectores académicos.
3. CONCLUSIONES: En prosa, máximo 150 palabras, sintetizando hallazgos.
4. REFERENCIAS BIBLIOGRÁFICAS: Formato APA 7, orden alfabético, fuentes reales/verificables (Scielo, Redalyc, Dialnet, Scopus, Google Académico).

Reglas: Lenguaje académico formal, no inventar autores, alta coherencia.
"""
    elif tipo == "informe":
        prompt = f"""
Actúa como un investigador académico experto.
Redacta un informe académico formal sobre el tema: "{tema}".
Debe cumplir estrictamente normas APA 7ma edición.

Estructura obligatoria:
1. INTRODUCCIÓN: 6 párrafos, incluyendo importancia, problema, justificación, objetivos y aporte, con citas APA 7.
2. OBJETIVO GENERAL: Máximo 30 palabras.
3. OBJETIVOS ESPECÍFICOS: Exactamente 2, máximo 25 palabras cada uno.
4. DESARROLLO: Subtemas coherentes, 2-3 párrafos por subtema, cada párrafo 85-90 palabras con citas APA 7. Basado en fuentes (Scielo, Redalyc, Dialnet, Scopus, Google Académico).
5. CONCLUSIONES: Un párrafo por cada objetivo, 85-90 palabras cada uno.
6. RECOMENDACIONES: Una por conclusión, máximo 30 palabras cada una.
7. REFERENCIAS BIBLIOGRÁFICAS: Formato APA 7, fuentes reales/verificables, orden alfabético.

Reglas: Lenguaje académico formal, alta coherencia, sin información falsa.
"""
    else:
        return None
    
    # La llamada a la API debe estar DENTRO de la función y con la indentación correcta
    response = client.models.generate_content(
        model='gemini-3.5-flash', 
        contents=prompt
    )
    return response.text

# Función para crear el archivo Word en memoria
def crear_docx(texto):
    doc = Document()
    doc.add_paragraph(texto)
    bio = io.BytesIO()
    doc.save(bio)
    return bio.getvalue()

# Interfaz
tema = st.text_input("Escribe el tema:")
tipo = st.selectbox("Tipo de trabajo:", ["ensayo", "informe"])

if st.button("Generar Trabajo"):
    if not tema:
        st.warning("Por favor, ingresa un tema.")
    else:
        with st.spinner("Redactando con rigor académico..."):
            try:
                resultado = generar_trabajo(tema, tipo)
                st.session_state['resultado'] = resultado
                st.markdown("---")
                st.write(resultado)
            except Exception as e:
                st.error(f"Error al conectar con la IA: {e}")

# Botón de descarga
if 'resultado' in st.session_state:
    st.download_button(
        label="📥 Descargar en Word (.docx)",
        data=crear_docx(st.session_state['resultado']),
        file_name=f"{tema}.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )