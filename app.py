import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import openai

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(
    page_title="Analizador Inteligente CSV | by Valentín Luis",
    page_icon="📊",
    layout="wide"
)

# --- ESTILO PERSONALIZADO ---
st.markdown("""
    <style>
    body {
        background-color: #f8f9fa;
    }
    .title {
        font-size: 2.2rem;
        color: #1d3557;
        text-align: center;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        color: #457b9d;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .footer {
        color: #999;
        text-align: center;
        margin-top: 3rem;
        font-size: 0.9rem;
    }
    .stButton>button {
        background-color: #1d3557;
        color: white;
        border-radius: 8px;
        padding: 8px 16px;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #457b9d;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# --- CABECERA ---
st.markdown('<div class="title">📊 Analizador Inteligente de Archivos CSV</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Desarrollado con IA y código por <b>Valentín Luis</b> — Powered by Streamlit & OpenAI</div>', unsafe_allow_html=True)

# --- SELECCIÓN DE ARCHIVO ---
uploaded_file = st.file_uploader("📂 Subí tu archivo CSV para analizar", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("✅ Archivo cargado correctamente")
    st.write("Vista previa de los datos:")
    st.dataframe(df.head())

    # --- ESTADÍSTICAS ---
    st.subheader("📈 Estadísticas generales")
    st.write(df.describe())

    # --- VISUALIZACIÓN ---
    st.subheader("📊 Visualización de datos")
    numeric_cols = df.select_dtypes(include=["number"]).columns

    if len(numeric_cols) > 0:
        col = st.selectbox("Elegí una columna numérica para graficar:", numeric_cols)
        plt.figure(figsize=(8, 4))
        plt.hist(df[col], bins=20, color="#1d3557", alpha=0.8)
        plt.title(f"Distribución de '{col}'", fontsize=12)
        plt.xlabel(col)
        plt.ylabel("Frecuencia")
        st.pyplot(plt)
    else:
        st.warning("⚠️ No se encontraron columnas numéricas para graficar.")

    # --- ANÁLISIS CON IA ---
    st.subheader("🧠 Análisis con Inteligencia Artificial (opcional)")
    st.write("Podés generar un resumen automático con IA si ingresás tu clave de OpenAI.")

    openai_key = st.text_input("🔑 API Key de OpenAI", type="password")

    if st.button("Generar análisis con IA"):
        if not openai_key:
            st.warning("Ingresá tu API key para continuar.")
        else:
            openai.api_key = openai_key
            prompt = f"Analizá estos datos y escribí un resumen en español con hallazgos y posibles interpretaciones:\n{df.describe()}"

            with st.spinner("Analizando con IA..."):
                try:
                    response = openai.ChatCompletion.create(
                        model="gpt-3.5-turbo",
                        messages=[{"role": "user", "content": prompt}]
                    )
                    analysis = response["choices"][0]["message"]["content"]
                    st.markdown("### 📋 Análisis generado por IA:")
                    st.write(analysis)
                except Exception as e:
                    st.error(f"Error al generar análisis: {e}")

else:
    # --- PANTALLA DE BIENVENIDA ---
    st.markdown("""
        <div style='text-align:center; margin-top:50px;'>
            <h3>👋 Bienvenido a tu Analizador Inteligente CSV</h3>
            <p>Esta herramienta analiza tus datos, genera estadísticas, gráficos y un resumen con Inteligencia Artificial.</p>
            <p>Subí un archivo CSV para comenzar y descubrí insights en segundos.</p>
        </div>
    """, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("<div class='footer'>© 2025 - Proyecto desarrollado por Valentín Luis | Vibe Coding con IA 💻✨</div>", unsafe_allow_html=True)
