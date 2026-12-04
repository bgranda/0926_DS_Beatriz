# DOCUMENTACIÓN TÉCNICA RESUMIDA
## Breast Cancer Survival Prediction API

**Autora:** Beatriz Granda

**Bootcamp:** Data Science e Inteligencia Artificial - The Bridge

---

# 1. Resumen del proyecto

Este proyecto consiste en la productivización de un modelo de Machine Learning para la predicción de supervivencia en pacientes con cáncer de mama mediante una API REST desarrollada con Flask.

La aplicación recibe variables clínicas y demográficas de un paciente, aplica las mismas transformaciones utilizadas durante el entrenamiento y devuelve una predicción junto con una medida de confianza.

La API se encuentra desplegada públicamente en Render y puede ser consumida desde cualquier cliente compatible con HTTP.

---

# 2. Objetivo

El objetivo principal es demostrar el ciclo completo de Machine Learning en producción:

1. Entrenamiento del modelo.
2. Serialización de los artefactos.
3. Integración en una API Flask.
4. Despliegue en la nube.
5. Consumo mediante peticiones HTTP.

---

# 3. Arquitectura

```text
Cliente
   │
   ▼
HTTP Request
   │
   ▼
Flask API
   │
   ├── scaler_final.pkl
   │
   └── modelo_final.pkl
         │
         ▼
    Predicción
         │
         ▼
   JSON Response
```

---

# 4. Tecnologías utilizadas

| Tecnología | Función |
|------------|----------|
| Python | Lenguaje principal |
| Flask | Backend API REST |
| Scikit-Learn | Modelo de Machine Learning |
| Pandas | Manipulación de datos |
| NumPy | Operaciones numéricas |
| Joblib | Persistencia del modelo |
| Gunicorn | Servidor WSGI |
| Git | Control de versiones |
| GitHub | Repositorio remoto |
| Render | Despliegue en la nube |

---

# 5. Modelo de Machine Learning

## Algoritmo

El modelo final seleccionado es:

```python
LogisticRegression(
    class_weight='balanced',
    max_iter=1000,
    random_state=42
)
```

## Archivos utilizados

```text
model/
├── modelo_final.pkl
└── scaler_final.pkl
```

### modelo_final.pkl

Contiene el modelo entrenado utilizado para realizar las predicciones.

### scaler_final.pkl

Contiene el escalador utilizado durante la fase de entrenamiento para garantizar la consistencia de los datos de entrada.

---

# 6. Variables de entrada

El modelo utiliza las siguientes variables:

```text
Age
T Stage
N Stage
6th Stage
Grade
A Stage
Tumor Size
Estrogen Status
Progesterone Status
Regional Node Examined
Regional Node Positive
Race_Other
Race_White
Marital Status_Married
Marital Status_Separated
Marital Status_Single
Marital Status_Widowed
```

Total de variables:

```text
17
```

---

# 7. Funcionalidades principales

La aplicación proporciona:

- Verificación del estado del servicio.
- Rutas con parámetros en path.
- Rutas con parámetros query.
- Predicción mediante JSON.
- Manejo básico de errores.
- Respuestas en formato JSON.

---

# 8. Endpoints disponibles

## Home

```http
GET /
```

Devuelve información general del servicio.

---

## Health Check

```http
GET /health
```

Verifica:

- Disponibilidad del servidor.
- Carga correcta del modelo.
- Carga correcta del scaler.

---

## Endpoint Path Parameter

```http
GET /patient/<id>
```

Ejemplo:

```http
GET /patient/25
```

---

## Endpoint Query Parameter

```http
GET /survival-info?age=55
```

Permite realizar consultas utilizando parámetros de URL.

---

## Endpoint Predict

```http
POST /predict
```

Recibe los datos del paciente y devuelve la predicción generada por el modelo.

Formato:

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

---

# 9. Flujo de predicción

```text
Recepción JSON
        │
        ▼
Validación de campos
        │
        ▼
Creación DataFrame
        │
        ▼
Aplicación del scaler
        │
        ▼
Predicción del modelo
        │
        ▼
Cálculo de probabilidades
        │
        ▼
Respuesta JSON
```

---

# 10. Formato de respuesta

Ejemplo:

```json
{
  "prediction_class": 1,
  "prediction": "Supervivencia",
  "confidence_percent": 91.84,
  "probability_class_0": 8.16,
  "probability_class_1": 91.84
}
```

### Campos

| Campo | Descripción |
|---------|-------------|
| prediction_class | Clase predicha |
| prediction | Resultado interpretado |
| confidence_percent | Confianza de la predicción |
| probability_class_0 | Probabilidad clase 0 |
| probability_class_1 | Probabilidad clase 1 |

---

# 11. Gestión de errores

La API incorpora validaciones para:

- JSON incorrecto.
- Variables faltantes.
- Carga incorrecta del modelo.
- Carga incorrecta del scaler.
- Endpoints inexistentes.
- Métodos HTTP no permitidos.

Ejemplo:

```json
{
    "error": "Faltan variables obligatorias"
}
```

---

# 12. Despliegue

La aplicación está preparada para desplegarse en Render mediante:

## Build Command

```text
pip install -r requirements.txt
```

## Start Command

```text
gunicorn app:app
```

## Procfile

```text
web: gunicorn app:app
```

---

# 13. Estructura del proyecto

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

# 14. Seguridad y limitaciones

## Seguridad

- No se almacenan datos personales.
- No se registra información clínica enviada.
- La API únicamente realiza inferencias.

## Limitaciones

- Modelo entrenado sobre un conjunto de datos concreto.
- No sustituye la valoración médica profesional.
- Utilización exclusivamente académica y demostrativa.

---

# 15. Futuras mejoras

- Desarrollo de interfaz web.
- Dashboard con Streamlit.
- Integración con bases de datos.
- Monitorización de predicciones.
- Dockerización de la aplicación.
- Automatización CI/CD.

---

# 16. Conclusiones

Se ha desarrollado una solución completa para servir un modelo de Machine Learning mediante una API Flask desplegada en la nube.

La aplicación permite consumir predicciones de supervivencia para pacientes con cáncer de mama mediante peticiones HTTP, demostrando el proceso completo de