// R56 benchmark page: county lookup and Texas utility table, from /r56/data/scorecards_texas.json.
(function () {
  "use strict";
  var DATA = "/r56/data/scorecards_texas.json";
  var LABEL = {
    mean_down_mbps: ["Download speed, measured", "Mbps"],
    mean_up_mbps: ["Upload speed, measured", "Mbps"],
    mean_latency_ms: ["Latency, measured", "ms"],
    share_tests_100_20: ["Tests at 100/20 Mbps or better", "share"]
  };
  var FCC = {
    share_served_100_20: "Served at 100/20 Mbps (wired or licensed fixed wireless)",
    share_unserved: "Unserved (no wired or licensed fixed wireless at 25/3)",
    share_fiber: "Fiber to the home",
    share_gigabit: "Gigabit available (1,000/100)"
  };
  var form = document.getElementById("r56-form");
  var input = document.getElementById("r56-q");
  var status = document.getElementById("r56-status");
  var card = document.getElementById("r56-card");
  var db = null;

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function dash(v) { return v == null ? "\u2014" : v; }
  function val(v, unit) {
    if (v == null) return "\u2014";
    if (unit === "share") return Math.round(v * 100) + "%";
    return v.toLocaleString("en-US", { maximumFractionDigits: 1, minimumFractionDigits: 1 });
  }
  function chg(v, unit) {
    if (v == null) return "\u2014";
    var s = unit === "share" ? Math.round(v * 100) + " pts" : v.toLocaleString("en-US", { maximumFractionDigits: 1, minimumFractionDigits: 1 });
    return (v > 0 ? "+" : "") + s;
  }
  function table(head, rows) {
    return '<table class="dtable"><thead><tr>' + head.map(function (h) {
      return '<th scope="col"' + (h[1] ? ' class="num"' : "") + ">" + esc(h[0]) + "</th>";
    }).join("") + "</tr></thead><tbody>" + rows.join("") + "</tbody></table>";
  }
  function td(v, num) { return "<td" + (num ? ' class="num"' : "") + ">" + v + "</td>"; }

  function find(q) {
    q = String(q || "").trim().toLowerCase().replace(/\s+county$/, "");
    if (!q) return null;
    return db.counties.find(function (c) { return c.fips === q || c.name.toLowerCase() === q; }) ||
      db.counties.find(function (c) { return c.name.toLowerCase().indexOf(q) === 0; }) || null;
  }

  function render(c) {
    var util = {};
    db.utilities.forEach(function (u) { util[u.id] = u; });
    var h = "<h2>" + esc(c.name) + " County, Texas</h2>";
    h += '<p class="r56-meta">FIPS ' + c.fips + " &middot; RUCC 2023 code " + c.rucc_2023 + " &middot; peer cohort " +
      esc(c.cohort) + " &middot; population " + c.population.toLocaleString("en-US") + "</p>";

    h += "<h3>Broadband, measured (" + esc(c.period) + ")</h3>";
    h += '<p class="note">All providers combined, from Ookla open speed-test data. Percentile is against the peer cohort (100 = best).</p>';
    if (c.suppressed) {
      h += '<p class="r56-empty">Fewer than 100 speed tests this quarter: values suppressed.</p>';
    } else {
      h += table([["Metric"], ["Value", 1], ["Percentile in cohort", 1], ["1-year change", 1], ["Change since 2019", 1]],
        c.broadband.map(function (m) {
          var l = LABEL[m.metric];
          return "<tr><th scope=\"row\">" + l[0] + (l[1] === "share" ? "" : " (" + l[1] + ")") + "</th>" +
            td(val(m.value, l[1]), 1) + td(dash(m.pctile), 1) + td(chg(m.chg_1y, l[1]), 1) + td(chg(m.chg_base, l[1]), 1) + "</tr>";
        }));
    }

    h += "<h3>Broadband, reported by providers (FCC, as of " + esc(db.fcc_as_of) + ")</h3>";
    h += '<p class="note">What providers report they can deliver to the county&rsquo;s homes, from the FCC National Broadband Map. For unserved, a higher percentile means fewer unserved homes.</p>';
    h += table([["Metric"], ["Share of homes", 1], ["Percentile in cohort", 1], ["Change since " + db.fcc_base, 1]],
      (c.fcc || []).map(function (m) {
        return "<tr><th scope=\"row\">" + FCC[m.metric] + "</th>" + td(val(m.value, "share"), 1) + td(dash(m.pctile), 1) +
          td(chg(m.chg_base, "share"), 1) + "</tr>";
      }));
    if ((c.providers || []).length) {
      h += '<p class="note" style="margin-top:16px">Fixed providers by share of the county&rsquo;s homes they report serving. Satellite providers are left out.</p>';
      h += table([["Provider"], ["Share of homes", 1]], c.providers.map(function (p) {
        return "<tr><th scope=\"row\">" + esc(p.name) + "</th>" + td(val(p.share, "share"), 1) + "</tr>";
      }));
    }

    h += "<h3>Electric reliability, by utility (" + db.electric_year + ")</h3>";
    h += '<p class="note">Every utility EIA lists as serving this county. A utility&rsquo;s number covers its whole Texas system, not only this county.</p>';
    var us = (c.utilities || []).map(function (id) { return util[id]; }).filter(Boolean)
      .sort(function (a, b) { return (b.customers || 0) - (a.customers || 0); });
    h += us.length ? table([["Utility"], ["Ownership"], ["Outage minutes", 1], ["Percentile", 1], ["Interruptions", 1], ["Percentile", 1]],
      us.map(function (u) {
        return "<tr><th scope=\"row\">" + esc(u.name) + "</th>" + td(esc(u.ownership)) + td(dash(u.saidi), 1) +
          td(dash(u.saidi_pctile), 1) + td(dash(u.saifi), 1) + td(dash(u.saifi_pctile), 1) + "</tr>";
      })) : '<p class="r56-empty">No reliability report on file for the utilities EIA lists here.</p>';

    h += "<h3>Hospitals (CMS release " + esc(db.cms_release) + ")</h3>";
    h += '<p class="note">Star rating is CMS&rsquo;s overall rating (1 to 5). Percentile is against hospitals of the same type nationwide. Most critical access hospitals report too few measures for a star rating.</p>';
    h += c.hospitals.length ? table([["Hospital"], ["Type"], ["Emergency"], ["Stars", 1], ["Percentile in type", 1], ["Stars by year, " + db.stars_from + " to now"]],
      c.hospitals.map(function (x) {
        return "<tr><th scope=\"row\">" + esc(x.name) + " (" + esc(x.city) + ")</th>" + td(esc(x.type)) + td(esc(x.emergency)) +
          td(x.stars == null ? "not rated" : x.stars, 1) + td(dash(x.pctile), 1) + td(esc(x.history)) + "</tr>";
      })) : '<p class="r56-empty">No Medicare-certified hospital in this county.</p>';

    h += "<h3>Commitments</h3>";
    var cl = c.commitments || [];
    h += cl.length ? '<p class="note">Promises from public agreements, scored when due.</p>' +
      table([["Vendor"], ["Program"], ["Promise"], ["Due"], ["Delivered", 1], ["Status"], ["Source"]],
        cl.map(function (k) {
          return "<tr><th scope=\"row\">" + esc(k.vendor) + "</th>" + td(esc(k.kind || "")) + td(esc(k.promise)) + "<td style=\"white-space:nowrap\">" + esc(k.due_on) + "</td>" +
            td(dash(k.delivered), 1) + td(esc(k.status)) + td('<a href="' + esc(k.source_url) + '" rel="noopener">' + esc(k.source_tier) + "</a>") + "</tr>";
        })) : '<p class="r56-empty">No vendor commitments recorded for this county yet.</p>';

    card.innerHTML = h;
  }

  function show(q, push) {
    if (!db) return;
    var c = find(q);
    if (!c) { status.textContent = "No rural Texas county matches \u201c" + q + "\u201d. R56 covers the 168 nonmetro counties."; return; }
    status.textContent = db.counties.length + " counties \u00b7 broadband " + db.period + " \u00b7 generated " + db.generated;
    input.value = c.name;
    render(c);
    if (push) history.replaceState(null, "", "?county=" + c.fips);
  }

  function utilities() {
    var body = document.querySelector("#r56-utilities tbody");
    var rows = db.utilities.slice().sort(function (a, b) { return (b.saidi_pctile == null ? -1 : b.saidi_pctile) - (a.saidi_pctile == null ? -1 : a.saidi_pctile); });
    body.innerHTML = rows.map(function (u) {
      return "<tr><th scope=\"row\">" + esc(u.name) + "</th>" + td(esc(u.ownership)) +
        td(u.customers == null ? "\u2014" : u.customers.toLocaleString("en-US"), 1) + td(dash(u.saidi), 1) +
        td(dash(u.saidi_pctile), 1) + td(dash(u.saifi), 1) + td(dash(u.saifi_pctile), 1) + "</tr>";
    }).join("");
    document.getElementById("util-sub").insertAdjacentText("beforeend", " EIA-861 " + db.electric_year + ", " + rows.length + " utilities.");
  }

  form.addEventListener("submit", function (e) { e.preventDefault(); show(input.value, true); });
  input.addEventListener("change", function () { show(input.value, true); });

  fetch(DATA).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (d) {
    db = d;
    document.getElementById("r56-counties").innerHTML = d.counties.map(function (c) { return '<option value="' + esc(c.name) + '">'; }).join("");
    status.textContent = d.counties.length + " counties \u00b7 broadband " + d.period + " \u00b7 generated " + d.generated;
    utilities();
    var q = new URLSearchParams(location.search).get("county");
    if (q) show(q, false);
  }).catch(function () {
    status.textContent = "The scorecard data did not load. Reload the page, or read the scorecards in the repository.";
  });
})();
