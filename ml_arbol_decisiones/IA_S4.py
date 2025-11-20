# ============================================
# MODELO DE ARBOL DE DECISION
# Mateo Merchán
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Métodod principal main
def main():
    st.title("Aplicación de Arbol de Decision - Dataset Vehículos")
    st.write(
        """
        Conocer que podemos hacer con un dataset de vehículos utilizando un arbol de decision
        """
    )

    # Cargar los datos del dataset
    try:
        # Utilizar pandas para cargar el dataset
        # read_csv() se utiliza para cargar los datos desde un archivo CSV
        # sep=";" se utiliza para especificar el separador de campos
        df = pd.read_csv('data/automoviles.csv', sep=";", encoding='utf-8')
    except UnicodeDecodeError:
        try:
            df = pd.read_csv('data/automoviles.csv', sep=";", encoding='latin-1')
        except UnicodeDecodeError:
            df = pd.read_csv('data/automoviles.csv', sep=";", encoding='cp1252')

        st.success(f"Dataset cargado correctamente {len(df)} - registros")
        # Mostrar el dataframe
    except Exception as e:
        st.write(f"No se pudo cargar el dataset: {e}")


    # Limpieza de los datos
    df = df.replace('?', np.nan) # Reemplazar ? con N/N
    df = df.replace('', np.nan) # Reemplazar '' con None

    # Presentar 3 columnas con datos inciales
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Cantidad de Filas", len(df))
    with col2:
        st.metric("Cantidad de Columnas", len(df.columns))
    with col3:
        st.metric("Cantidad de Nulos", df.isnull().sum().sum())

    st.subheader("Datos de Entrenamiento")
    st.dataframe(df)

    st.divider()

    # Ver los tipos de datos de las columnas
    with st.expander("Tipos de Datos"):
        st.write(list(df.columns))
        st.dataframe(df.dtypes.reset_index().rename(columns={0: "Tipos de Datos"}), use_container_width=True, hide_index=True)

        # Ver los valores restantes
        st.write("Valores faltantes")
        faltantes = df.isnull().sum()
        faltantes_df = pd.DataFrame(
            {
                "Columna": faltantes.index,
                "Valores Faltantes": faltantes.values,
                "Porcentaje": ((faltantes.values / len(df)) * 100).round(2),
            }
        ).sort_values(by="Valores Faltantes", ascending=False)
        st.dataframe(
            faltantes_df[faltantes_df["Valores Faltantes"] > 0],
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    str.subheader("Seleccionamos las variables objetivo y predictoras")
        
        
if __name__ == '__main__':
    main()
    

