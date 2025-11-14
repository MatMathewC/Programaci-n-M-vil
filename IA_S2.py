# ============================================
# CLASIFICADOR DE FRUTAS - MACHINE LEARNING
# Aprendizaje supervisado - Clasificación (KNN)
# ============================================

# 1. Importar bibliotecas
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# ============================================
# 2. Crear dataset de frutas (datos generados)
# ============================================
data = {
    "peso": [150, 180, 120, 130, 200, 220, 85, 90, 95, 300, 310, 320],
    "diametro": [7.0, 7.5, 6.0, 6.2, 8.0, 8.5, 5.0, 5.2, 5.1, 9.0, 9.2, 9.5],
    "color_intensidad": [0.9, 0.85, 0.7, 0.72, 0.95, 0.97, 0.4, 0.42, 0.38, 0.8, 0.82, 0.83],
    "fruta": [
        "manzana", "manzana", "manzana", "manzana",
        "naranja", "naranja",
        "pera", "pera", "pera",
        "sandía", "sandía", "sandía"
    ]
}

df = pd.DataFrame(data)

print("=== DATASET DE FRUTAS ===")
print(df)
print("\nCantidad por tipo de fruta:")
print(df["fruta"].value_counts())

# ============================================
# 3. Visualización rápida
# ============================================
plt.scatter(df["peso"], df["diametro"])
plt.xlabel("Peso (g)")
plt.ylabel("Diámetro (cm)")
plt.title("Distribución de frutas por peso y diámetro")
plt.grid(True)
plt.show()

# ============================================
# 4. Preparar datos (X: características, y: etiqueta)
# ============================================
X = df[["peso", "diametro", "color_intensidad"]]
y = df["fruta"]

print("\nCaracterísticas (X):")
print(X.head())
print("\nEtiqueta (y):")
print(y.head())

# ============================================
# 5. División en entrenamiento y prueba
# ============================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,      # 30% para prueba
    random_state=42,
    stratify=y
)

print("\nTamaño de los conjuntos:")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)

# ============================================
# 6. Escalar características (muy útil para KNN)
# ============================================
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ============================================
# 7. Crear y entrenar el modelo KNN
# ============================================
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train_scaled, y_train)

print("\nModelo KNN entrenado con k = 3 vecinos.")

# ============================================
# 8. Evaluar el modelo
# ============================================
y_pred = knn.predict(X_test_scaled)

print("\n=== EVALUACIÓN DEL MODELO ===")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nReporte de clasificación:")
print(classification_report(y_test, y_pred))
print("Matriz de confusión:")
print(confusion_matrix(y_test, y_pred))

# ============================================
# 9. Predicción con nuevas frutas
# ============================================
print("\n=== PREDICCIÓN CON NUEVAS FRUTAS ===")

# Una sola fruta nueva
nueva_fruta = pd.DataFrame({
    "peso": [190],
    "diametro": [7.8],
    "color_intensidad": [0.93]
})

nueva_fruta_scaled = scaler.transform(nueva_fruta)
prediccion = knn.predict(nueva_fruta_scaled)

print("\nCaracterísticas de la nueva fruta:")
print(nueva_fruta)
print("El modelo predice que es:", prediccion[0])

# Varias frutas nuevas
nuevas_frutas = pd.DataFrame({
    "peso": [100, 210, 310],
    "diametro": [5.0, 8.1, 9.3],
    "color_intensidad": [0.45, 0.96, 0.81]
})

nuevas_frutas_scaled = scaler.transform(nuevas_frutas)
predicciones = knn.predict(nuevas_frutas_scaled)

print("\nNuevas frutas a clasificar:")
print(nuevas_frutas)
print("Predicciones del modelo:", list(predicciones))
