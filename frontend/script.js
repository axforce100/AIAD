// const API_URL = "http://127.0.0.1:8000/predict";

document.addEventListener("DOMContentLoaded", () => {

  const form = document.getElementById("predict-form");
  if (!form) {
    console.error("predict-form not found");
    return;
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const payload = {
      air_temp_c: parseFloat(document.getElementById("air_temp_c").value),
      process_temp_c: parseFloat(document.getElementById("process_temp_c").value),
      rotational_speed_rpm: parseInt(document.getElementById("rotational_speed_rpm").value),
      torque_nm: parseFloat(document.getElementById("torque_nm").value),
      tool_wear_min: parseInt(document.getElementById("tool_wear_min").value),
      type_level: parseInt(document.getElementById("type_level").value)
    };

    console.log("Sending payload:", payload); // 👈 DEBUG

    try {
      const response = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      if (!response.ok) {
        const errText = await response.text();
        throw new Error(errText);
      }

      const data = await response.json();
      console.log("Received:", data); // 👈 DEBUG

      document.getElementById("result").style.display = "block";

      document.getElementById("predictionText").innerText =
        data.prediction === 1 ? "⚠ Failure Predicted" : "✅ No Failure";

      document.getElementById("probabilityText").innerText =
        data.failure_probability !== undefined
          ? `Failure Probability: ${(data.failure_probability * 100).toFixed(1)}%`
          : "";

    } catch (err) {
      alert("Failed to connect to API");
      console.error("Error:", err);
    }
  });
});
