/* Shared helpers for the test suite: load the pure Core module, the built
   course data (D) from dist/biochem.html, and the calculation generators. */
const fs = require("fs"), path = require("path"), vm = require("vm");
const ROOT = path.join(__dirname, "..");
const HTML = path.join(ROOT, "dist", "biochem.html");
const Core = require(path.join(ROOT, "build", "js", "core.js"));

let _D = null;
function loadD() {
  if (_D) return _D;
  const h = fs.readFileSync(HTML, "utf8");
  const i0 = h.indexOf("const D = ") + 10, i1 = h.indexOf("};</script>", i0) + 1;
  if (i0 < 10 || i1 < 1) throw new Error("course data not found in " + HTML + " (run the build first)");
  _D = JSON.parse(h.slice(i0, i1));
  return _D;
}

/* Run gen.js in a sandbox with the globals it expects. rnd() replaces Math.random
   so failures are reproducible from the seed. */
function loadGen(rnd) {
  const D = loadD();
  const ctx = {Core, D, AA: D.amino.list, pk1: x => (+x).toFixed(1), esc: s => String(s ?? ""), console};
  vm.createContext(ctx);
  ctx.__rnd = rnd;
  vm.runInContext("Math.random = __rnd;", ctx);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "build", "js", "gen.js"), "utf8") + "\n;this.GEN = GEN;", ctx);
  return ctx.GEN;
}

const strip = s => String(s ?? "").replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&#39;/g, "'").replace(/&quot;/g, '"').trim();

module.exports = {ROOT, HTML, Core, loadD, loadGen, strip};
