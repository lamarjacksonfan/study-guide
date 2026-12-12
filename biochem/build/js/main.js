/* ===================================================================
   main.js: event delegation, keyboard shortcuts, start-up
   =================================================================== */
function postRender(h) {
  if (h === "map") drawMap();
  if (h === "amino" && V.aa.tab === "titrate") drawTitration();
  if (h === "calc" && V.calc.tab === "graphs") drawGraph();
}
document.addEventListener("click", ev => {
  const el = ev.target.closest("[data-act]");
  if (!el || el.tagName === "FORM") return;
  const f = ACT[el.dataset.act];
  if (!f) return;
  if (el.tagName === "BUTTON" || el.tagName === "G" || el.getAttribute("role") === "button") ev.preventDefault();
  f(el, ev);
});
document.addEventListener("submit", ev => {
  const el = ev.target.closest("form[data-act]");
  if (!el) return;
  ev.preventDefault();
  ACT[el.dataset.act]?.(el, ev);
});
for (const type of ["change", "input"]) {
  document.addEventListener(type, ev => {
    const el = ev.target; const spec = el.dataset?.on; if (!spec) return;
    const [t, name] = spec.split(":"); if (t !== type) return;
    ON[name]?.(el, ev);
  });
}
document.addEventListener("keydown", ev => {
  const tagN = (ev.target.tagName || "").toLowerCase();
  if (["input", "textarea", "select"].includes(tagN)) {
    if (ev.key === "Enter" && tagN === "input") {
      const box = ev.target.closest(".qbox");
      if (box && box.querySelector("[data-act=qcheck]")) { ev.preventDefault(); box.querySelector("[data-act=qcheck]").click(); return; }
      if (ev.target.id === "aain") { ev.preventDefault(); ACT.aaCheck(); return; }
      if (ev.target.id === "genin") { ev.preventDefault(); ACT.genCheck(); return; }
    }
    if (ev.key === "Enter" && ev.target.id === "tu-in" && !ev.shiftKey) { ev.preventDefault(); ACT.tuSend(null, null); }
    return;
  }
  if (ev.target.closest && ev.target.closest(".node") && (ev.key === "Enter" || ev.key === " ")) { ev.preventDefault(); ACT.mapSel(ev.target.closest(".node")); return; }
  if (location.hash === "#cards" && V.fc && !V.fc.done) {
    if (!V.fc.show && (ev.key === " " || ev.key === "Enter")) { ev.preventDefault(); ACT.fcShow(); }
    else if (V.fc.show && ["1", "2", "3", "4"].includes(ev.key)) { const g = ["again", "hard", "good", "easy"][+ev.key - 1]; ACT.fcGrade({dataset: {g}}); }
  }
  if (location.hash === "#session" && V.sess && !V.sess.done) {
    if (ev.key === "ArrowRight") ACT.sessNext(); else if (ev.key === "ArrowLeft") ACT.sessPrev();
  }
});
$("#dlg-ok").addEventListener("click", async ev => { ev.preventDefault(); const d = $("#dlg"); const f = d._ok; closeDialog(); if (f) await f(); });
$("#dlg-cancel").addEventListener("click", ev => { ev.preventDefault(); closeDialog(); });
window.addEventListener("hashchange", () => { route(); window.scrollTo(0, 0); });

/* assessment timer */
setInterval(() => {
  const t = $("#timer"); if (!t || !V.sess || V.sess.mode !== "assess") return;
  const s = Math.round((nowT() - V.sess.start) / 1000); t.textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")} elapsed`;
}, 1000);

loadLocal();
applyTheme();
route();
initCaps();

/* Handle used by the automated browser tests (tests/e2e.js, tests/sync.test.js). */
window.__bio = {get S() { return S; }, get V() { return V; }, get cap() { return cap; }, D, TODAY, startSession, save};
