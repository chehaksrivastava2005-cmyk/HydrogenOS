
const activities = [

'Digital Twin Updated',

'Health Recomputed',

'Optimizer Executed',

'Experiment Generated'

];

function renderFeed(){

const feed =
document
.getElementById(
'activityFeed'
);

if(!feed) return;

feed.innerHTML = '';

activities.forEach(a => {

feed.innerHTML +=

'<div class=""activity-item"">' +
a +
'</div>';

});

}

renderFeed();

