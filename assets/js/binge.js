(function(){
var pick=document.getElementById('binge-pick'),rate=document.getElementById('binge-rate'),out=document.getElementById('binge-out');
if(!pick||!rate||!out)return;
function render(){
 var story=parseInt(pick.value,10)||0;var per=parseInt(rate.value,10)||0;
 if(!story||per<1){out.textContent='';return;}
 var hours=(story*24/60).toFixed(1);var days=Math.ceil(story/per);
 var weeks=(days/7).toFixed(1);
 out.textContent=story.toLocaleString()+' story episodes \u2248 '+hours+' hours of viewing. At '+per+' episodes a day, you finish in about '+days+' days ('+weeks+' weeks).';
}
pick.addEventListener('change',render);rate.addEventListener('input',render);render();
})();
