from flask import Flask, request, jsonify
import pandas as pd
import joblib
import os
import traceback

# =====================================================
# CONFIGURACIÓN
# =====================================================

app = Flask(__name__)

# =====================================================
# RUTAS DE MODELO Y SCALER
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "modelo_final.pkl"
)

SCALER_PATH = os.path.join(
    BASE_DIR,
    "model",
    "scaler_final.pkl"
)

# =====================================================
# CARGA DE MODELO
# =====================================================

try:
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    MODEL_LOADED = True

    print("=" * 60)
    print("MODELO CARGADO CORRECTAMENTE")
    print(f"Modelo: {MODEL_PATH}")
    print(f"Scaler: {SCALER_PATH}")
    print("=" * 60)

except Exception as e:

    MODEL_LOADED = False

    print("=" * 60)
    print("ERROR AL CARGAR MODELO")
    print(str(e))
    print("=" * 60)

# =====================================================
# FEATURES DEL MODELO
# =====================================================

FEATURES = [
    'Age',
    'T Stage',
    'N Stage',
    '6th Stage',
    'Grade',
    'A Stage',
    'Tumor Size',
    'Estrogen Status',
    'Progesterone Status',
    'Regional Node Examined',
    'Regional Node Positive',
    'Race_Other',
    'Race_White',
    'Marital Status_Married',
    'Marital Status_Separated',
    'Marital Status_Single',
    'Marital Status_Widowed'
]

# =====================================================
# HOME
# =====================================================

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "project": "Breast Cancer Survival Prediction API",
        "version": "1.0",
        "status": "running"
    })

# =====================================================
# HEALTH CHECK
# =====================================================

@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "ok",
        "model_loaded": MODEL_LOADED
    })

# =====================================================
# ENDPOINT CON PATH PARAMS
# =====================================================

@app.route("/patient/<int:patient_id>", methods=["GET"])
def patient(patient_id):

    return jsonify({
        "patient_id": patient_id,
        "message": f"Consulta del paciente {patient_id}"
    })

# =====================================================
# ENDPOINT CON QUERY PARAMS
# =====================================================

@app.route("/survival-info", methods=["GET"])
def survival_info():

    age = request.args.get("age")

    if age is None:

        return jsonify({
            "error": "Debe proporcionar el parámetro age"
        }), 400

    return jsonify({
        "age": int(age),
        "message": "Consulta recibida correctamente"
    })

# =====================================================
# PREDICCIÓN
# =====================================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        if not MODEL_LOADED:

            return jsonify({
                "error": "Modelo no cargado"
            }), 500

        if not request.is_json:

            return jsonify({
                "error": "La petición debe enviarse en formato JSON"
            }), 400

        data = request.get_json()

        missing_features = [
            feature
            for feature in FEATURES
            if feature not in data
        ]

        if missing_features:

            return jsonify({
                "error": "Faltan variables obligatorias",
                "missing_features": missing_features
            }), 400

        input_df = pd.DataFrame(
            [[data[feature] for feature in FEATURES]],
            columns=FEATURES
        )

        input_scaled = scaler.transform(input_df)

        prediction = model.predict(input_scaled)[0]

        probabilities = model.predict_proba(input_scaled)[0]

        confidence = round(
            max(probabilities) * 100,
            2
        )

        probability_class_0 = round(
            probabilities[0] * 100,
            2
        )

        probability_class_1 = round(
            probabilities[1] * 100,
            2
        )

        result = "Supervivencia" if prediction == 1 else "No Supervivencia"

        return jsonify({
            "prediction_class": int(prediction),
            "prediction": result,
            "confidence_percent": confidence,
            "probability_class_0": probability_class_0,
            "probability_class_1": probability_class_1
        })

    except Exception as e:

        return jsonify({
            "error": str(e),
            "trace": traceback.format_exc()
        }), 500

# =====================================================
# MANEJO DE ERRORES
# =====================================================

@app.errorhandler(404)
def not_found(error):

    return jsonify({
        "error": "Endpoint no encontrado"
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):

    return jsonify({
        "error": "Método HTTP no permitido"
    }), 405

# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=True
    )