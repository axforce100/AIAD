const API = "/api";

let failChart;       // for failures-by-machine (optional)
let predCountChart;  // for predictions count per machine

// ---------- API status pill ----------
function setPill(status) {
  const pill = document.getElementById("apiStatus");
  if (!pill) return;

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
  } else {
    pill.textContent = "● Checking API…";
    pill.style.borderColor = "rgba(255,255,255,.12)";
    pill.style.background = "rgba(255,255,255,.05)";
    pill.style.color = "var(--muted)";
  }
}

async function checkApiHealth() {
  try {
    setPill("loading");
    const res = await fetch(`${API}/health`);
    if (!res.ok) throw new Error();
    setPill("ok");
  } catch {
    setPill("bad");
  }
}

// ---------- fetch ----------
async function loadRecords() {
  const res = await fetch(`${API}/records`);
  if (!res.ok) throw new Error(`Failed to load records (${res.status})`);
  return await res.json();
}

// ---------- helpers ----------
function formatPct(p) {
  if (p == null || Number.isNaN(Number(p))) return "";
  return `${(Number(p) * 100).toFixed(1)}%`;
}

function formatTs(x) {
  // If your backend already returns a nice string, keep it.
  if (!x) return "";
  try {
    const d = new Date(x);
    if (Number.isNaN(d.getTime())) return String(x);
    return d.toLocaleString();
  } catch {
    return String(x);
  }
}

// Convert probability to risk buckets (to match your screenshot idea)
function riskBucket(prob) {
  const p = Number(prob ?? 0);
  if (p >= 0.7) return "HIGH";
  if (p >= 0.35) return "MEDIUM";
  return "LOW";
}

function statusFromRisk(risk) {
  if (risk === "HIGH") return "CRITICAL";
  if (risk === "MEDIUM") return "WATCH";
  return "NORMAL";
}

// ---------- OVERVIEW KPIs ----------
function renderOverviewKPIs(records) {
  const total = records.length;

  const machines = new Set(records.map(r => r.machine_id).filter(Boolean));
  const totalMachines = machines.size;

  // Count risk buckets based on failure_probability
  let high = 0, med = 0, low = 0;
  for (const r of records) {
    const risk = riskBucket(r.failure_probability);
    if (risk === "HIGH") high++;
    else if (risk === "MEDIUM") med++;
    else low++;
  }

  const last = records[0]?.created_at || records[0]?.timestamp || records[0]?.ts || "";

  // IDs exist in the new HTML
  const elHigh = document.getElementById("kpiHighRisk");
  const elMed  = document.getElementById("kpiMedRisk");
  const elLow  = document.getElementById("kpiLowRisk");
  const elMach = document.getElementById("kpiMachines");
  const elTot  = document.getElementById("kpiTotal");
  const elUpd  = document.getElementById("kpiUpdated");

  if (elHigh) elHigh.textContent = high;
  if (elMed)  elMed.textContent  = med;
  if (elLow)  elLow.textContent  = low;
  if (elMach) elMach.textContent = totalMachines;
  if (elTot)  elTot.textContent  = total;
  if (elUpd)  elUpd.textContent  = last ? formatTs(last) : formatTs(new Date());
}

// ---------- Latest per machine table ----------
function renderLatestPerMachine(records) {
  const byMachine = new Map();
  for (const r of records) {
    const m = r.machine_id ?? "Unknown";
    // records are already latest-first; take first we see
    if (!byMachine.has(m)) byMachine.set(m, r);
  }

  const rows = Array.from(byMachine.entries()).map(([m, r]) => {
    const risk = riskBucket(r.failure_probability);
    const status = statusFromRisk(risk);
    const pred = Number(r.prediction) === 1 ? "Failure" : "No Failure";
    const conf = formatPct(r.failure_probability);
    const ts = formatTs(r.created_at || r.timestamp || r.ts || "");

    return `
      <tr>
        <td>${m}</td>
        <td><span class="${status === "CRITICAL" ? "status-critical" : status === "WATCH" ? "status-watch" : "status-ok"}">${status}</span></td>
        <td>${risk}</td>
        <td>${pred}</td>
        <td>${conf}</td>
        <td>${ts}</td>
      </tr>
    `;
  }).join("");

  const tbody = document.getElementById("latestPerMachineRows");
  if (tbody) tbody.innerHTML = rows;

  const status = document.getElementById("overviewStatus");
  if (status) status.textContent = `Status: OK (${byMachine.size} machines)`;
}

// ---------- Chart: Predictions count per machine ----------
function renderPredCountChart(records) {
  const counts = {};
  for (const r of records) {
    const m = r.machine_id ?? "Unknown";
    counts[m] = (counts[m] || 0) + 1;
  }

  const labels = Object.keys(counts);
  const data = labels.map(k => counts[k]);

  const ctx = document.getElementById("predCountByMachine");
  if (!ctx) return;

  if (predCountChart) predCountChart.destroy();

  predCountChart = new Chart(ctx, {
    type: "bar",
    data: {
      labels,
      datasets: [{ label: "Predictions", data }]
    },
    options: {
      responsive: true,
      plugins: { legend: { display: false } }
    }
  });
}

// ---------- HISTORY summary cards ----------
function renderHistorySummary(records) {
  const total = records.length;
  const fail = records.filter(r => Number(r.prediction) === 1).length;

  const counts = {};
  for (const r of records) {
    const m = r.machine_id ?? "Unknown";
    counts[m] = (counts[m] || 0) + 1;
  }
  let mostMachine = "—";
  let mostCount = 0;
  for (const [m, c] of Object.entries(counts)) {
    if (c > mostCount) { mostCount = c; mostMachine = m; }
  }

  const elT = document.getElementById("histTotal");
  const elF = document.getElementById("histFail");
  const elM = document.getElementById("histMostActive");

  if (elT) elT.textContent = total;
  if (elF) elF.textContent = fail;
  if (elM) elM.textContent = mostMachine === "—" ? "—" : `${mostMachine} (${mostCount})`;
}

// ---------- HISTORY table + filter ----------
let ALL_RECORDS = [];

function populateFilter(records) {
  const sel = document.getElementById("machineFilter");
  if (!sel) return;

  const machines = Array.from(new Set(records.map(r => r.machine_id).filter(Boolean))).sort();

  sel.innerHTML = `<option value="ALL">All Machines</option>` +
    machines.map(m => `<option value="${m}">${m}</option>`).join("");

  sel.onchange = () => renderHistoryTable();
}

function clearFilter() {
  const sel = document.getElementById("machineFilter");
  if (sel) sel.value = "ALL";
  renderHistoryTable();
}
window.clearFilter = clearFilter;

function renderHistoryTable() {
  const sel = document.getElementById("machineFilter");
  const filter = sel?.value || "ALL";

  const filtered = (filter === "ALL")
    ? ALL_RECORDS
    : ALL_RECORDS.filter(r => r.machine_id === filter);

  const rows = filtered.map((r, idx) => {
    const risk = riskBucket(r.failure_probability);
    const status = statusFromRisk(risk);
    const pred = Number(r.prediction) === 1 ? "Failure" : "No Failure";
    const conf = formatPct(r.failure_probability);
    const ts = formatTs(r.created_at || r.timestamp || r.ts || "");

    return `
      <tr>
        <td>${idx + 1}</td>
        <td>${r.machine_id ?? ""}</td>
        <td>${risk}</td>
        <td>${pred}</td>
        <td>${conf}</td>
        <td>${ts}</td>
      </tr>
    `;
  }).join("");

  const tbody = document.getElementById("historyRows");
  if (tbody) tbody.innerHTML = rows;

  const status = document.getElementById("historyStatus");
  if (status) status.textContent = `Status: OK (${filtered.length} records)`;
}

// ---------- legacy functions (kept compatible) ----------
function renderKPIs(records) {
  // original KPI blocks in your old HTML
  const total = records.length;
  const fail = records.filter(r => Number(r.prediction) === 1).length;
  const rate = total ? (fail / total) : 0;

  const elTotal = document.getElementById("kpiTotal");
  const elFail = document.getElementById("kpiFail");
  const elRate = document.getElementById("kpiRate");

  if (elTotal) elTotal.innerText = total;
  if (elFail) elFail.innerText = fail;
  if (elRate) elRate.innerText = `${(rate * 100).toFixed(1)}%`;
}

// optional: if you still keep "failByMachine" canvas anywhere
function renderFailByMachineChart(records) {
  const counts = {};
  for (const r of records) {
    if (Number(r.prediction) !== 1) continue;
    const k = r.machine_id ?? "Unknown";
    counts[k] = (counts[k] || 0) + 1;
  }

  const labels = Object.keys(counts);
  const data = labels.map(l => counts[l]);

  const ctx = document.getElementById("failByMachine");
  if (!ctx) return;

  if (failChart) failChart.destroy();

  failChart = new Chart(ctx, {
    type: "bar",
    data: { labels, datasets: [{ label: "Failure Count", data }] },
    options: {
      responsive: true,
      plugins: { legend: { display: false } }
    }
  });
}

// ---------- refresh ----------
async function refreshAll() {
  await checkApiHealth();
  const records = await loadRecords();

  ALL_RECORDS = records;

  // Overview
  renderOverviewKPIs(records);
  renderLatestPerMachine(records);
  renderPredCountChart(records);

  // History
  renderHistorySummary(records);
  populateFilter(records);
  renderHistoryTable();

  // Backwards compatibility (won't hurt)
  renderKPIs(records);
  renderFailByMachineChart(records);
}
window.refreshAll = refreshAll;

// ---------- init ----------
(async function init() {
  try {
    await refreshAll();
  } catch (e) {
    console.error(e);
    alert(e.message);
    setPill("bad");
  }
})();