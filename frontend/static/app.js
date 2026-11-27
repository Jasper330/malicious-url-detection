// Tab Switching
function switchTab(tabId) {
  document.querySelectorAll(".tab-btn").forEach(btn => btn.classList.remove("active"));
  document.querySelectorAll(".tab-content").forEach(content => content.classList.remove("active"));

  event.currentTarget.classList.add("active");
  const target = document.getElementById(`tab-${tabId}`);
  if (target) {
    target.classList.add("active");
  }
}

// Quick Sample Selector
function setSample(url) {
  const input = document.getElementById("url-input");
  input.value = url;
  scanUrl();
}

// Single URL Scanner
async function scanUrl() {
  const urlInput = document.getElementById("url-input");
  const url = urlInput.value.trim();

  if (!url) {
    alert("Please enter a URL to scan.");
    return;
  }

  const loading = document.getElementById("scanner-loading");
  const resultBox = document.getElementById("scan-result");
  const btnScan = document.getElementById("btn-scan");

  loading.style.display = "block";
  resultBox.style.display = "none";
  btnScan.disabled = true;

  try {
    const res = await fetch("/api/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: url })
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || "Scan failed");
    }

    const data = await res.json();
    displayResult(data);
  } catch (err) {
    alert("Error scanning URL: " + err.message);
  } finally {
    loading.style.display = "none";
    btnScan.disabled = false;
  }
}

function displayResult(data) {
  const resultBox = document.getElementById("scan-result");
  const verdictBadge = document.getElementById("verdict-badge");
  const riskBadge = document.getElementById("risk-badge");
  const confVal = document.getElementById("conf-val");
  const confFill = document.getElementById("conf-bar-fill");

  const isMal = data.is_malicious;

  verdictBadge.textContent = data.prediction.toUpperCase();
  verdictBadge.style.backgroundColor = isMal ? "#ef4444" : "#10b981";
  verdictBadge.style.color = "#ffffff";

  riskBadge.textContent = data.risk_level;
  riskBadge.style.borderColor = data.badge_color;
  riskBadge.style.color = data.badge_color;

  confVal.textContent = `${data.confidence_percentage}%`;
  confFill.style.width = `${data.confidence_percentage}%`;
  confFill.style.backgroundColor = isMal ? "#ef4444" : "#10b981";

  // Heuristics
  const h = data.heuristics || {};
  document.getElementById("res-length").textContent = `${h.length || 0} chars`;
  document.getElementById("res-entropy").textContent = `${h.entropy || 0.0}`;
  document.getElementById("res-ip").textContent = h.has_ip ? "Yes (High Risk)" : "No";
  document.getElementById("res-ip").style.color = h.has_ip ? "#ef4444" : "#f1f5f9";
  document.getElementById("res-tokens").textContent = `${data.encoded_tokens_count || 0} tokens`;

  document.getElementById("res-explanation").textContent = data.explanation;
  document.getElementById("res-limitations").textContent = data.limitations;

  resultBox.style.display = "block";
}

// Batch CSV Processing
let selectedBatchFile = null;
let currentBatchResults = [];

function handleFileSelect(event) {
  const file = event.target.files[0];
  if (!file) return;

  selectedBatchFile = file;
  document.getElementById("batch-filename").textContent = file.name;
  document.getElementById("batch-file-info").style.display = "flex";
}

async function uploadAndScanBatch() {
  if (!selectedBatchFile) {
    alert("Please select a CSV file first.");
    return;
  }

  const formData = new FormData();
  formData.append("file", selectedBatchFile);

  const loading = document.getElementById("batch-loading");
  const resultsArea = document.getElementById("batch-results-area");
  const btnScan = document.getElementById("btn-batch-scan");

  loading.style.display = "block";
  resultsArea.style.display = "none";
  btnScan.disabled = true;

  try {
    const res = await fetch("/api/batch-scan", {
      method: "POST",
      body: formData
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || "Batch scan failed");
    }

    const data = await res.json();
    currentBatchResults = data.results;

    document.getElementById("batch-total").textContent = data.total_scanned;
    document.getElementById("batch-mal").textContent = data.malicious_count;
    document.getElementById("batch-leg").textContent = data.legitimate_count;

    renderBatchTable(data.results);
    resultsArea.style.display = "block";
  } catch (err) {
    alert("Error processing batch: " + err.message);
  } finally {
    loading.style.display = "none";
    btnScan.disabled = false;
  }
}

function renderBatchTable(results) {
  const tbody = document.getElementById("batch-table-body");
  tbody.innerHTML = "";

  results.slice(0, 100).forEach((item, idx) => {
    const tr = document.createElement("tr");
    const isMal = item.is_malicious;
    const badgeColor = isMal ? "#ef4444" : "#10b981";
    const h = item.heuristics || {};

    tr.innerHTML = `
      <td>${idx + 1}</td>
      <td style="max-width: 400px; word-break: break-all; font-family: monospace; font-size: 0.8rem;">${escapeHtml(item.url)}</td>
      <td><span style="background-color: ${badgeColor}; color: white; padding: 2px 8px; border-radius: 4px; font-weight: bold; font-size: 0.75rem;">${item.prediction}</span></td>
      <td>${item.confidence_percentage}%</td>
      <td style="color: ${item.badge_color}; font-weight: 600;">${item.risk_level}</td>
      <td>${h.entropy || '-'}</td>
    `;
    tbody.appendChild(tr);
  });
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

async function exportBatchCSV() {
  if (!currentBatchResults || currentBatchResults.length === 0) {
    alert("No batch results to export.");
    return;
  }

  try {
    const res = await fetch("/api/batch-export", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ results: currentBatchResults })
    });

    const blob = await res.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "malicious_url_scan_results.csv";
    document.body.appendChild(a);
    a.click();
    a.remove();
  } catch (err) {
    alert("Failed to export CSV: " + err.message);
  }
}

