"""
========================================================
Breast Cancer Survival Prediction API
Ejemplos de peticiones y respuestas
Bootcamp Data Science e IA - The Bridge
========================================================
"""

import requests
import json

# =====================================================
# CONFIGURACIÓN
# =====================================================

BASE_URL = "http://127.0.0.1:5000"

# Para probar Render sustituir por:
# BASE_URL = "https://tu-api.onrender.com"

# =====================================================
# FUNCIÓN AUXILIAR
# =====================================================

def print_response(title, response):

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    print(f"STATUS CODE: {response.status_code}")

    try:
        print(json.dumps(
            response.json(),
            indent=4,
            ensure_ascii=False
        ))
    except:
        print(response.text)


# =====================================================
# HOME
# =====================================================

response = requests.get(
    f"{BASE_URL}/"
)

print_response(
    "GET /",
    response
)

# =====================================================
# HEALTH CHECK
# =====================================================

response = requests.get(
    f"{BASE_URL}/health"
)

print_response(
    "GET /health",
    response
)

# =====================================================
# PATH PARAMETER
# =====================================================

response = requests.get(
    f"{BASE_URL}/patient/25"
)

print_response(
    "GET /patient/25",
    response
)

# =====================================================
# QUERY PARAMETER
# =====================================================

response = requests.get(
    f"{BASE_URL}/survival-info",
    params={
        "age": 55
    }
)

print_response(
    "GET /survival-info?age=55",
    response
)

# =====================================================
# PREDICCIÓN
# =====================================================

sample_patient = {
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

response = requests.post(
    f"{BASE_URL}/predict",
    json=sample_patient
)

print_response(
    "POST /predict",
    response
)

# =====================================================
# ERROR CONTROLADO
# =====================================================

invalid_patient = {
    "Age": 50
}

response = requests.post(
    f"{BASE_URL}/predict",
    json=invalid_patient
)

print_response(
    "POST /predict (ERROR TEST)",
    response
)

print("\n")
print("=" * 70)
print("Todas las pruebas han finalizado correctamente.")
print("=" * 70)