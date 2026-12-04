# Breast Cancer Survival Prediction API

## Autora

Beatriz Granda

---

# Descripción del proyecto

Este proyecto consiste en el desarrollo de una API REST utilizando Flask para desplegar un modelo de Machine Learning capaz de predecir la supervivencia de pacientes con cáncer de mama a partir de variables clínicas y demográficas.

La API recibe información del paciente mediante peticiones HTTP, aplica las mismas transformaciones utilizadas durante el entrenamiento del modelo y devuelve una predicción junto con la probabilidad asociada.

Este proyecto ha sido desarrollado como parte del Bootcamp de Data Science e Inteligencia Artificial de The Bridge.

---

# Tecnologías utilizadas

- Python 3.11
- Flask
- Scikit-Learn
- Pandas
- NumPy
- Joblib
- Gunicorn
- Git
- GitHub
- Render

---

# Estructura del proyecto

```text
breast-cancer-survival-api/
│
├── app.py
├── requirements.txt
├── Procfile
├── runtime.txt
├── README.md
│
└── model/
    ├── modelo_final.pkl
    └── scaler_final.pkl
```

---

# Modelo de Machine Learning

## Algoritmo

Logistic Regression

```python
LogisticRegression(
    class_weight='balanced',
    max_iter=1000,
    random_state=42
)
```

## Archivos del modelo

### Modelo entrenado

```text
model/modelo_final.pkl
```

### Scaler

```text
model/scaler_final.pkl
```

---

# Variables de entrada

El modelo utiliza las siguientes variables:

| Variable |
|-----------|
| Age |
| T Stage |
| N Stage |
| 6th Stage |
| Grade |
| A Stage |
| Tumor Size |
| Estrogen Status |
| Progesterone Status |
| Regional Node Examined |
| Regional Node Positive |
| Race_Other |
| Race_White |
| Marital Status_Married |
| Marital Status_Separated |
| Marital Status_Single |
| Marital Status_Widowed |

---

# Instalación local

## Clonar repositorio

```bash
git clone https://github.com/TU_USUARIO/breast-cancer-survival-api.git
```

Entrar en la carpeta:

```bash
cd breast-cancer-survival-api
```

---

## Crear entorno virtual

### Windows

```bash
python -m venv venv
```

Activar:

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecutar la aplicación

```bash
python app.py
```

La aplicación quedará disponible en:

```text
http://127.0.0.1:5000
```

---

# Endpoints disponibles

## Home

### Endpoint

```http
GET /
```

### Respuesta

```json
{
    "project": "Breast Cancer Survival Prediction API",
    "version": "1.0",
    "status": "running"
}
```

---

## Health Check

### Endpoint

```http
GET /health
```

### Objetivo

Verificar que la API está funcionando correctamente y que el modelo se ha cargado.

### Respuesta

```json
{
    "status": "ok",
    "model_loaded": true
}
```

---

## Endpoint con parámetro Path

### Endpoint

```http
GET /patient/<id>
```

### Ejemplo

```http
GET /patient/25
```

### Respuesta

```json
{
    "patient_id": 25,
    "message": "Consulta del paciente 25"
}
```

---

## Endpoint con Query Parameters

### Endpoint

```http
GET /survival-info?age=55
```

### Ejemplo

```http
GET /survival-info?age=55
```

### Respuesta

```json
{
    "age": 55,
    "message": "Consulta recibida correctamente"
}
```

---

## Endpoint de predicción

### Endpoint

```http
POST /predict
```

### Headers

```text
Content-Type: application/json
```

### Ejemplo de Body

```json
{
    "Age": 55,
    "T Stage": 2,
    "N Stage": 1,
    "6th Stage": 2,
    "Grade": 3,
    "A Stage": 1,
    "Tumor Size": 30,
    "Estrogen Status": 1,
    "Progesterone Status": 1,
    "Regional Node Examined": 15,
    "Regional Node Positive": 3,
    "Race_Other": 0,
    "Race_White": 1,
    "Marital Status_Married": 1,
    "Marital Status_Separated": 0,
    "Marital Status_Single": 0,
    "Marital Status_Widowed": 0
}
```

### Ejemplo de respuesta

```json
{
    "prediction_class": 1,
    "prediction": "Supervivencia",
    "confidence_percent": 91.84,
    "probability_class_0": 8.16,
    "probability_class_1": 91.84
}
```

---

# Gestión de errores

La API incorpora validaciones para:

- Falta de variables obligatorias.
- JSON incorrecto.
- Error en el escalado.
- Error durante la predicción.
- Endpoints inexistentes.
- Métodos HTTP no permitidos.

Ejemplo:

```json
{
    "error": "Faltan variables obligatorias"
}
```

---

# Despliegue en Render

## Crear cuenta

Acceder a:

https://render.com

Iniciar sesión con GitHub.

---

## Crear nuevo servicio

Seleccionar:

```text
New Web Service
```

Conectar el repositorio del proyecto.

---

## Configuración

### Build Command

```text
pip install -r requirements.txt
```

### Start Command

```text
gunicorn app:app
```

### Runtime

```text
Python 3
```

### Plan

```text
Free
```

---

## Archivos necesarios

### Procfile

```text
web: gunicorn app:app
```

### runtime.txt

```text
python-3.11.9
```

---

# URL del servicio

Una vez desplegada, la aplicación estará disponible en una URL similar a:

```text
https://breast-cancer-survival-api.onrender.com
```

---

# Ejemplo de prueba pública

Health Check:

```http
GET /health
```

Predicción:

```http
POST /predict
```

---

# Trabajo con Git

Durante el desarrollo se han utilizado las siguientes funcionalidades:

- Repositorio GitHub.
- Commits periódicos.
- Ramas de desarrollo.
- Pull Requests para integración de cambios.
- Control de versiones del código.

---

# Futuras mejoras

- Interfaz web para introducir datos del paciente.
- Dashboard con Streamlit.
- Monitorización de métricas.
- Registro de predicciones.
- Integración con bases de datos.