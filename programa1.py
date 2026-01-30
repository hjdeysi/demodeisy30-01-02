import streamlit as st
import pandas as pd

# ---------------------------------
# Configuración básica
# ---------------------------------
st.title("📊 Resultados de Encuesta (Demo)")
st.caption("Dashboard simple para demostración académica")

st.write(
    "Este panel muestra resultados simulados de una encuesta aplicada "
    "a un grupo de participantes. Los datos son ficticios."
)

# ---------------------------------
# Datos simulados de encuesta
# ---------------------------------
data = {
    "Pregunta": [
        "La IA mejora mi productividad",
        "La IA es fácil de usar",
        "Confío en los resultados de la IA",
        "La IA apoya la toma de decisiones"
    ],
    "De acuerdo": [45, 40, 35, 42],
    "Neutral": [10, 15, 20, 12],
    "En desacuerdo": [5, 5, 5, 6]
}

df = pd.DataFrame(data)

# ---------------------------------
# Tabla de resultados
# ---------------------------------
st.subheader("📋 Tabla de resultados")
st.dataframe(df, use_container_width=True)

# ---------------------------------
# Selector de pregunta
# ---------------------------------
pregunta = st.selectbox(
    "Selecciona una pregunta:",
    df["Pregunta"]
)

fila = df[df["Pregunta"] == pregunta].iloc[0]

# ---------------------------------
# Gráfico integrado (sin matplotlib)
# ---------------------------------
st.subheader("📈 Distribución de respuestas")

chart_data = pd.DataFrame({
    "Respuestas": ["De acuerdo", "Neutral", "En desacuerdo"],
    "Cantidad": [
        fila["De acuerdo"],
        fila["Neutral"],
        fila["En desacuerdo"]
    ]
})

st.bar_chart(chart_data.set_index("Respuestas"))

# ---------------------------------
# Nota final
# ---------------------------------
st.info(
    "Demo simple para encuestas académicas. "
    "Puede adaptarse fácilmente a datos reales (CSV, Excel, Google Forms)."
)
