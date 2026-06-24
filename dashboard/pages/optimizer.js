async function runOptimization(){

    const output =
    document.getElementById(
    "optimizerOutput"
    );

    output.innerHTML =
    "<h2>Running Optimization...</h2>";

    const result =
    await getOptimization();

    output.innerHTML = `

    <h2>Optimization Complete</h2>

    <p><b>Best Current:</b>
    ${result.best_current.toFixed(2)} A</p>

    <p><b>Best Score:</b>
    ${result.best_score.toFixed(2)}</p>

    <p><b>Hydrogen:</b>
    ${result.hydrogen.toFixed(2)}</p>

    <p><b>Health:</b>
    ${result.health.toFixed(2)}%</p>

    <p><b>Power:</b>
    ${result.power.toFixed(2)} W</p>

    <p><b>Efficiency:</b>
    ${result.efficiency.toFixed(2)}%</p>

    `;
}

