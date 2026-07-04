import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="TP1 - Analyseur CSV", layout="wide")
st.title("📊 Application Streamlit d’analyse exploratoire d’un fichier CSV")

uploaded_file = st.sidebar.file_uploader("Chargez un fichier CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    # 1. Informations globales
    st.header("Informations générales")
    col1, col2, col3 = st.columns(3)
    col1.metric("Nombre de lignes", df.shape[0])
    col2.metric("Nombre de colonnes", df.shape[1])
    col3.metric("Doublons détectés", df.duplicated().sum())

    # 2. Structure et qualité
    st.subheader("Structure et données manquantes")
    stats_df = pd.DataFrame({
        'Type': df.dtypes,
        'Valeurs manquantes': df.isnull().sum()
    })
    st.dataframe(stats_df.T)

    # 3. Statistiques descriptives
    st.subheader("Statistiques descriptives")
    st.write(df.describe())

    # 4. Visualisations
    st.header("Visualisations")
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()

    if len(numeric_cols) >= 1:
        # Histogramme pour la distribution
        selected_num = st.selectbox("Choisir une colonne pour l'histogramme", numeric_cols)
        fig1 = px.histogram(df, x=selected_num, title=f"Distribution de {selected_num}")
        st.plotly_chart(fig1, use_container_width=True)

    if len(numeric_cols) >= 2:
        # Scatter plot pour la corrélation
        st.subheader("Corrélation entre deux variables")
        col_x = st.selectbox("Axe X", numeric_cols, index=0)
        col_y = st.selectbox("Axe Y", numeric_cols, index=1)
        fig2 = px.scatter(df, x=col_x, y=col_y, title=f"{col_x} vs {col_y}")
        st.plotly_chart(fig2, use_container_width=True)
else:
    st.info("Veuillez charger un fichier CSV pour commencer.")