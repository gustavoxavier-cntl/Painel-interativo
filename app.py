import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Painel Interativo", layout="wide")
st.title("Painel Interativo de Visualização de Dados")

uploaded_file = st.file_uploader("📁 Envie um arquivo CSV para visualizar os dados", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("🔍 Prévia dos Dados")
    st.dataframe(df)

    st.subheader("📊 Gráfico Interativo")
    colunas_numericas = df.select_dtypes(include='number').columns.tolist()
    colunas_categoricas = df.select_dtypes(exclude='number').columns.tolist()

    if colunas_numericas and colunas_categoricas:
        eixo_x = st.selectbox("Selecione a coluna para o eixo X", colunas_categoricas)
        eixo_y = st.selectbox("Selecione a coluna para o eixo Y", colunas_numericas)

        if eixo_x and eixo_y:
            fig = px.bar(df, x=eixo_x, y=eixo_y, title=f"Gráfico de {eixo_y} por {eixo_x}")
            st.plotly_chart(fig, use_container_width=True)

    st.subheader("📈 Estatísticas Descritivas")
    st.write(df.describe())
else:
    st.info("Por favor, envie um arquivo CSV para começar.")
