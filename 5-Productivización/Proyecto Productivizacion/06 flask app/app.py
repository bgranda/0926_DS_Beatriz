from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib

# =====================================================
# APP
# =====================================================

app = Flask(__name__)

# =====================================================
# CARGA DE MODELO Y SCALER
# =====================================================

modelo = joblib.load("model/modelo_final.pkl")
scaler = joblib.load("model/scaler_final.pkl")

# =====================================================
# COLUMNAS DEL MODELO
# =====================================================

MODEL_COLUMNS = [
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
# VALIDACIONES
# =====================================================

def validate_data(data):

    errors = []

    try:

        if not 30 <= int(data["Age"]) <= 69:
            errors.append("Age must be between 30 and 69")

        if not 1 <= float(data["Tumor Size"]) <= 140:
            errors.append(
                "Tumor Size must be between 1 and 140"
            )

        if not 1 <= int(data["Grade"]) <= 4:
            errors.append(
                "Grade must be between 1 and 4"
            )

        if not 1 <= int(data["T Stage"]) <= 4:
            errors.append(
                "T Stage must be between 1 and 4"
            )

        if not 1 <= int(data["N Stage"]) <= 3:
            errors.append(
                "N Stage must be between 1 and 3"
            )

        if not 1 <= float(
            data["Regional Node Positive"]
        ) <= 46:
            errors.append(
                "Regional Node Positive must be between 1 and 46"
            )

    except Exception:

        errors.append(
            "Invalid input format"
        )

    return errors

# =====================================================
# HOME
# =====================================================

@app.route("/")
def home():
    return render_template("index.html")

# =====================================================
# HEALTH CHECK
# =====================================================

@app.route("/health")
def health():

    return jsonify({
        "status": "ok",
        "model": "Logistic Regression"
    })

# =====================================================
# API JSON
# =====================================================

@app.route("/api/predict", methods=["POST"])
def api_predict():

    try:

        payload = request.get_json()

        errors = validate_data(payload)

        if errors:

            return jsonify({
                "success": False,
                "errors": errors
            }), 400

        df = pd.DataFrame([payload])

        df = df[MODEL_COLUMNS]

        df_scaled = scaler.transform(df)

        prediction = int(
            modelo.predict(df_scaled)[0]
        )

        probability = float(
            modelo.predict_proba(df_scaled)[0][1]
        )

        risk = "Low"

        if probability < 0.70:
            risk = "Medium"

        if probability < 0.40:
            risk = "High"

        return jsonify({

            "success": True,

            "prediction":
                "Alive" if prediction == 1
                else "Dead",

            "survival_probability":
                round(probability, 4),

            "risk_level":
                risk

        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# =====================================================
# WEB APP
# =====================================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        race = request.form["race"]

        race_other = 1 if race == "Other" else 0
        race_white = 1 if race == "White" else 0

        datos = pd.DataFrame([{

            "Age":
                int(request.form["age"]),

            "T Stage":
                int(request.form["t_stage"]),

            "N Stage":
                int(request.form["n_stage"]),

            "6th Stage":
                int(request.form["sixth_stage"]),

            "Grade":
                int(request.form["grade"]),

            "A Stage":
                int(request.form["a_stage"]),

            "Tumor Size":
                float(request.form["tumor_size"]),

            "Estrogen Status":
                int(request.form["estrogen_status"]),

            "Progesterone Status":
                int(request.form["progesterone_status"]),

            "Regional Node Examined":
                float(
                    request.form[
                        "regional_node_examined"
                    ]
                ),

            "Regional Node Positive":
                float(
                    request.form[
                        "regional_node_positive"
                    ]
                ),

            "Race_Other":
                race_other,

            "Race_White":
                race_white,

            # Ocultas al usuario

            "Marital Status_Married": 0,
            "Marital Status_Separated": 0,
            "Marital Status_Single": 0,
            "Marital Status_Widowed": 0

        }])

        datos = datos[MODEL_COLUMNS]

        errors = validate_data(
            datos.iloc[0].to_dict()
        )

        if errors:

            return render_template(
                "index.html",
                error=" | ".join(errors)
            )

        datos_scaled = scaler.transform(
            datos
        )

        prediction = int(
            modelo.predict(
                datos_scaled
            )[0]
        )

        probability = float(
            modelo.predict_proba(
                datos_scaled
            )[0][1]
        )

        if probability >= 0.70:

            risk = "Low"

        elif probability >= 0.40:

            risk = "Medium"

        else:

            risk = "High"

        return render_template(
            "index.html",
            prediction=(
                "Alive"
                if prediction == 1
                else "Dead"
            ),
            probability=f"{probability:.1%}",
            risk=risk
        )

    except Exception as e:

        return render_template(
            "index.html",
            error=str(e)
        )

# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )