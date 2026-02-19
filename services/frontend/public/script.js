// const API_BASE_URL = "http://localhost:8080"; // API Gateway

// document.addEventListener("DOMContentLoaded", () => {

//   const form = document.getElementById("predict-form");
//   if (!form) {
//     console.error("predict-form not found");
//     return;
//   }

//   form.addEventListener("submit", async (e) => {
//     e.preventDefault();

//     const payload = {
//       machine_id: document.getElementById("machine_id").value,
//       air_temp_c: parseFloat(document.getElementById("air_temp_c").value),
//       process_temp_c: parseFloat(document.getElementById("process_temp_c").value),
//       rotational_speed_rpm: parseInt(document.getElementById("rotational_speed_rpm").value),
//       torque_nm: parseFloat(document.getElementById("torque_nm").value),
//       tool_wear_min: parseInt(document.getElementById("tool_wear_min").value),
//       type_level: parseInt(document.getElementById("type_level").value)
//     };

//     console.log("Sending payload:", payload);

//     try {
//       const response = await fetch(`${API_BASE_URL}/predict`, {
//         method: "POST",
//         headers: { "Content-Type": "application/json" },
//         body: JSON.stringify(payload)
//       });

//       if (!response.ok) {
//         const errText = await response.text();
//         throw new Error(errText);
//       }

//       const data = await response.json();
//       console.log("Received:", data);

//       document.getElementById("result").style.display = "block";

//       document.getElementById("predictionText").innerText =
//         data.prediction === 1 ? "⚠ Failure Predicted" : "✅ No Failure";

//       document.getElementById("probabilityText").innerText =
//         `Failure Probability: ${(data.failure_probability * 100).toFixed(1)}%`;

//     } catch (err) {
//       alert("Failed to connect to API Gateway");
//       console.error("Error:", err);
//     }
//   });
// });

// const API_BASE_URL = "http://localhost:8080"; // need edit
const API_BASE_URL = "/api";

// ---------------- TAB SWITCHING ----------------
function showTab(tabName) {
  document.querySelectorAll(".tab-content").forEach(tab => {
    tab.classList.remove("active");
  });

  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.classList.remove("active");
  });

  document.getElementById(tabName).classList.add("active");
  event.target.classList.add("active");
}

// ---------------- SINGLE PREDICTION ----------------
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("predict-form");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const payload = {
      machine_id: document.getElementById("machine_id").value,
      air_temp_c: parseFloat(document.getElementById("air_temp_c").value),
      process_temp_c: parseFloat(document.getElementById("process_temp_c").value),
      rotational_speed_rpm: parseInt(document.getElementById("rotational_speed_rpm").value),
      torque_nm: parseFloat(document.getElementById("torque_nm").value),
      tool_wear_min: parseInt(document.getElementById("tool_wear_min").value),
      type_level: parseInt(document.getElementById("type_level").value)
    };

    const response = await fetch(`${API_BASE_URL}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await response.json();

    document.getElementById("result").style.display = "block";
    document.getElementById("predictionText").innerText =
      data.prediction === 1 ? "⚠ Failure Predicted" : "✅ No Failure";

    document.getElementById("probabilityText").innerText =
      `Failure Probability: ${(data.failure_probability * 100).toFixed(1)}%`;
  });
});

// ---------------- CSV UPLOAD ----------------
async function uploadCSV() {
  const fileInput = document.getElementById("csvFile");
  const file = fileInput.files[0];

  if (!file) {
    alert("Please select a CSV file");
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/predict-csv`, {
    method: "POST",
    body: formData
  });

  const result = await response.json();

  document.getElementById("csvResult").style.display = "block";
  document.getElementById("csvOutput").textContent =
    JSON.stringify(result, null, 2);
}
