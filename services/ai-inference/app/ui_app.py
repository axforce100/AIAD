import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="Predictive Maintenance UI",
    layout="centered"
)

st.title("🛠 Predictive Maintenance Dashboard")
st.write(
    "This interface allows users to input machine sensor readings "
    "and obtain real-time failure predictions from the AI model."
)

st.divider()

# -----------------------------
# Input Form
# -----------------------------
with st.form("prediction_form"):
    air_temp_c = st.number_input(
        "Air Temperature (°C)", value=25.0
    )
    process_temp_c = st.number_input(
        "Process Temperature (°C)", value=35.0
    )
    rotational_speed_rpm = st.number_input(
        "Rotational Speed (RPM)", value=1500
    )
    torque_nm = st.number_input(
        "Torque (Nm)", value=40.0
    )
    tool_wear_min = st.number_input(
        "Tool Wear (minutes)", value=120
    )
    type_level = st.selectbox(
        "Machine Type Level", [0, 1, 2]
    )

    submit = st.form_submit_button("🔍 Run Prediction")

# -----------------------------
# Call API & Display Results
# -----------------------------
if submit:
    payload = {
        "air_temp_c": air_temp_c,
        "process_temp_c": process_temp_c,
        "rotational_speed_rpm": rotational_speed_rpm,
        "torque_nm": torque_nm,
        "tool_wear_min": tool_wear_min,
        "type_level": type_level,
    }

    try:
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()
        result = response.json()

        prediction = result["prediction"]
        label = result["label"]
        probability = result["failure_probability"]

        st.divider()
        st.subheader("📊 Prediction Result")

        # Visual feedback
        if prediction == 1:
            st.error(f"⚠️ {label}")
        else:
            st.success(f"✅ {label}")

        st.metric(
            label="Failure Probability",
            value=f"{probability * 100:.2f}%"
        )

        st.progress(min(probability, 1.0))

    except Exception as e:
        st.error("❌ Unable to connect to the prediction API.")
        st.code(str(e))
