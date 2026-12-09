// Wideo 16:9 w kolumnie telefonu (≤600 px) ma ok. 360 px szerokości: napisy nie do przeczytania.
// Tam nie gra samo (plakat + przycisk), a start z kontrolek otwiera pełny ekran poziomo.
export const telefon = matchMedia('(max-width: 600px)');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

type Pelny = HTMLVideoElement & { webkitEnterFullscreen?: () => void };

// start z galerii (miniatura): na telefonie czeka na dotknięcie
export const graj = (v: HTMLVideoElement) => { if (!telefon.matches) v.play().catch(() => {}); };

// wideo z data-inview gra tylko na ekranie komputera; na telefonie zostaje plakat
export function wideoNaEkranie(start = (f: () => void) => f()) {
  if (telefon.matches) return;
  const vio = new IntersectionObserver((es) => es.forEach((e) => {
    const v = e.target as HTMLVideoElement;
    if (e.isIntersecting && !reduce) { v.preload = 'auto'; v.play().catch(() => {}); } else v.pause();
  }), { threshold: 0.35 });
  start(() => document.querySelectorAll<HTMLVideoElement>('video[data-inview]').forEach((v) => vio.observe(v)));
}

// dotknięcie play na telefonie → pełny ekran (iOS: własny odtwarzacz), wyjście z niego zatrzymuje film
export function pelnyEkranNaTelefonie() {
  document.addEventListener('play', (e) => {
    const v = e.target;
    if (!(v instanceof HTMLVideoElement) || !telefon.matches || document.fullscreenElement) return;
    if (v.requestFullscreen) v.requestFullscreen().then(() => screen.orientation?.lock?.('landscape').catch(() => {})).catch(() => {});
    else (v as Pelny).webkitEnterFullscreen?.();
  }, true);
  document.addEventListener('fullscreenchange', () => {
    if (!document.fullscreenElement) document.querySelectorAll('video').forEach((v) => v.pause());
  });
}
