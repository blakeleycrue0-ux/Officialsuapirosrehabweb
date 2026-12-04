document.getElementById('form').addEventListener('submit',function(e){
  if(this.getAttribute('action')==='#'){
    e.preventDefault();
    document.getElementById('status').textContent=this.dataset.msg||'';
  }
});
