(function(){
var KEY='awow-saved-v1';
function load(){try{var v=JSON.parse(localStorage.getItem(KEY)||'[]');return Array.isArray(v)?v:[];}catch(e){return[];}}
function store(list){try{localStorage.setItem(KEY,JSON.stringify(list));}catch(e){}}
function isSaved(list,slug){return list.some(function(x){return x.slug===slug;});}
function paint(btn,list){
 var on=isSaved(list,btn.getAttribute('data-slug'));
 btn.classList.toggle('is-saved',on);
 btn.setAttribute('aria-pressed',on?'true':'false');
 btn.textContent=on?'Saved \u2713':'Save';
}
function paintAll(){var list=load();document.querySelectorAll('[data-save]').forEach(function(b){paint(b,list);});}
function toggle(btn){
 var slug=btn.getAttribute('data-slug');var list=load();
 if(isSaved(list,slug)){list=list.filter(function(x){return x.slug!==slug;});}
 else{list.push({slug:slug,title:btn.getAttribute('data-title')||slug,url:btn.getAttribute('data-url')||('/posts/'+slug+'/'),category:btn.getAttribute('data-category')||''});}
 store(list);paintAll();renderSaved();
}
function renderSaved(){
 var box=document.getElementById('saved-list');if(!box)return;
 var list=load();box.innerHTML='';
 if(!list.length){
  var p=document.createElement('p');p.className='saved-empty';
  p.textContent="You haven't saved anything yet \u2014 tap Save on any post";
  box.appendChild(p);return;
 }
 list.forEach(function(item){
  var card=document.createElement('div');card.className='post-card';
  var a=document.createElement('a');a.className='post-card-main';a.href=item.url;
  var cat=document.createElement('span');cat.className='post-franchise';cat.textContent=item.category||'Guide';
  var t=document.createElement('span');t.className='post-title';t.textContent=item.title;
  a.appendChild(cat);a.appendChild(t);card.appendChild(a);
  var btn=document.createElement('button');btn.type='button';btn.className='save-btn is-saved';
  btn.setAttribute('data-save','');btn.setAttribute('data-slug',item.slug);
  btn.setAttribute('data-title',item.title);btn.setAttribute('data-url',item.url);
  btn.setAttribute('data-category',item.category||'');btn.setAttribute('aria-pressed','true');
  btn.textContent='Saved \u2713';card.appendChild(btn);
  box.appendChild(card);
 });
}
document.addEventListener('click',function(e){
 var btn=e.target.closest?e.target.closest('[data-save]'):null;
 if(btn){e.preventDefault();toggle(btn);}
});
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',function(){paintAll();renderSaved();});}
else{paintAll();renderSaved();}
})();
