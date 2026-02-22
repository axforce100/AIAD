<<<<<<< HEAD
const API_BASE_URL = "http://localhost:8080"; // API Gateway

document.addEventListener("DOMContentLoaded", () => {

  const form = document.getElementById("predict-form");
  if (!form) {
    console.error("predict-form not found");
    return;
  }
=======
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
// const API_BASE_URL = "/api";

// // ---------------- TAB SWITCHING ----------------
// function showTab(tabName) {
//   document.querySelectorAll(".tab-content").forEach(tab => {
//     tab.classList.remove("active");
//   });

//   document.querySelectorAll(".tab-btn").forEach(btn => {
//     btn.classList.remove("active");
//   });

//   document.getElementById(tabName).classList.add("active");
//   event.target.classList.add("active");
// }

// // ---------------- SINGLE PREDICTION ----------------
// document.addEventListener("DOMContentLoaded", () => {
//   const form = document.getElementById("predict-form");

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

//     const response = await fetch(`${API_BASE_URL}/predict`, {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify(payload)
//     });

//     const data = await response.json();

//     document.getElementById("result").style.display = "block";
//     document.getElementById("predictionText").innerText =
//       data.prediction === 1 ? "⚠ Failure Predicted" : "✅ No Failure";

//     document.getElementById("probabilityText").innerText =
//       `Failure Probability: ${(data.failure_probability * 100).toFixed(1)}%`;
//   });
// });

// // ---------------- CSV UPLOAD ----------------
// async function uploadCSV() {
//   const fileInput = document.getElementById("csvFile");
//   const file = fileInput.files[0];

//   if (!file) {
//     alert("Please select a CSV file");
//     return;
//   }

//   const formData = new FormData();
//   formData.append("file", file);

//   const response = await fetch(`${API_BASE_URL}/predict-csv`, {
//     method: "POST",
//     body: formData
//   });

//   const result = await response.json();

//   document.getElementById("csvResult").style.display = "block";
//   document.getElementById("csvOutput").textContent =
//     JSON.stringify(result, null, 2);
// }


const API_BASE_URL = "/api";

// ---------------- TAB SWITCHING ----------------
function showTab(tabName, btnEl) {
  document.querySelectorAll(".tab-content").forEach(tab => tab.classList.remove("active"));
  document.querySelectorAll(".tab-btn").forEach(btn => btn.classList.remove("active"));

  const tab = document.getElementById(tabName);
  if (tab) tab.classList.add("active");
  if (btnEl) btnEl.classList.add("active");
}

// ---------------- UI HELPERS ----------------
function setPill(status, text) {
  const pill = document.getElementById("apiStatus");
  if (!pill) return;

  pill.textContent = text;

  pill.style.borderColor = "rgba(255,255,255,.12)";
  pill.style.background = "rgba(255,255,255,.05)";
  pill.style.color = "var(--muted)";

  if (status === "ok") {
    pill.textContent = "● API Connected";
    pill.style.borderColor = "rgba(51,209,122,.35)";
    pill.style.background = "rgba(51,209,122,.10)";
    pill.style.color = "#d7ffe8";
  } else if (status === "bad") {
    pill.textContent = "● API Disconnected";
    pill.style.borderColor = "rgba(255,92,115,.35)";
    pill.style.background = "rgba(255,92,115,.12)";
    pill.style.color = "#ffe2e7";
  } else if (status === "loading") {
    pill.textContent = "● Checking API…";
  }
}

function setLoading(btn, isLoading, loadingText = "Running…") {
  if (!btn) return;
  if (isLoading) {
    btn.dataset.originalText = btn.textContent;
    btn.textContent = loadingText;
    btn.disabled = true;
    btn.style.opacity = "0.85";
    btn.style.cursor = "not-allowed";
  } else {
    btn.textContent = btn.dataset.originalText || btn.textContent;
    btn.disabled = false;
    btn.style.opacity = "1";
    btn.style.cursor = "pointer";
  }
}

function riskFromProbability(p) {
  // p is 0..1
  if (p >= 0.7) return { label: "CRITICAL", cls: "status-critical" };
  if (p >= 0.35) return { label: "WATCH", cls: "status-watch" };
  return { label: "OK", cls: "status-ok" };
}

// ---------------- API HEALTH ----------------
async function checkApiHealth() {
  try {
    setPill("loading");
    const res = await fetch(`${API_BASE_URL}/health`, { method: "GET" });
    if (!res.ok) throw new Error("Health check failed");
    setPill("ok");
  } catch (e) {
    console.error(e);
    setPill("bad");
  }
}

// // ---------------- SINGLE PREDICTION ----------------
// document.addEventListener("DOMContentLoaded", () => {
//   checkApiHealth();

//   const form = document.getElementById("predict-form");
//   const predictBtn = document.getElementById("predictBtn") || form?.querySelector("button[type='submit']");
//   if (!form) return;

//   form.addEventListener("submit", async (e) => {
//     e.preventDefault();

//     const payload = {
//       machine_id: document.getElementById("machine_id").value,
//       air_temp_c: parseFloat(document.getElementById("air_temp_c").value),
//       process_temp_c: parseFloat(document.getElementById("process_temp_c").value),
//       rotational_speed_rpm: parseInt(document.getElementById("rotational_speed_rpm").value, 10),
//       torque_nm: parseFloat(document.getElementById("torque_nm").value),
//       tool_wear_min: parseInt(document.getElementById("tool_wear_min").value, 10),
//       type_level: parseInt(document.getElementById("type_level").value, 10)
//     };

//     try {
//       setLoading(predictBtn, true, "Running…");
//       const response = await fetch(`${API_BASE_URL}/predict`, {
//         method: "POST",
//         headers: { "Content-Type": "application/json" },
//         body: JSON.stringify(payload)
//       });

//       if (!response.ok) {
//         const errText = await response.text();
//         throw new Error(errText || "Prediction request failed");
//       }

//       const data = await response.json();

//       const p = Number(data.failure_probability ?? 0);
//       const risk = riskFromProbability(p);

//       document.getElementById("result").style.display = "block";

//       const predEl = document.getElementById("predictionText");
//       const probEl = document.getElementById("probabilityText");

//       const predText = (Number(data.prediction) === 1) ? "FAILURE PREDICTED" : "NO FAILURE";
//       predEl.textContent = predText;
//       predEl.className = `big ${risk.cls}`;

//       probEl.textContent = `${(p * 100).toFixed(1)}% • ${risk.label}`;
//       probEl.className = `big ${risk.cls}`;

//     } catch (err) {
//       console.error(err);
//       alert("Request failed: " + err.message);
//       setPill("bad");
//     } finally {
//       setLoading(predictBtn, false);
//     }
//   });
// });

// ---------------- SINGLE PREDICTION ----------------
document.addEventListener("DOMContentLoaded", () => {
  checkApiHealth();

  const form = document.getElementById("predict-form");
  const predictBtn = document.getElementById("predictBtn") || form?.querySelector("button[type='submit']");
  if (!form) return;
>>>>>>> upstream/jx_test

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const payload = {
<<<<<<< HEAD
      air_temp_c: parseFloat(document.getElementById("air_temp_c").value),
      process_temp_c: parseFloat(document.getElementById("process_temp_c").value),
      rotational_speed_rpm: parseInt(document.getElementById("rotational_speed_rpm").value),
      torque_nm: parseFloat(document.getElementById("torque_nm").value),
      tool_wear_min: parseInt(document.getElementById("tool_wear_min").value),
      type_level: parseInt(document.getElementById("type_level").value)
    };

    console.log("Sending payload:", payload);

    try {
=======
      machine_id: document.getElementById("machine_id").value,
      air_temp_c: parseFloat(document.getElementById("air_temp_c").value),
      process_temp_c: parseFloat(document.getElementById("process_temp_c").value),
      rotational_speed_rpm: parseInt(document.getElementById("rotational_speed_rpm").value, 10),
      torque_nm: parseFloat(document.getElementById("torque_nm").value),
      tool_wear_min: parseInt(document.getElementById("tool_wear_min").value, 10),
      type_level: parseInt(document.getElementById("type_level").value, 10)
    };

    try {
      setLoading(predictBtn, true, "Running…");
>>>>>>> upstream/jx_test
      const response = await fetch(`${API_BASE_URL}/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      if (!response.ok) {
        const errText = await response.text();
<<<<<<< HEAD
        throw new Error(errText);
      }

      const data = await response.json();
      console.log("Received:", data);

      document.getElementById("result").style.display = "block";

      document.getElementById("predictionText").innerText =
        data.prediction === 1 ? "⚠ Failure Predicted" : "✅ No Failure";

      document.getElementById("probabilityText").innerText =
        `Failure Probability: ${(data.failure_probability * 100).toFixed(1)}%`;

    } catch (err) {
      alert("Failed to connect to API Gateway");
      console.error("Error:", err);
    }
  });
});
=======
        throw new Error(errText || "Prediction request failed");
      }

      const data = await response.json();

      const p = Number(data.failure_probability ?? 0);
      const risk = riskFromProbability(p);

      document.getElementById("result").style.display = "block";

      const predEl = document.getElementById("predictionText");
      const probEl = document.getElementById("probabilityText");

      const predText = (Number(data.prediction) === 1) ? "FAILURE PREDICTED" : "NO FAILURE";
      predEl.textContent = predText;
      predEl.className = `big ${risk.cls}`;

      probEl.textContent = `${(p * 100).toFixed(1)}% • ${risk.label}`;
      probEl.className = `big ${risk.cls}`;

    } catch (err) {
      console.error(err);
      alert("Request failed: " + err.message);
      setPill("bad");
    } finally {
      setLoading(predictBtn, false);
    }
  });

  // ================= CSV FILE NAME DISPLAY =================
  const fileInput = document.getElementById("csvFile");
  const fileNameBox = document.getElementById("selectedFile");

  if (fileInput && fileNameBox) {
    fileInput.addEventListener("change", function () {
      if (this.files.length > 0) {
        fileNameBox.textContent = "Selected: " + this.files[0].name;
        fileNameBox.style.color = "#33d17a";
      } else {
        fileNameBox.textContent = "No file selected";
        fileNameBox.style.color = "var(--muted)";
      }
    });
  }

});

// ---------------- CSV UPLOAD ----------------
async function uploadCSV() {
  const fileInput = document.getElementById("csvFile");
  const file = fileInput?.files?.[0];

  if (!file) {
    alert("Please select a CSV file");
    return;
  }

  // const csvBtn = document.querySelector("#csv button") || null;
  const csvBtn = document.getElementById("csvBtn");
  try {
    setLoading(csvBtn, true, "Uploading…");

    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch(`${API_BASE_URL}/predict-csv`, {
      method: "POST",
      body: formData
    });

    if (!response.ok) {
      const errText = await response.text();
      throw new Error(errText || "CSV prediction failed");
    }

    const result = await response.json();

    document.getElementById("csvResult").style.display = "block";
    // document.getElementById("csvOutput").textContent = JSON.stringify(result, null, 2);
    const tableBody = document.getElementById("csvTableBody");
    tableBody.innerHTML = "";

    const records = result.results || [];

    records.forEach(item => {
      const p = Number(item.failure_probability || 0);
      const percent = (p * 100).toFixed(1);

      let status = "OK";
      let statusClass = "status-ok";

      if (p >= 0.7) {
        status = "CRITICAL";
        statusClass = "status-critical";
      } else if (p >= 0.35) {
        status = "WATCH";
        statusClass = "status-watch";
      }

      const predictionText = item.prediction === 1 ? "FAILURE" : "NO FAILURE";

      const row = `
        <tr>
          <td>${item.machine_id}</td>
          <td>${predictionText}</td>
          <td>${percent}%</td>
          <td class="${statusClass}">${status}</td>
        </tr>
      `;

      tableBody.innerHTML += row;
    });

  } catch (err) {
    console.error(err);
    alert("CSV upload failed: " + err.message);
    setPill("bad");
  } finally {
    setLoading(csvBtn, false);
  }
}
>>>>>>> upstream/jx_test
