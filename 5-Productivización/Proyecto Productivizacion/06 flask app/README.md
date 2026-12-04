# Breast Cancer Survival Prediction API

## Autora

Beatriz Granda

---

# Descripción del proyecto

Este proyecto consiste en el desarrollo de una API REST utilizando Flask para desplegar un modelo de Machine Learning capaz de predecir la supervivencia de pacientes con cáncer de mama a partir de variables clínicas y demográficas.

La API recibe información del paciente mediante peticiones HTTP, aplica las mismas transformaciones utilizadas durante el entrenamiento del modelo y devuelve una predicción junto con el nivel de confianza asociado.

El proyecto ha sido desarrollado como parte del Bootcamp de Data Science e Inteligencia Artificial de The Bridge.

---

# Objetivos del proyecto

- Desarrollar una API REST utilizando Flask.
- Integrar un modelo de Machine Learning entrenado previamente.
- Servir predicciones mediante endpoints HTTP.
- Aplicar escalado de variables utilizando el scaler empleado durante el entrenamiento.
- Desplegar la solución en una plataforma accesible públicamente.
- Gestionar versiones mediante Git y GitHub.

---

# Arquitectura de la solución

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

# Tecnologías utilizadas

| Tecnología | Uso |
|------------|-----|
| Python | Desarrollo principal |
| Flask | Framework API REST |
| Scikit-Learn | Modelo Machine Learning |
| Pandas | Manipulación de datos |
| NumPy | Operaciones numéricas |
| Joblib | Serialización del modelo |
| Gunicorn | Servidor WSGI |
| Git | Control de versiones |
| GitHub | Repositorio remoto |
| Render | Despliegue |

---

# Modelo de Machine Learning

## Algoritmo utilizado

```python
LogisticRegression(
    class_weight='balanced',
    max_iter=1000,
    random_state=42
)
```

## Archivos del modelo

```text
model/
├── modelo_final.pkl
└── scaler_final.pkl
```

---

# Variables de entrada

El modelo recibe 17 variables:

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

# Instalación detallada paso a paso

## Paso 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/breast-cancer-survival-api.git
```

Acceder al directorio:

```bash
cd breast-cancer-survival-api
```

---

## Paso 2. Verificar Python

Comprobar la instalación:

```bash
python --version
```

Resultado esperado:

```text
Python 3.11.x
```

---

## Paso 3. Crear entorno virtual

### Windows

```bash
python -m venv venv
```

### Linux / Mac

```bash
python3 -m venv venv
```

---

## Paso 4. Activar entorno virtual

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Paso 5. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## Paso 6. Verificar estructura

Comprobar la existencia de:

```text
model/modelo_final.pkl
model/scaler_final.pkl
```

---

## Paso 7. Ejecutar la aplicación

```bash
python app.py
```

Salida esperada:

```text
MODELO CARGADO CORRECTAMENTE
Running on http://127.0.0.1:5000
```

---

## Paso 8. Verificar funcionamiento

Abrir:

```text
http://127.0.0.1:5000/health
```

Respuesta:

```json
{
    "status": "ok",
    "model_loaded": true
}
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

### Respuesta

```json
{
    "status": "ok",
    "model_loaded": true
}
```

---

## Path Parameters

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

## Query Parameters

### Endpoint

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

## Predicción

### Endpoint

```http
POST /predict
```

### Headers

```text
Content-Type: application/json
```

### Body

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

### Respuesta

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

# Despliegue en Render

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

## Configuración Render

### Build Command

```text
pip install -r requirements.txt
```

### Start Command

```text
gunicorn app:app
```

### Plan

```text
Free
```

---

# Troubleshooting

## Tabla rápida de errores y soluciones

| Error | Causa probable | Solución |
|---------|----------------|-----------|
| python is not recognized | Python no instalado | Instalar Python y añadir a PATH |
| No module named flask | Dependencias no instaladas | pip install -r requirements.txt |
| modelo_final.pkl not found | Modelo ausente | Revisar carpeta model |
| scaler_final.pkl not found | Scaler ausente | Revisar carpeta model |
| 404 Not Found | Endpoint incorrecto | Verificar URL |
| 405 Method Not Allowed | Método HTTP incorrecto | Revisar GET/POST |
| Error 500 | Excepción interna | Revisar logs |
| Build Failed en Render | Dependencias incorrectas | Revisar requirements.txt |
| model_loaded = false | Modelo no cargado | Comprobar rutas de los .pkl |
| gunicorn: command not found | Gunicorn ausente | Añadirlo a requirements.txt |
| ValueError scaler | Variables incorrectas | Verificar columnas y orden |
| JSON inválido | Body incorrecto | Corregir formato JSON |

---

## Problema: No se encuentra Flask

```text
ModuleNotFoundError: No module named 'flask'
```

### Solución

```bash
pip install -r requirements.txt
```

---

## Problema: No se encuentra el modelo

```text
FileNotFoundError: modelo_final.pkl
```

### Solución

Verificar:

```text
model/modelo_final.pkl
```

---

## Problema: No se encuentra el scaler

```text
FileNotFoundError: scaler_final.pkl
```

### Solución

Verificar:

```text
model/scaler_final.pkl
```

---

## Problema: Error 404

La URL utilizada no corresponde a ninguno de los endpoints disponibles.

Verificar:

```text
/
/health
/patient/<id>
/survival-info
/predict
```

---

## Problema: Error 405

Se está utilizando un método HTTP incorrecto.

Incorrecto:

```http
GET /predict
```

Correcto:

```http
POST /predict
```

---

## Problema: Render tarda en responder

Los servicios gratuitos de Render entran en suspensión tras periodos de inactividad.

Esperar unos segundos para que el servicio vuelva a activarse.

---

# Trabajo con Git

Durante el desarrollo del proyecto se han utilizado buenas prácticas de control de versiones:

- Inicialización del repositorio Git.
- Uso de ramas de desarrollo.
- Commits descriptivos.
- Integración mediante Pull Requests.
- Sincronización con GitHub.
- Gestión de versiones del código fuente.

---

# Checklist previo al despliegue

## Código

- [ ] app.py validado
- [ ] requirements.txt actualizado
- [ ] Procfile creado
- [ ] runtime.txt creado

## Modelo

- [ ] modelo_final.pkl incluido
- [ ] scaler_final.pkl incluido

## API

- [ ] /health funciona
- [ ] /predict funciona
- [ ] Respuesta JSON correcta

## GitHub

- [ ] Repositorio actualizado
- [ ] Commits realizados
- [ ] Push realizado

## Render

- [ ] Build completado
- [ ] Servicio activo
- [ ] URL pública accesible

---

# Futuras mejoras

- Desarrollo de interfaz web para usuarios clínicos.
- Dashboard interactivo mediante Streamlit.
- Registro histórico de predicciones.
- Integración con bases de datos.
- Monitorización del rendimiento de la API.
- Contenerización mediante Docker.

---

# Licencia

Proyecto desarrollado con fines académicos para el Bootcamp de Data Science e Inteligencia Artificial de The Bridge.