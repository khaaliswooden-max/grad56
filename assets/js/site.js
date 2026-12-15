/* Remember where a visitor came from (the utm_source on the link they followed: member-note,
   substack, ...), so a Field Guide account created later records it. First touch wins, kept 30 days,
   in this browser only. Nothing is sent anywhere unless the person creates an account. */
(() => {
  try {
    const src = new URLSearchParams(location.search).get("utm_source");
    if (!src || !/^[a-z0-9-]{1,40}$/.test(src)) return;
    const held = JSON.parse(localStorage.getItem("gg_src") || "null");
    if (held && Date.now() - held.t < 30 * 864e5) return;
    localStorage.setItem("gg_src", JSON.stringify({ s: src, t: Date.now() }));
  } catch (e) { /* storage blocked: the account records "direct" */ }
})();

(() => {

  /* Nav: border on scroll, mobile toggle */
  const nav = document.querySelector(".nav");
  const onScroll = () => nav.classList.toggle("is-scrolled", window.scrollY > 8);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
  const toggle = document.querySelector(".nav__toggle");
  toggle?.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(open));
  });
  document.querySelectorAll(".nav__links a").forEach(a =>
    a.addEventListener("click", () => { nav.classList.remove("is-open"); toggle?.setAttribute("aria-expanded", "false"); })
  );

  /* Mark the current page in the nav */
  const here = location.pathname.replace(/\/$/, "") || "/";
  document.querySelectorAll(".nav__links a[href^='/']").forEach(a => {
    const to = a.getAttribute("href").replace(/\/$/, "") || "/";
    if (to !== "/" && (here === to || here.startsWith(to + "/"))) a.setAttribute("aria-current", "page");
  });

  /* "/" jumps to the page's search box, as in most work tools */
  const search = document.querySelector('.lookup input, [data-claim-search] input');
  if (search) document.addEventListener("keydown", e => {
    if (e.key !== "/" || e.metaKey || e.ctrlKey || e.altKey) return;
    const t = e.target;
    if (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)) return;
    e.preventDefault(); search.focus(); search.select?.();
  });

  /* Grid & Grain newsletter signup.
     Sends the subscriber to /sign-in (Field Guide account) with their email prefilled;
     /sign-in falls back to Substack while accounts are off.
     If SUBSTACK is emptied, the form falls back to opening an email to ruralamerica56@gmail.com. */
  const SUBSTACK = "https://getrural56done.substack.com";
  /* Sign-ups now go to the site's own Field Guide sign-in, which falls back to Substack while accounts are off.
     Set SIGNIN to "" to send forms straight to Substack again. */
  const SIGNIN = "/sign-in";
  document.querySelectorAll("form[data-subscribe]").forEach(form => {
    form.addEventListener("submit", e => {
      e.preventDefault();
      const email = form.querySelector('input[type="email"]').value.trim();
      if (!email) return;
      if (SIGNIN) {
        window.location.href = `${SIGNIN}?email=${encodeURIComponent(email)}&next=${encodeURIComponent("/field-guide")}`;
      } else if (SUBSTACK) {
        window.location.href = `${SUBSTACK.replace(/\/$/, "")}/subscribe?email=${encodeURIComponent(email)}`;
      } else {
        const body = `Please add ${email} to Grid & Grain.`;
        window.location.href = `mailto:ruralamerica56@gmail.com?subject=${encodeURIComponent("Add me to Grid & Grain")}&body=${encodeURIComponent(body)}`;
      }
    });
  });

})();
