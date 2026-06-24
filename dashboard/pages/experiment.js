
async function loadExperiment(){

const r =
await getRecommendation();

document
.getElementById(
'experimentRecommendations'
)
.innerHTML =



Recommended Current:



;

}

loadExperiment();

