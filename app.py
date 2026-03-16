import streamlit as st
import pandas as pd

st.title("Demo de scoring")
st.subheader("Estimación simple a partir de variables de entrada")
st.write("Completá los datos y observá el resultado")


edad = st.slider("Edad", 18, 80, 30)
ingreso = st.number_input("Ingreso mensual", min_value=0, value=500000)
tiene_deuda = st.selectbox("¿Tiene deuda actual?", ["No", "Sí"])

if ingreso <= 100000:
    st.error("El ingreso debe ser mayor a 100000")

if st.button("Evaluar perfil"):

    score = ingreso / 100000

    if edad < 25:
        score -= 1

    if tiene_deuda == "Sí":
        score -= 2

    st.subheader("Resultado")

    if score >= 5:
        st.success("Perfil aprobado")
    else:
        st.error("Perfil no aprobado")

    df = pd.DataFrame({
        "Variable": ["Edad", "Ingreso", "Score"],
        "Valor": [edad, ingreso, score]
    })

    st.dataframe(df)
    st.bar_chart(df.set_index("Variable"))
