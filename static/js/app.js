// ============================================================
// app.js — JavaScript principal
// NFL Countdown with Daniel
// ============================================================

document.addEventListener('DOMContentLoaded', () => {

  // Auto-hide flash messages
  document.querySelectorAll('.flash').forEach(el => {
    setTimeout(() => el.style.opacity = '0', 4000);
    setTimeout(() => el.remove(), 4400);
  });

  // Contador de notificaciones no leídas (navbar badge)
  const badge = document.getElementById('badge-notif');
  if (badge) {
    const checkBadge = () => {
      fetch('/notifications/api/no-leidas')
        .then(r => r.json())
        .then(d => {
          if (d.total > 0) { badge.textContent = d.total; badge.style.display = 'inline'; }
          else { badge.style.display = 'none'; }
        }).catch(() => {});
    };
    checkBadge();
    setInterval(checkBadge, 60000);
  }
});
