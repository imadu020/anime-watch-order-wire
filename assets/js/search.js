(function(){
var input=document.getElementById('site-search'),box=document.getElementById('search-results');
if(!input||!box)return;var index=null;
fetch('/search-index.json').then(function(r){return r.json();}).then(function(d){index=d;}).catch(function(){});
input.addEventListener('input',function(){
 var q=input.value.trim().toLowerCase();box.innerHTML='';if(!q||!index)return;
 var hits=index.filter(function(p){return (p.title+' '+p.desc+' '+p.franchise+' '+p.categories.join(' ')).toLowerCase().indexOf(q)>-1;}).slice(0,6);
 if(!hits.length){box.innerHTML='<div class="no-hit">No posts match that yet — try a franchise name.</div>';return;}
 hits.forEach(function(p){var a=document.createElement('a');a.href=p.url;a.innerHTML=p.title;var s=document.createElement('span');s.textContent=p.franchise+' · Checked '+p.checked;a.appendChild(s);box.appendChild(a);});
});
})();
