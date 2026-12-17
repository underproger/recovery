// RECOVERY — мінімальний JS для макета: слайдери відгуків і галереї.
// Анімації — на CSS (scroll-driven animations у Chrome / Edge / Safari 26+; в інших браузерах сторінка просто статична).
document.querySelectorAll('[data-scroll]').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var track = document.querySelector('[data-track="' + btn.dataset.scroll + '"]');
    if (!track) return;
    var first = track.firstElementChild;
    var step = first ? first.getBoundingClientRect().width + 18 : track.clientWidth * 0.8;
    track.scrollBy({ left: Number(btn.dataset.dir) * step, behavior: 'smooth' });
  });
});
// TODO: мобільне меню (кнопка .burger) — у макеті не намальоване, зробити під час верстки.
