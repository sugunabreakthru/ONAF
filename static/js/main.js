// AgriONDC — Interactive JS
// Modal helpers
function openModal(id){ document.getElementById(id).classList.add('open'); }
function closeModal(id){ document.getElementById(id).classList.remove('open'); }

// Auto-dismiss flash messages
document.addEventListener('DOMContentLoaded', function(){
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function(alert){
    setTimeout(function(){ alert.style.opacity='0'; alert.style.transition='opacity .5s'; setTimeout(function(){alert.remove();}, 500); }, 4000);
  });
});
