/* Home reel: a silent loop behind the headline and lookups. The poster is in the HTML; the video is fetched only after
   the page loads, and never on its own for reduced motion, Save-Data, or 2G/3G (there the button reads Play). */
(() => {
  const v = document.querySelector("[data-reel]");
  const btn = document.querySelector("[data-reel-play]");
  if (!v || !btn) return;
  const label = () => {
    btn.textContent = v.paused ? "Play" : "Pause";
    btn.setAttribute("aria-label", `${btn.textContent} background video`);
  };
  const start = () => {
    if (!v.childElementCount) {
      for (const type of ["webm", "mp4"]) {
        const s = document.createElement("source");
        s.src = `/assets/media/reel/home.${type}`;
        s.type = `video/${type}`;
        v.append(s);
      }
      v.load();
    }
    v.play().catch(label);
  };
  v.addEventListener("play", label);
  v.addEventListener("pause", label);
  btn.addEventListener("click", () => { if (v.paused) start(); else v.pause(); });
  btn.hidden = false;
  label();
  const net = navigator.connection;
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches ||
    (net && (net.saveData || /(^|-)(2g|3g)$/.test(net.effectiveType || "")));
  if (calm) return;
  if (document.readyState === "complete") start();
  else addEventListener("load", start, { once: true });
})();
