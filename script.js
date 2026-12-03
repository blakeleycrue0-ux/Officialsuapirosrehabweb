document.getElementById('form').addEventListener('submit',function(e){
  if(this.getAttribute('action')==='#'){
    e.preventDefault();
    document.getElementById('status').textContent='Formulario pendiente de conectar al servicio de envío.';
  }
});

