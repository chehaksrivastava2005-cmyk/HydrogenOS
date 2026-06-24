async function runSimulation(){

    const current =
    parseFloat(
    document.getElementById(
    "currentInput"
    ).value
    );

    const voltage =
    parseFloat(
    document.getElementById(
    "voltageInput"
    ).value
    );

    if(current < 0.8 || current > 4.2){

        alert(
        "Current must be between 0.8A and 4.2A"
        );

        return;
    }

    if(voltage < 1.4 || voltage > 3.0){

        alert(
        "Voltage must be between 1.4V and 3.0V"
        );

        return;
    }

    const response =
    await fetch(
    "http://127.0.0.1:8000/simulate",
    {
        method:"POST",

        headers:{
            "Content-Type":
            "application/json"
        },

        body:JSON.stringify({
            current:current,
            voltage:voltage
        })
    });

    const data =
    await response.json();

    document.getElementById(
    "liveTwin"
    ).innerHTML = `

    <h2>Simulation Results</h2>

    <p>Current: ${data.current} A</p>

    <p>Voltage: ${data.voltage} V</p>

    <p>Power: ${data.power.toFixed(2)} W</p>

    <p>Hydrogen: ${data.hydrogen.toFixed(2)} cm3/min</p>

    <p>Health: ${data.health.toFixed(2)} %</p>

    <p>Efficiency: ${data.efficiency.toFixed(2)} %</p>

    `;
}


