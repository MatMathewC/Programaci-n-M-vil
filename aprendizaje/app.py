# Importar la libreria streamlit para la creación de la aplicación web
import streamlit as st
# Importar la libreria numpy para los procesos estadíticos
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split

# Método para la carga de datos
@st.cache_data
def cargar_datos():
    # Crear datos ficticios para hacer las pruebas de aprendizaje automático
    data = pd.DataFrame(
        [
            # IA
            {"Asignatura": "IA" ,"horas_estudio": 2, "asistencia": 95, "aprueba": 1},
            {"Asignatura": "IA" ,"horas_estudio": 4, "asistencia": 80, "aprueba": 1},
            {"Asignatura": "IA" ,"horas_estudio": 1, "asistencia": 65, "aprueba": 0},
            {"Asignatura": "IA" ,"horas_estudio": 3, "asistencia": 75, "aprueba": 0},
            {"Asignatura": "IA" ,"horas_estudio": 5, "asistencia": 88, "aprueba": 1},

            # Mineria de Datos
            {"Asignatura": "Mineria de Datos" ,"horas_estudio": 3, "asistencia": 100, "aprueba": 1},
            {"Asignatura": "Mineria de Datos" ,"horas_estudio": 2, "asistencia": 78, "aprueba": 0},
            {"Asignatura": "Mineria de Datos" ,"horas_estudio": 5, "asistencia": 90, "aprueba": 1},
            {"Asignatura": "Mineria de Datos" ,"horas_estudio": 1, "asistencia": 60, "aprueba": 0},
            {"Asignatura": "Mineria de Datos" ,"horas_estudio": 4, "asistencia": 82, "aprueba": 1},

            # Estrucutra de Datos
            {"Asignatura": "Estrucutra de Datos" ,"horas_estudio": 4, "asistencia": 95, "aprueba": 1},
            {"Asignatura": "Estrucutra de Datos" ,"horas_estudio": 2, "asistencia": 70, "aprueba": 0},
            {"Asignatura": "Estrucutra de Datos" ,"horas_estudio": 3, "asistencia": 85, "aprueba": 1},
            {"Asignatura": "Estrucutra de Datos" ,"horas_estudio": 1, "asistencia": 55, "aprueba": 0},
            {"Asignatura": "Estrucutra de Datos" ,"horas_estudio": 5, "asistencia": 88, "aprueba": 1},

            # Ingenieria de Software
            {"Asignatura": "Ingenieria de Software" ,"horas_estudio": 6, "asistencia": 92, "aprueba": 1},
            {"Asignatura": "Ingenieria de Software" ,"horas_estudio": 3, "asistencia": 79, "aprueba": 0},
            {"Asignatura": "Ingenieria de Software" ,"horas_estudio": 2, "asistencia": 65, "aprueba": 0},
            {"Asignatura": "Ingenieria de Software" ,"horas_estudio": 5, "asistencia": 85, "aprueba": 1},
            {"Asignatura": "Ingenieria de Software" ,"horas_estudio": 4, "asistencia": 81, "aprueba": 1},

            # Programación Móvil
            {"Asignatura": "Programación Móvil" ,"horas_estudio": 5, "asistencia": 100, "aprueba": 1},
            {"Asignatura": "Programación Móvil" ,"horas_estudio": 2, "asistencia": 72, "aprueba": 0},
            {"Asignatura": "Programación Móvil" ,"horas_estudio": 3, "asistencia": 77, "aprueba": 0},
            {"Asignatura": "Programación Móvil" ,"horas_estudio": 4, "asistencia": 84, "aprueba": 1},
            {"Asignatura": "Programación Móvil" ,"horas_estudio": 6, "asistencia": 90, "aprueba": 1},
        ]
    )
    return data

# Entrenar el modelo de regresión lineal
@st.cache_resource
def entrenar_modelo(datos: pd.DataFrame) -> tuple[LogisticRegression, dict[str, float], np.ndarray]:
    # Entrenar el modelo de regresión lineal
    # modelo = LogisticRegression()
    x = datos[["horas_estudio","asistencia"]].values
    y = datos["aprueba"].values
    # modelo.fit(x,y)
    # return modelo
    X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42, stratify=y)
    modelo = LogisticRegression()
    modelo.fit(X_train, y_train)
    y_pred = modelo.predict(X_test)

    # Presentar métricas de evaluación
    metricas = {
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(y_test, y_pred, zero_division=0),
        "Recall": recall_score(y_test, y_pred, zero_division=0),
        "F1_Score": f1_score(y_test, y_pred, zero_division=0),        
    }
    matriz_confusion = confusion_matrix(y_test, y_pred)
    return modelo, metricas, matriz_confusion

# Métodod principal main
def main():
    st.title("Aplicación de Regresión Lineal")
    st.write(
        """
        Este ejemplo muestra como entrenar y usar el modelo sencillo de aprendizaje automático / Regresión Logísitca
        
        Variables a considerar son:
        - Horas de estudio por semana
        - Procentaje de asistencia a clases
        """
    )


    datos = cargar_datos()
    # Procesar y entrenar el modelo
    # modelo = entrenar_modelo(datos)
    modelo, metricas, matriz_confusion = entrenar_modelo(datos)

    # Carga de datos en una Tabla
    st.subheader("Datos de Entrenamiento")
    st.dataframe(datos, hide_index=True)

    # Presentar las métricas de evaluación
    st.subheader("Métricas de Evaluación del Modelo")
    for nombre, valor in metricas.items():
        st.write(f"- {nombre}: {valor:.2f}")
    st.write("Matriz de Confusión: ")
    st.dataframe(pd.DataFrame(
        matriz_confusion, 
        index=pd.Index(["No aprobó", "Aprobó"], name="Valor Real"),
        columns=pd.Index(["No aprobó", "Aprobó"], name="Predicción"),
        )
    )
        

    # Presentar el proceso de calsificación / predicción
    st.header("Introduce los datos del estudiante")
    horas_estudio = st.slider("Horas de estudio por semana", min_value=0, max_value=40, value=5, step=1)
    asistencia = st.slider("Porcentaje de asistencia a clases", min_value=0, max_value=100, value=80, step=1)

    st.write("Parámetros ingresados: ")
    st.write(f"- Horas de estudio por semana: {horas_estudio}")
    st.write(f"- Porcentaje de asistencia a clases: {asistencia}%")


    if st.button("Predecir si el estudiante aprobará"):
        # Realizar predicción
        entrada = np.array([[horas_estudio, asistencia]])
        # El predict_proba devuelve la probabilidad de que el estudiante apruebe
        probabilidad_aprobar = modelo.predict_proba(entrada)[0][1]
        st.write(f"La probabilidad de que el estudiante apruebe es: {probabilidad_aprobar:.2f}")

        if probabilidad_aprobar >= 0.8:
            st.success("El estudiante tiene alta probabilidad de aprobar.")
        elif probabilidad_aprobar >= 0.6:
            st.warning("El estudiante tiene probabilidad media de aprobar. Se reomienda estudiar más.")
        else:
            st.error("El estudiante tiene muy baja probabilidad de aprobar.")

if __name__ == '__main__':
    main()
    