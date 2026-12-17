// R56 vendor claims and replies. Needs a signed-in member; see supabase/schema.sql (r56_claims, r56_replies).
import { enabled, getUser, claimVendor, myClaims, fileReply, myReplies } from "/assets/js/members.js";

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const day = (t) => String(t || "").slice(0, 10);
const TYPE = { utility: "Electric utility", hospital: "Hospital", broadband: "Broadband provider", developer: "Developer" };
let vendors = [];

function fillVendors() {
  const t = $("c-type").value;
  $("c-vendors").innerHTML = vendors.filter((v) => v[0] === t)
    .map((v) => `<option value="${esc(v[2])}">${esc(v[3].join(", "))}</option>`).join("");
}

function pickVendor() {
  const t = $("c-type").value, name = $("c-vendor").value.trim().toLowerCase();
  return vendors.find((v) => v[0] === t && v[2].toLowerCase() === name) || null;
}

async function refresh() {
  const claims = await myClaims();
  $("my-claims").querySelector("tbody").innerHTML = claims.length ? claims.map((c) =>
    `<tr><th scope="row">${esc(c.vendor_name)}</th><td>${TYPE[c.vendor_type]}</td><td>${esc(c.status)}</td><td>${day(c.created_at)}</td></tr>`).join("")
    : '<tr><td colspan="4">No claims yet.</td></tr>';
  const ok = claims.filter((c) => c.status === "verified");
  $("reply").hidden = !ok.length;
  $("r-claim").innerHTML = ok.map((c) => `<option value="${c.id}">${esc(c.vendor_name)}</option>`).join("");
  if (ok.length) {
    const reps = await myReplies();
    $("my-replies").querySelector("tbody").innerHTML = reps.length ? reps.map((r) =>
      `<tr><th scope="row">${esc(r.topic)}</th><td>${esc(r.county_fips || "whole profile")}</td><td>${esc(r.status)}</td><td>${day(r.created_at)}</td></tr>`).join("")
      : '<tr><td colspan="4">No replies yet.</td></tr>';
  }
}

async function start() {
  if (!enabled) {
    $("claim-status").textContent = "Accounts are switched off on this site right now. Email ruralamerica56@gmail.com to claim a profile.";
    return;
  }
  const user = await getUser();
  if (!user) {
    $("claim-status").innerHTML = 'Sign in with your work email to claim a profile. <a href="/sign-in?next=/r56/claim">Sign in</a>';
    return;
  }
  $("claim-status").textContent = "Signed in. Claims are checked by GRAD staff before you can reply.";
  $("claim").hidden = false;
  const r = await fetch("/r56/data/scorecards/vendors.json");
  vendors = r.ok ? (await r.json()).vendors : [];
  fillVendors();
  $("c-type").addEventListener("change", () => { $("c-vendor").value = ""; fillVendors(); });
  $("claim-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const v = pickVendor();
    if (!v) { $("claim-msg").textContent = "Pick the vendor from the list, spelled as R56 lists it."; return; }
    $("claim-msg").textContent = "Sending\u2026";
    const { error } = await claimVendor({ vendorType: v[0], vendorRef: v[1], vendorName: v[2], claimantName: $("c-name").value, claimantTitle: $("c-title").value });
    $("claim-msg").textContent = error ? (error.code === "23505" ? "You already claimed this profile." : "The claim did not go through. Try again, or email ruralamerica56@gmail.com.") : "Claim sent. Its status shows below.";
    if (!error) { e.target.reset(); fillVendors(); }
    refresh();
  });
  $("reply-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    $("reply-msg").textContent = "Sending\u2026";
    const { error } = await fileReply({ claimId: Number($("r-claim").value), countyFips: $("r-county").value.trim(), topic: $("r-topic").value, body: $("r-body").value });
    $("reply-msg").textContent = error ? "The reply did not go through. Check the county code and length, then try again." : "Reply sent. GRAD staff publish it or say why not.";
    if (!error) e.target.reset();
    refresh();
  });
  refresh();
}

start().catch(() => {
  $("claim-status").textContent = "Sign-in could not load. Reload the page, or email ruralamerica56@gmail.com to claim a profile.";
});
