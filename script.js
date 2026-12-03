document.getElementById('form').addEventListener('submit',function(e){
  if(this.getAttribute('action')==='#'){
    e.preventDefault();
    document.getElementById('status').textContent='Formulario pendiente de conectar al servicio de envío.';
  }
});

(function(){
  var f=document.querySelector('.flow');
  if(!f||matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
  f.querySelectorAll('path').forEach(function(p){p.setAttribute('pathLength','1')});
  f.classList.add('js');
  new IntersectionObserver(function(e,o){if(e[0].isIntersecting){f.classList.add('in');o.disconnect()}},{threshold:.4}).observe(f);
})();
