# MANUAL DE INSTALACIÓN Y DESPLIEGUE
## Breast Cancer Survival Prediction API

**Autora:** Beatriz Granda

**Bootcamp:** Data Science e Inteligencia Artificial - The Bridge

**Proyecto:** Productivización de un modelo de Machine Learning mediante Flask y Render

---

# 1. Introducción

Este documento describe de forma detallada todos los pasos necesarios para instalar, ejecutar, probar y desplegar una API REST desarrollada con Flask que integra un modelo de Machine Learning para la predicción de supervivencia en pacientes con cáncer de mama.

La API recibe información clínica y demográfica de un paciente, aplica las mismas transformaciones utilizadas durante el entrenamiento y devuelve una predicción junto con la probabilidad asociada.

---

# 2. Requisitos previos

Antes de comenzar, verificar que el equipo dispone de:

## Software necesario

- Python 3.11 o superior
- Git
- GitHub
- Navegador web
- Cuenta gratuita en Render
- Postman (opcional pero recomendado)

## Verificación de Python

Abrir una terminal y ejecutar:

```bash
python --version
```

Resultado esperado:

```text
Python 3.11.x
```

Si Python no está instalado, descargarlo desde:

https://www.python.org/downloads/

Durante la instalación marcar la opción:

```text
Add Python to PATH
```

---

# 3. Descarga del proyecto

## Clonar el repositorio

Abrir una terminal y ejecutar:

```bash
git clone https://github.com/TU_USUARIO/breast-cancer-survival-api.git
```

Acceder al directorio:

```bash
cd breast-cancer-survival-api
```

---

# 4. Estructura del proyecto

Verificar que la estructura descargada sea la siguiente:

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

## Descripción de los archivos

| Archivo | Función |
|----------|----------|
| app.py | Aplicación Flask y endpoints |
| requirements.txt | Dependencias del proyecto |
| Procfile | Configuración de Render |
| runtime.txt | Versión de Python |
| modelo_final.pkl | Modelo Logistic Regression entrenado |
| scaler_final.pkl | Scaler utilizado durante el entrenamiento |

---

# 5. Creación del entorno virtual

Para aislar las dependencias del proyecto se utilizará un entorno virtual.

## Windows

```bash
python -m venv venv
```

## Linux / Mac

```bash
python3 -m venv venv
```

Esto generará una carpeta denominada:

```text
venv
```

---

# 6. Activación del entorno virtual

## Windows

```bash
venv\Scripts\activate
```

Resultado esperado:

```text
(venv)
```

al inicio de la línea de comandos.

## Linux / Mac

```bash
source venv/bin/activate
```

---

# 7. Instalación de dependencias

Instalar todas las librerías necesarias:

```bash
pip install -r requirements.txt
```

Las principales dependencias son:

```text
Flask
gunicorn
pandas
numpy
scikit-learn
joblib
```

Verificar instalación:

```bash
pip list
```

---

# 8. Verificación de los archivos del modelo

Comprobar que existen los archivos:

```text
model/modelo_final.pkl
model/scaler_final.pkl
```

Estos archivos contienen:

- El modelo Logistic Regression entrenado
- El StandardScaler utilizado durante el entrenamiento

La ausencia de cualquiera de estos archivos impedirá que la aplicación se inicie correctamente.

---

# 9. Ejecución local

Desde la raíz del proyecto ejecutar:

```bash
python app.py
```

Si la carga es correcta aparecerá un mensaje similar a:

```text
============================================================
MODELO CARGADO CORRECTAMENTE
============================================================
```

Posteriormente Flask mostrará:

```text
Running on http://127.0.0.1:5000
```

---

# 10. Verificación inicial

## Endpoint principal

Abrir en un navegador:

```text
http://127.0.0.1:5000
```

Respuesta esperada:

```json
{
    "project": "Breast Cancer Survival Prediction API",
    "version": "1.0",
    "status": "running"
}
```

---

## Endpoint Health Check

Abrir:

```text
http://127.0.0.1:5000/health
```

Respuesta esperada:

```json
{
    "status": "ok",
    "model_loaded": true
}
```

Este endpoint confirma:

- Flask funcionando correctamente.
- Modelo cargado correctamente.
- Scaler cargado correctamente.

---

# 11. Prueba mediante Postman

## Crear petición

Método:

```http
POST
```

URL:

```text
http://127.0.0.1:5000/predict
```

Headers:

```text
Content-Type: application/json
```

---

## Body de prueba

Seleccionar:

```text
Body → raw → JSON
```

Introducir:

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

Pulsar:

```text
Send
```

---

## Respuesta esperada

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

# 12. Preparación para el despliegue

Antes del despliegue verificar la existencia de los siguientes archivos.

## Procfile

Contenido:

```text
web: gunicorn app:app
```

## runtime.txt

Contenido:

```text
python-3.11.9
```

## requirements.txt

Debe contener todas las dependencias del proyecto.

---

# 13. Subida a GitHub

## Inicializar repositorio

```bash
git init
```

## Añadir archivos

```bash
git add .
```

## Crear commit inicial

```bash
git commit -m "Initial Flask deployment"
```

## Conectar repositorio remoto

```bash
git remote add origin URL_DEL_REPOSITORIO
```

## Subir proyecto

```bash
git push -u origin main
```

Verificar que todos los archivos se encuentran correctamente en GitHub.

---

# 14. Creación del servicio en Render

Acceder a:

https://render.com

Iniciar sesión mediante GitHub.

---

# 15. Configuración del despliegue

Seleccionar:

```text
New +
```

↓

```text
Web Service
```

↓

```text
Connect Repository
```

Seleccionar el repositorio correspondiente al proyecto.

---

# 16. Parámetros de configuración

## Name

```text
breast-cancer-survival-api
```

## Runtime

```text
Python 3
```

## Build Command

```text
pip install -r requirements.txt
```

## Start Command

```text
gunicorn app:app
```

## Plan

```text
Free
```

---

# 17. Inicio del despliegue

Pulsar:

```text
Create Web Service
```

Render realizará automáticamente:

1. Clonado del repositorio.
2. Instalación de dependencias.
3. Carga del modelo.
4. Inicio de Gunicorn.
5. Publicación de la aplicación.

El proceso suele tardar entre 2 y 5 minutos.

---

# 18. Verificación del despliegue

Render generará una URL similar a:

```text
https://breast-cancer-survival-api.onrender.com
```

Comprobar:

```text
https://breast-cancer-survival-api.onrender.com/health
```

Respuesta esperada:

```json
{
  "status": "ok",
  "model_loaded": true
}
```

---

# 19. Prueba pública de predicción

Crear una petición POST a:

```text
https://breast-cancer-survival-api.onrender.com/predict
```

utilizando el mismo JSON empleado durante las pruebas locales.

Comprobar que la respuesta es válida y que el endpoint devuelve una predicción correcta.

---

# 20. Troubleshooting

## Tabla resumen de errores y soluciones

| Problema | Posible causa | Solución |
|-----------|---------------|-----------|
| Python no reconocido | Python no instalado | Instalar Python y añadir a PATH |
| No module named flask | Dependencias ausentes | Ejecutar pip install -r requirements.txt |
| modelo_final.pkl no encontrado | Archivo ausente | Revisar carpeta model |
| scaler_final.pkl no encontrado | Archivo ausente | Revisar carpeta model |
| Error 404 | Ruta incorrecta | Verificar endpoint |
| Error 405 | Método HTTP incorrecto | Utilizar método correcto |
| Error 500 | Error interno | Revisar logs |
| Build Failed en Render | Dependencias incompatibles | Revisar requirements.txt |
| model_loaded = false | Modelo no cargado | Revisar rutas del modelo |
| Gunicorn no encontrado | Dependencia ausente | Añadir gunicorn a requirements.txt |
| ValueError durante el escalado | Variables incorrectas | Verificar nombres y orden |
| JSON inválido | Formato incorrecto | Corregir estructura del body |

---

## Error: No module named flask

### Solución

```bash
pip install -r requirements.txt
```

---

## Error: modelo_final.pkl no encontrado

Verificar que existe:

```text
model/modelo_final.pkl
```

---

## Error: scaler_final.pkl no encontrado

Verificar que existe:

```text
model/scaler_final.pkl
```

---

## Error 404

Comprobar que se utiliza un endpoint válido:

```text
/
/health
/patient/<id>
/survival-info
/predict
```

---

## Error 405

Método HTTP incorrecto.

Incorrecto:

```http
GET /predict
```

Correcto:

```http
POST /predict
```

---

## Error 500

Revisar la traza devuelta por Flask o los logs de Render para identificar la causa específica.

---

## El servicio Render tarda en responder

Los servicios gratuitos entran en suspensión tras periodos prolongados de inactividad.

Esperar algunos segundos hasta que Render reactive automáticamente el servicio.

---

# 21. Checklist previo al despliegue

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

- [ ] Repositorio sincronizado
- [ ] Commits realizados
- [ ] Push realizado

## Render

- [ ] Build completado
- [ ] Servicio activo
- [ ] URL pública accesible

---

# 22. Conclusiones

La instalación, ejecución y despliegue de la aplicación se han realizado utilizando Flask, GitHub y Render, consiguiendo una API pública capaz de integrar un modelo de Machine Learning entrenado previamente.

La solución permite recibir datos clínicos mediante peticiones HTTP, procesarlos utilizando un modelo de Logistic Regression y devolver predicciones de supervivencia de forma automática a través de un servicio accesible desde cualquier cliente compatible con HTTP.