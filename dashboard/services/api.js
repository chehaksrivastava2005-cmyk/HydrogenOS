
const API =

'http://127.0.0.1:8000';

async function getState(){

const r =
await fetch(
API + '/state'
);

return await r.json();
}

async function getOptimization(){

const r =
await fetch(
API + '/optimize'
);

return await r.json();
}

async function getRecommendation(){

const r =
await fetch(
API + '/recommend'
);

return await r.json();
}

