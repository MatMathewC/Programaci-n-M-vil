# ============================================
# APP STREAMLIT - CLASIFICACIÓN IRIS
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

st.set_page_config(
    page_title="Clasificación Iris",
    layout="wide"
)

st.title("🌸 Clasificación del Iris - Comparación de Modelos")
st.write(
    "Aplicación construida con Streamlit para analizar el dataset Iris, "
    "entrenar varios modelos de clasificación y realizar predicciones interactivas."
)

# ============================================
# 1. Cargar datos
# ============================================

@st.cache_data
def load_data():
    # Tu archivo: primera fila = meta-info; luego 4 features + clase 0/1/2
    df = pd.read_csv(
        "iris.csv",
        header=None,
        skiprows=1,
        names=["sepal_length", "sepal_width", "petal_length", "petal_width", "class_id"]
    )

    # Mapear clase numérica a nombre de especie
    map_species = {0: "setosa", 1: "versicolor", 2: "virginica"}
    df["species"] = df["class_id"].map(map_species)

    # Nos quedamos solo con las columnas útiles
    df = df[["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]]
    return df

df = load_data()
class_names = ["setosa", "versicolor", "virginica"]
feature_cols = ["sepal_length", "sepal_width", "petal_length", "petal_width"]

# ============================================
# 2. Entrenar modelos (caché)
# ============================================

@st.cache_resource
def train_models(df):
    X = df[feature_cols]
    y = df["species"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.3,
        random_state=42,
        stratify=y
    )

    # Modelos
    modelos = {}

    # Árbol de decisión (sin escalado)
    modelos["DecisionTree"] = DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    )

    # KNN (con escalado)
    scaler_knn = StandardScaler()
    X_train_scaled_knn = scaler_knn.fit_transform(X_train)
    X_test_scaled_knn = scaler_knn.transform(X_test)

    modelos["KNN"] = (KNeighborsClassifier(n_neighbors=5),
                      scaler_knn,
                      X_train_scaled_knn,
                      X_test_scaled_knn)

    # Regresión Logística (con escalado)
    scaler_log = StandardScaler()
    X_train_scaled_log = scaler_log.fit_transform(X_train)
    X_test_scaled_log = scaler_log.transform(X_test)

    modelos["LogisticRegression"] = (LogisticRegression(max_iter=200),
                                     scaler_log,
                                     X_train_scaled_log,
                                     X_test_scaled_log)

    resultados = {}

    # Entrenar y evaluar
    # Árbol
    tree = modelos["DecisionTree"]
    tree.fit(X_train, y_train)
    y_pred_tree = tree.predict(X_test)

    acc_tree = accuracy_score(y_test, y_pred_tree)
    cm_tree = confusion_matrix(y_test, y_pred_tree, labels=class_names)
    rep_tree = classification_report(y_test, y_pred_tree)

    resultados["DecisionTree"] = {
        "model": tree,
        "scaler": None,  # no usa escalado
        "accuracy": acc_tree,
        "cm": cm_tree,
        "report": rep_tree
    }

    # KNN
    knn, scaler_knn, X_train_knn, X_test_knn = modelos["KNN"]
    knn.fit(X_train_knn, y_train)
    y_pred_knn = knn.predict(X_test_knn)

    acc_knn = accuracy_score(y_test, y_pred_knn)
    cm_knn = confusion_matrix(y_test, y_pred_knn, labels=class_names)
    rep_knn = classification_report(y_test, y_pred_knn)

    resultados["KNN"] = {
        "model": knn,
        "scaler": scaler_knn,
        "accuracy": acc_knn,
        "cm": cm_knn,
        "report": rep_knn
    }

    # Regresión logística
    logreg, scaler_log, X_train_log, X_test_log = modelos["LogisticRegression"]
    logreg.fit(X_train_log, y_train)
    y_pred_log = logreg.predict(X_test_log)

    acc_log = accuracy_score(y_test, y_pred_log)
    cm_log = confusion_matrix(y_test, y_pred_log, labels=class_names)
    rep_log = classification_report(y_test, y_pred_log)

    resultados["LogisticRegression"] = {
        "model": logreg,
        "scaler": scaler_log,
        "accuracy": acc_log,
        "cm": cm_log,
        "report": rep_log
    }

    return resultados


resultados = train_models(df)

# ============================================
# 3. Layout con pestañas
# ============================================

tab_datos, tab_modelos, tab_pred = st.tabs(
    ["📊 Datos", "🤖 Modelos y métricas", "🔮 Predicción interactiva"]
)

# ---------- TAB 1: Datos ----------
with tab_datos:
    st.subheader("Vista general del dataset Iris")

    st.write("Primeras filas del dataset:")
    st.dataframe(df.head())

    col1, col2 = st.columns(2)

    with col1:
        st.write("Estadísticas descriptivas:")
        st.dataframe(df[feature_cols].describe())

    with col2:
        st.write("Distribución de clases (species):")
        st.dataframe(df["species"].value_counts())

    st.markdown("---")
    st.subheader("Visualización rápida")

    col3, col4 = st.columns(2)

    # Boxplot
    with col3:
        st.write("Boxplot de características numéricas")
        fig, ax = plt.subplots()
        ax.boxplot(df[feature_cols].values, labels=feature_cols)
        ax.set_ylabel("Valor (cm)")
        ax.grid(True, axis="y", linestyle="--", alpha=0.5)
        st.pyplot(fig)

    # Scatter pétalos
    with col4:
        st.write("Relación pétalo (petal_length vs petal_width)")
        fig, ax = plt.subplots()
        colores = {"setosa": "red", "versicolor": "green", "virginica": "blue"}
        for esp, color in colores.items():
            subset = df[df["species"] == esp]
            ax.scatter(
                subset["petal_length"],
                subset["petal_width"],
                label=esp,
                alpha=0.7,
                edgecolors="black",
                color=color
            )
        ax.set_xlabel("petal_length (cm)")
        ax.set_ylabel("petal_width (cm)")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()
        st.pyplot(fig)

    # Matriz de correlación
    st.subheader("Matriz de correlación")
    corr = df[feature_cols].corr()
    fig, ax = plt.subplots()
    im = ax.imshow(corr, cmap="Blues")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    ax.set_xticks(range(len(feature_cols)))
    ax.set_xticklabels(feature_cols, rotation=45, ha="right")
    ax.set_yticks(range(len(feature_cols)))
    ax.set_yticklabels(feature_cols)
    ax.set_title("Correlación entre características")
    # Mostrar valores numéricos
    for i in range(len(feature_cols)):
        for j in range(len(feature_cols)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}",
                    ha="center", va="center", color="black")
    fig.tight_layout()
    st.pyplot(fig)

# ---------- TAB 2: Modelos y métricas ----------
with tab_modelos:
    st.subheader("Comparación de modelos")

    # Tabla de accuracy
    acc_df = pd.DataFrame({
        "Modelo": list(resultados.keys()),
        "Accuracy": [res["accuracy"] for res in resultados.values()]
    })
    acc_df["Accuracy"] = acc_df["Accuracy"].round(4)
    st.write("Accuracy por modelo:")
    st.dataframe(acc_df, hide_index=True)

    st.markdown("---")

    modelo_sel = st.selectbox(
        "Selecciona un modelo para ver detalles:",
        options=list(resultados.keys())
    )

    res = resultados[modelo_sel]

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Accuracy", f"{res['accuracy']:.4f}")
        st.write("Reporte de clasificación:")
        st.text(res["report"])

    with col2:
        st.write("Matriz de confusión")
        fig, ax = plt.subplots()
        disp = ConfusionMatrixDisplay(
            confusion_matrix=res["cm"],
            display_labels=class_names
        )
        disp.plot(ax=ax, cmap="Blues", colorbar=False)
        ax.set_title(f"Matriz de confusión - {modelo_sel}")
        st.pyplot(fig)

# ---------- TAB 3: Predicción interactiva ----------
with tab_pred:
    st.subheader("Predicción de especie de Iris")

    modelo_pred = st.selectbox(
        "Modelo para predecir:",
        options=list(resultados.keys()),
        key="modelo_pred"
    )

    st.write("Ajusta las características de la flor:")

    col1, col2 = st.columns(2)

    with col1:
        sepal_length = st.slider(
            "sepal_length (cm)",
            float(df["sepal_length"].min()),
            float(df["sepal_length"].max()),
            float(df["sepal_length"].mean())
        )
        sepal_width = st.slider(
            "sepal_width (cm)",
            float(df["sepal_width"].min()),
            float(df["sepal_width"].max()),
            float(df["sepal_width"].mean())
        )

    with col2:
        petal_length = st.slider(
            "petal_length (cm)",
            float(df["petal_length"].min()),
            float(df["petal_length"].max()),
            float(df["petal_length"].mean())
        )
        petal_width = st.slider(
            "petal_width (cm)",
            float(df["petal_width"].min()),
            float(df["petal_width"].max()),
            float(df["petal_width"].mean())
        )

    if st.button("Predecir especie"):
        res = resultados[modelo_pred]
        modelo = res["model"]
        scaler = res["scaler"]

        X_new = np.array([[sepal_length, sepal_width, petal_length, petal_width]])

        if scaler is not None:
            X_new = scaler.transform(X_new)

        pred = modelo.predict(X_new)[0]

        st.success(f"🌸 El modelo **{modelo_pred}** predice que la flor es: **{pred}**")
