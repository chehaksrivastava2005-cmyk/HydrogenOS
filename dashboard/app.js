async function loadData() {

    const state = await fetch("http://127.0.0.1:8000/state");
    const stateData = await state.json();

    const hydrogen = document.getElementById("hydrogen");
    const health = document.getElementById("health");
    const power = document.getElementById("power");
    const bestCurrent = document.getElementById("bestCurrent");
    const recommended = document.getElementById("recommended");

    if (hydrogen)
        hydrogen.innerText = stateData.hydrogen.toFixed(2);

    if (health)
        health.innerText = stateData.health.toFixed(2);

    if (power)
        power.innerText = stateData.power.toFixed(2);

    const optimize = await fetch(
        "http://127.0.0.1:8000/optimize"
    );

    const optimizeData =
        await optimize.json();

    if (bestCurrent)
        bestCurrent.innerText =
            optimizeData.best_current.toFixed(2);

    const recommend = await fetch(
        "http://127.0.0.1:8000/recommend"
    );

    const recommendData =
        await recommend.json();

    if (recommended)
        recommended.innerText =
            recommendData.recommended_current.toFixed(2);
}

function runAnalysis() {

    alert(
        "Digital Twin Analysis Complete"
    );
}

async function askPlanner() {

    const q =
        document
            .getElementById("plannerInput")
            .value;

    const output =
        document.getElementById(
            "plannerOutput"
        );

    output.innerHTML =
        "<h3>Research Agent</h3><p>Searching papers...</p>";

    try {

        const response =
            await fetch(
                "http://127.0.0.1:8000/research",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                        "application/json"
                    },

                    body: JSON.stringify({
                        question: q
                    })
                }
            );

        const data =
            await response.json();

        output.innerHTML = `

        <h3>Research Agent</h3>

        <p>
        <b>Question:</b>
        ${data.question}
        </p>

        <p>
        <b>Source Paper:</b>
        ${data.paper}
        </p>

        <p>
        <b>Research Summary:</b>
        </p>

        <div style="
        padding:15px;
        border:1px solid #ddd;
        border-radius:10px;
        background:#fafafa;
        ">
        ${data.summary}
        </div>

        `;

    } catch(error) {

        output.innerHTML = `

        <h3>Research Agent</h3>

        <p>
        Failed to contact API
        </p>

        <p>
        ${error}
        </p>

        `;
    }
}

if (document.getElementById("hydrogen")) {

    loadData();

    setInterval(
        loadData,
        3000
    );
}

const paretoCanvas =
document.getElementById(
    "paretoChart"
);

if (paretoCanvas) {

    new Chart(
        paretoCanvas,
        {
            type: "scatter",

            data: {
                datasets: [{
                    label: "Pareto",

                    data: [
                        {x:88,y:4},
                        {x:82,y:8},
                        {x:67,y:12},
                        {x:58,y:21},
                        {x:54,y:23}
                    ]
                }]
            }
        }
    );
}

const hcCanvas =
document.getElementById(
    "healthCurrentChart"
);

if (hcCanvas) {

    new Chart(
        hcCanvas,
        {
            type: "line",

            data: {

                labels: [
                    0.8,
                    1.5,
                    2.2,
                    3.0,
                    3.7,
                    4.2
                ],

                datasets: [{

                    label: "Health",

                    data: [
                        88,
                        82,
                        67,
                        63,
                        58,
                        54
                    ]
                }]
            }
        }
    );
}

