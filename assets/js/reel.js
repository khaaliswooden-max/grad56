/* Home reel. Seven 4-second shots, one graded Straight Talk claim per shot; the caption follows the video clock.
   The poster and the first claim are in the HTML. The video is fetched only after the page loads, and never on its own
   for reduced motion, Save-Data, or 2G/3G: there the arrows still step through the claims, over the poster. */
(() => {
  const SHOT = 4;
  const v = document.querySelector("[data-reel]");
  const ctl = document.querySelector("[data-reel-ctl]");
  const lessons = [...document.querySelectorAll("[data-lesson]")];
  if (!v || !ctl || !lessons.length) return;
  const count = ctl.querySelector("[data-reel-n]");
  const play = ctl.querySelector("[data-reel-play]");
  let on = 0;

  const show = i => {
    if (i === on) return;
    lessons[on].classList.remove("is-on");
    lessons[i].classList.add("is-on");
    on = i;
    count.textContent = `${i + 1} / ${lessons.length}`;
  };
  const label = () => { play.textContent = v.paused ? "Play" : "Pause"; };
  const attach = () => {
    if (v.childElementCount) return;
    for (const type of ["webm", "mp4"]) {
      const s = document.createElement("source");
      s.src = `/assets/media/reel/lessons.${type}`;
      s.type = `video/${type}`;
      v.append(s);
    }
    v.load();
  };
  const start = () => { attach(); v.play().catch(label); };

  v.addEventListener("timeupdate", () => { if (!v.seeking) show(Math.min(lessons.length - 1, Math.floor(v.currentTime / SHOT))); });
  v.addEventListener("play", label);
  v.addEventListener("pause", label);
  play.addEventListener("click", () => { if (v.paused) start(); else v.pause(); });

  /* Stepping stops the reel, so a person can read the claim they picked. */
  ctl.querySelectorAll("[data-reel-step]").forEach(b => b.addEventListener("click", () => {
    v.pause();
    const i = (on + Number(b.dataset.reelStep) + lessons.length) % lessons.length;
    show(i);
    if (v.childElementCount) v.currentTime = i * SHOT + 0.1;
  }));

  /* Hold the reel while someone is using the claim's link, so it cannot change under them. */
  let held = false;
  const list = lessons[0].parentElement;
  const hold = () => { if (!v.paused) { held = true; v.pause(); } };
  const release = () => { if (held) { held = false; v.play().catch(label); } };
  list.addEventListener("mouseenter", hold);
  list.addEventListener("mouseleave", release);
  list.addEventListener("focusin", hold);
  list.addEventListener("focusout", release);

  ctl.hidden = false;
  label();
  const net = navigator.connection;
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches ||
    (net && (net.saveData || /(^|-)(2g|3g)$/.test(net.effectiveType || "")));
  if (calm) return;
  if (document.readyState === "complete") start();
  else addEventListener("load", start, { once: true });
})();
