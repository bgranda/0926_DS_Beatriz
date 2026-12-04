# API de Predicción de Supervivencia en Cáncer de Mama

## Objetivo

El objetivo de esta API es proporcionar un servicio capaz de predecir la supervivencia de pacientes con cáncer de mama utilizando un modelo de Machine Learning previamente entrenado.

La API recibe información clínica y demográfica del paciente, aplica las mismas transformaciones utilizadas durante el entrenamiento del modelo y devuelve una predicción.

---

# Arquitectura

La aplicación está desarrollada utilizando Flask como framework backend.

El flujo de funcionamiento es:

1. El cliente envía datos mediante una petición HTTP.
2. Flask recibe la petición.
3. El scaler transforma los datos de entrada.
4. El modelo realiza la predicción.
5. La API devuelve la respuesta en formato JSON.

---

# Endpoints

## 1. Health Check

Ruta:

GET /health

Objetivo:

Comprobar que la aplicación está funcionando correctamente.

Respuesta esperada:

{
    "status": "ok",
    "model_loaded": true
}

---

## 2. Endpoint con parámetros en Path

Ruta:

GET /patient/<id>

Objetivo:

Mostrar información básica asociada a un identificador de paciente.

Ejemplo:

GET /patient/25

Respuesta:

{
    "patient_id": 25,
    "message": "Información del paciente 25"
}

---

## 3. Endpoint con parámetros Query

Ruta:

GET /survival-info?age=60

Objetivo:

Recibir parámetros mediante query string para realizar consultas sencillas.

Ejemplo:

GET /survival-info?age=60

Respuesta:

{
    "age": 60,
    "message": "Consulta recibida correctamente"
}

---

## 4. Endpoint de predicción

Ruta:

POST /predict

Objetivo:

Recibir las variables del paciente y devolver una predicción generada por el modelo de Machine Learning.

Formato de entrada:

JSON

Variables requeridas:

- Age
- T Stage
- N Stage
- 6th Stage
- Grade
- A Stage
- Tumor Size
- Estrogen Status
- Progesterone Status
- Regional Node Examined
- Regional Node Positive
- Race_Other
- Race_White
- Marital Status_Married
- Marital Status_Separated
- Marital Status_Single
- Marital Status_Widowed

Respuesta:

{
    "prediction": 1
}

---

# Gestión de errores

La API incorpora manejo de excepciones para:

- Variables faltantes
- Formatos incorrectos
- Errores de transformación
- Errores del modelo

Todas las incidencias devuelven un mensaje informativo junto con el código HTTP correspondiente.

---

# Tecnologías utilizadas

- Python
- Flask
- NumPy
- Pandas
- Scikit-Learn
- Joblib

---

# Despliegue

La aplicación será desplegada en Render y quedará accesible mediante una URL pública.