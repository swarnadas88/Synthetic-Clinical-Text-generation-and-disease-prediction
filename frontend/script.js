const BASE_URL = "http://127.0.0.1:5000";

// -----------------------------
// 🎤 VOICE INPUT (Speech → Text)
// -----------------------------
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const recognition = new SpeechRecognition();

recognition.lang = "en-IN";
recognition.continuous = false;

function startVoiceInput() {
    recognition.start();
    alert("🎤 Listening... Speak now");
}

recognition.onresult = function(event) {
    const transcript = event.results[0][0].transcript;
    document.getElementById("inputText").value = transcript;
};

recognition.onerror = function(event) {
    console.error("Voice error:", event.error);
};

// -----------------------------
// 🔊 TEXT TO SPEECH (FIXED)
// -----------------------------
function speakText(text) {
    window.speechSynthesis.cancel(); // stop previous speech

    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-IN";
    speech.rate = 1;
    speech.pitch = 1;

    window.speechSynthesis.speak(speech);
}

// -----------------------------
// GENERATE TEXT
// -----------------------------
function generateText() {
    let input = document.getElementById("inputText").value;

    fetch(BASE_URL + "/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: input })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("generatedText").innerText = data.generated_note;
        speakText(data.generated_note);
    });
}

// -----------------------------
// PREDICT DISEASE
// -----------------------------
function predictDisease() {
    let input = document.getElementById("inputText").value;

    fetch(BASE_URL + "/predict-disease", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: input })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("diseaseResult").innerText = data.predicted_disease;
        speakText("Predicted disease is " + data.predicted_disease);
    });
}

// -----------------------------
// PREDICT OUTCOME
// -----------------------------
function predictOutcome() {
    let input = document.getElementById("inputText").value;

    fetch(BASE_URL + "/predict-outcome", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: input })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("riskResult").innerText = data.risk_level;
        speakText("Risk level is " + data.risk_level);
    });
}

// -----------------------------
// FULL ANALYSIS (🔥 FIXED VOICE)
// -----------------------------
function fullAnalysis() {
    let input = document.getElementById("inputText").value;

    fetch(BASE_URL + "/full-analysis", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: input })
    })
    .then(response => response.json())
    .then(data => {

        document.getElementById("generatedText").innerHTML = data.highlighted_note;
        document.getElementById("diseaseResult").innerText = data.predicted_disease;
        document.getElementById("riskResult").innerText = data.risk_level;

        // -----------------------------
        // BUILD RECOMMENDATION UI
        // -----------------------------
        let recListHTML = "";

        const rec = data.recommendations || {};

        if (rec.disease_recommendations) {
            rec.disease_recommendations.forEach(item => {
                recListHTML += `<li><b>Disease Tip:</b> ${item}</li>`;
            });
        }

        if (rec.risk_recommendations) {
            rec.risk_recommendations.forEach(item => {
                recListHTML += `<li><b>Risk Advice:</b> ${item}</li>`;
            });
        }

        if (rec.advice) {
            recListHTML += `<li><b>Advice:</b> ${rec.advice}</li>`;
        }

        if (rec.tests) {
            rec.tests.forEach(t => {
                recListHTML += `<li><b>Test:</b> ${t}</li>`;
            });
        }

        if (rec.care) {
            rec.care.forEach(c => {
                recListHTML += `<li><b>Care:</b> ${c}</li>`;
            });
        }

        document.getElementById("recommendations").innerHTML = recListHTML;

        loadHistory();
        renderMultiLineTrendChart();

        // -----------------------------
        // 🔊 FIXED FULL VOICE OUTPUT
        // -----------------------------
        let speechText = `
Generated Clinical Note: ${data.highlighted_note?.replace(/<[^>]*>/g, '') || ""}.
Disease: ${data.predicted_disease}.
Risk level: ${data.risk_level}.
`;

        if (rec.disease_recommendations) {
            speechText += " Disease tips: " + rec.disease_recommendations.join(". ") + ".";
        }

        if (rec.risk_recommendations) {
            speechText += " Risk advice: " + rec.risk_recommendations.join(". ") + ".";
        }

        if (rec.advice) {
            speechText += " Advice: " + rec.advice + ".";
        }

        if (rec.tests) {
            speechText += " Tests: " + rec.tests.join(". ") + ".";
        }

        if (rec.care) {
            speechText += " Care: " + rec.care.join(". ") + ".";
        }

        speakText(speechText);
    })
    .catch(error => {
        console.error(error);
        alert("Error occurred");
    });
}

// -----------------------------
// LOAD HISTORY 📜
// -----------------------------
function loadHistory() {
    fetch(BASE_URL + "/get-history")
    .then(res => res.json())
    .then(data => {
        let output = "";

        data.forEach(item => {
            output += `
                <div style="border:1px solid #ccc; padding:10px; margin:10px; border-radius:8px;">
                    <b>Input:</b> ${item.input} <br>
                    <b>Generated:</b> ${item.generated} <br>
                    <b>Disease:</b> ${item.disease} <br>
                    <b>Risk:</b> ${item.risk} <br>
                    <b>Time:</b> ${item.created_at}
                </div>
            `;
        });

        document.getElementById("history").innerHTML = output;
    })
    .catch(err => console.error(err));
}

// -----------------------------
// MULTI-LINE TREND CHART 📊
// -----------------------------
let multiLineChart = null;

async function renderMultiLineTrendChart() {
    try {
        const res = await fetch(BASE_URL + "/get-trend");
        const data = await res.json();
        const ctx = document.getElementById('riskChart').getContext('2d');

        if (multiLineChart) multiLineChart.destroy();

        const datasets = [
            {
                label: 'Risk Level',
                data: data.risk_levels,
                borderColor: 'red',
                backgroundColor: 'transparent',
                tension: 0.4,
                fill: true,
            }
        ];

        for (const [symptom, counts] of Object.entries(data.symptoms || {})) {
            datasets.push({
                label: symptom,
                data: counts,
                borderColor: getRandomColor(),
                backgroundColor: 'transparent',
                tension: 0.4,
                fill: false,
            });
        }

        multiLineChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.dates.map(d => d ? d.split(' ')[0] : ""),
                datasets: datasets
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'top' },
                    title: { display: true, text: 'Risk + Symptom Trend' }
                },
                scales: {
                    y: { beginAtZero: true }
                }
            }
        });

    } catch (err) {
        console.error("Chart error:", err);
    }
}

// -----------------------------
// RANDOM COLOR
// -----------------------------
function getRandomColor() {
    const r = Math.floor(Math.random() * 200);
    const g = Math.floor(Math.random() * 200);
    const b = Math.floor(Math.random() * 200);
    return `rgb(${r},${g},${b})`;
}

// -----------------------------
// ON LOAD
// -----------------------------
window.onload = () => {
    loadHistory();
    renderMultiLineTrendChart();
};