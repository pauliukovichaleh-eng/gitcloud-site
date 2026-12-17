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
    if (!e.isIntersecting || reduce) v.pause();
    // telefon sprawdzany na bieżąco: strona otwarta poziomo i obrócona do pionu też nie gra sama
    else if (!telefon.matches) { v.preload = 'auto'; v.play().catch(() => {}); }
  }), { threshold: 0.35 });
  start(() => document.querySelectorAll<HTMLVideoElement>('video[data-inview]').forEach((v) => vio.observe(v)));
}

// dotknięcie play na telefonie → pełny ekran (iOS: własny odtwarzacz), wyjście z niego zatrzymuje film
export function pelnyEkranNaTelefonie() {
  let nasz: HTMLVideoElement | null = null; // film w pełnym ekranie otwartym tutaj; pełny ekran z kontrolek na komputerze gra dalej
  document.addEventListener('play', (e) => {
    const v = e.target;
    if (!(v instanceof HTMLVideoElement) || !telefon.matches || document.fullscreenElement) return;
    if (v.requestFullscreen) v.requestFullscreen().then(() => { nasz = v; return screen.orientation?.lock?.('landscape'); }).catch(() => {});
    else (v as Pelny).webkitEnterFullscreen?.();
  }, true);
  document.addEventListener('fullscreenchange', () => {
    if (!document.fullscreenElement) { nasz?.pause(); nasz = null; }
  });
}

// Galeria projektu (okno na stronie głównej i strona projektu): klik w miniaturę podmienia duży obraz albo wideo.
export function galeria(root: ParentNode) {
  const q = <T extends Element>(s: string) => root.querySelector<T>(s);
  const thumbs = Array.from(root.querySelectorAll<HTMLButtonElement>('.pd-thumbs button'));
  const big = q<HTMLImageElement>('.pd-big img'), bigV = q<HTMLVideoElement>('.pd-big video'), cap = q('.pd-big figcaption');
  thumbs.forEach((b) => b.addEventListener('click', () => {
    thumbs.forEach((x) => x.classList.toggle('is-on', x === b));
    const { src, tel, video, alt, px } = b.dataset;
    if (bigV) {
      if (video) { bigV.hidden = false; bigV.poster = src!; bigV.src = video; graj(bigV); if (big) big.hidden = true; }
      else { bigV.pause(); bigV.hidden = true; if (big) big.hidden = false; }
    }
    // srcset pierwszego obrazu (wersja 960 px) ma pierwszeństwo przed src, więc przy zmianie obrazu go zdejmujemy
    if (big && !video) {
      big.removeAttribute('srcset'); big.src = src!; big.alt = alt || ''; big.classList.toggle('px', px === '1');
      let so = big.parentElement?.querySelector('source');
      if (tel) { if (!so) { so = document.createElement('source'); so.media = '(max-width: 600px)'; big.before(so); } so.srcset = tel; } else so?.remove();
    }
    if (cap) cap.textContent = alt || '';
  }));
}
