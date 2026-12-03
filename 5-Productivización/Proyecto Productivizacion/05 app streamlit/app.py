import streamlit as st
import pandas as pd
import joblib

# =====================================================
# CONFIGURACIÓN DE LA PÁGINA
# =====================================================

st.set_page_config(
    page_title="Breast Cancer Survival Predictor",
    page_icon="🎗️",
    layout="centered"
)

# =====================================================
# CARGA DEL MODELO
# =====================================================

modelo = joblib.load(
    "../04 models/pipelines/pipeline_final.pkl"
)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("📊 Información")

    st.markdown("""
    ### 🎗️ Proyecto

    Predicción de supervivencia en pacientes con cáncer de mama mediante Machine Learning.

    ### 🤖 Modelo seleccionado

    Logistic Regression (Hyperparameter Tuned)

    Este modelo fue seleccionado por presentar:

    - Mejor ROC-AUC
    - Mayor capacidad discriminante
    - Mejor detección de pacientes fallecidas
    - Mayor interpretabilidad clínica
    """)

    st.divider()

    st.subheader("📈 Métricas del modelo")

    st.metric("ROC-AUC", "0.768")
    st.metric("Accuracy", "0.735")
    st.metric("Precision", "0.919")
    st.metric("Recall", "0.754")
    st.metric("F1-score", "0.828")

    st.divider()

    st.subheader("🧬 Variables utilizadas")

    st.markdown("""
    - Age
    - Tumor Size
    - T Stage
    - N Stage
    - 6th Stage
    - Grade
    - A Stage
    - Estrogen Status
    - Progesterone Status
    - Regional Node Examined
    - Regional Node Positive
    - Race
    """)

# =====================================================
# TÍTULO
# =====================================================

st.title("🎗️ Breast Cancer Survival Predictor")

st.markdown(
    """
    Introduce las características clínicas de la paciente para
    estimar la probabilidad de supervivencia.
    """
)

# =====================================================
# FORMULARIO
# =====================================================

col1, col2 = st.columns(2)

with col1:

    age = st.slider(
        "Age",
        min_value=30,
        max_value=69,
        value=54
    )

    tumor_size = st.number_input(
        "Tumor Size",
        min_value=1,
        max_value=140,
        value=25
    )

    regional_node_examined = st.number_input(
        "Regional Node Examined",
        min_value=1,
        max_value=61,
        value=14
    )

    regional_node_positive = st.number_input(
        "Regional Node Positive",
        min_value=1,
        max_value=46,
        value=2
    )

    grade = st.selectbox(
        "Grade",
        [1, 2, 3, 4]
    )

with col2:

    t_stage = st.selectbox(
        "T Stage",
        [1, 2, 3, 4]
    )

    n_stage = st.selectbox(
        "N Stage",
        [1, 2, 3]
    )

    sixth_stage = st.selectbox(
        "6th Stage",
        [1, 2, 3, 4, 5]
    )

    a_stage = st.selectbox(
        "A Stage",
        [1, 2]
    )

    race = st.selectbox(
        "Race",
        ["White", "Black", "Other"]
    )

# =====================================================
# VARIABLES HORMONALES
# =====================================================

st.subheader("Hormonal Status")

col3, col4 = st.columns(2)

with col3:

    estrogen_status = st.selectbox(
        "Estrogen Status",
        ["Positive", "Negative"]
    )

with col4:

    progesterone_status = st.selectbox(
        "Progesterone Status",
        ["Positive", "Negative"]
    )

# =====================================================
# CODIFICACIÓN
# =====================================================

estrogen_status = 1 if estrogen_status == "Positive" else 0
progesterone_status = 1 if progesterone_status == "Positive" else 0

race_other = 1 if race == "Other" else 0
race_white = 1 if race == "White" else 0

# =====================================================
# ALERTAS CLÍNICAS
# =====================================================

alertas = []

if grade >= 3:
    alertas.append("Grade elevado")

if n_stage == 3:
    alertas.append("N Stage avanzado")

if t_stage == 4:
    alertas.append("T Stage avanzado")

if estrogen_status == 0:
    alertas.append("Estrogen Status negativo")

if progesterone_status == 0:
    alertas.append("Progesterone Status negativo")

if regional_node_positive > 10:
    alertas.append("Número elevado de ganglios positivos")

if len(alertas) > 0:

    st.warning(
        "⚠️ Factores de riesgo identificados:\n\n- "
        + "\n- ".join(alertas)
    )

# =====================================================
# PREDICCIÓN
# =====================================================

if st.button(
    "🔍 Predict Survival",
    use_container_width=True
):

    datos = pd.DataFrame([{

        "Age": age,
        "T Stage": t_stage,
        "N Stage": n_stage,
        "6th Stage": sixth_stage,
        "Grade": grade,
        "A Stage": a_stage,
        "Tumor Size": tumor_size,
        "Estrogen Status": estrogen_status,
        "Progesterone Status": progesterone_status,
        "Regional Node Examined": regional_node_examined,
        "Regional Node Positive": regional_node_positive,

        "Race_Other": race_other,
        "Race_White": race_white,

        # Variables ocultas al usuario
        "Marital Status_Married": 0,
        "Marital Status_Separated": 0,
        "Marital Status_Single": 0,
        "Marital Status_Widowed": 0
    }])

    pred = modelo.predict(datos)[0]
    prob_alive = modelo.predict_proba(datos)[0][1]

    st.divider()

    st.subheader("Prediction Result")

    if pred == 1:

        st.success(
            "✅ Predicted Status: Alive"
        )

    else:

        st.error(
            "❌ Predicted Status: Dead"
        )

    st.metric(
        "Survival Probability",
        f"{prob_alive:.1%}"
    )

    st.progress(float(prob_alive))

    st.divider()

    st.subheader("Clinical Interpretation")

    if prob_alive >= 0.70:

        st.success(
            "🟢 Profile associated with a high probability of survival."
        )

    elif prob_alive >= 0.40:

        st.warning(
            "🟡 Intermediate-risk profile."
        )

    else:

        st.error(
            "🔴 Profile associated with a lower probability of survival."
        )

    st.write(
        f"Estimated probability of survival: **{prob_alive:.2%}**"
    )

# =====================================================
# DISCLAIMER
# =====================================================

st.divider()

st.caption(
    """
    This application has been developed exclusively for educational and
    Machine Learning demonstration purposes. It must not be used for
    real clinical decision-making.
    """
)