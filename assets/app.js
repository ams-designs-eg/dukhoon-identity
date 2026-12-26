(function(){
  var n=document.getElementById('nav');
  function s(){ n.classList.toggle('on', window.scrollY>80); }
  s(); addEventListener('scroll',s,{passive:true});
})();
