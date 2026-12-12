// Smoke test: load the built app, visit every route and every lesson/pathway,
// exercise the main interactive flows, and fail on any console or page error.
// Usage: node tests/smoke.js [path-to-html]
const {chromium} = require("playwright");
const path = require("path");
const file = "file://" + path.resolve(process.argv[2] || path.join(__dirname, "..", "dist", "biochem.html"));
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({viewport: {width: 1280, height: 900}});
  const errors = [];
  page.on("pageerror", e => errors.push("pageerror: " + e.message));
  page.on("console", m => { if (m.type() === "error" && !/fonts\.(googleapis|gstatic)|ERR_|net::/.test(m.text())) errors.push("console: " + m.text()); });
  await page.goto(file);
  await page.waitForSelector("#view h1");
  const D = await page.evaluate(() => ({lessons: window.__D ? 0 : 0}));
  const routes = ["home", "plan", "learn", "amino", "pathways", "calc", "map", "cards", "practice", "assess", "cumulative", "tutor", "weak", "semester", "progress"];
  for (const r of routes) {
    await page.evaluate(h => { location.hash = h; }, "#" + r);
    await page.waitForTimeout(120);
    const h1 = await page.$eval("#view", el => (el.querySelector("h1") || {}).textContent || "(no h1)");
    console.log(`#${r.padEnd(11)} ${h1.trim().slice(0, 60)}`);
  }
  const ids = await page.evaluate(() => [...document.querySelectorAll("a[href^='#']")].map(a => a.getAttribute("href")));
  // all lessons, chapters and pathways reachable from data
  const extra = await page.evaluate(() => (window.__ROUTES__ || []));
  for (const h of extra) { await page.evaluate(x => { location.hash = x; }, h); await page.waitForTimeout(60); }
  // amino lab tabs and a training round in each mode
  await page.evaluate(() => { location.hash = "#amino"; });
  for (const t of ["atlas", "train", "titrate", "progress"]) { await page.click(`[data-act=aaTab][data-t=${t}]`); await page.waitForTimeout(80); }
  await page.click(`[data-act=aaTab][data-t=train]`);
  for (const m of ["n2s", "s2n", "abbr", "cls", "charge", "pi", "app"]) {
    await page.click(`[data-act=aaMode][data-m=${m}]`);
    for (let k = 0; k < 3; k++) {
      if (await page.$("[data-act=aaAns]")) await page.click("[data-act=aaAns] >> nth=0");
      else { await page.fill("#aain", "5.5"); await page.click("[data-act=aaCheck]"); }
      await page.click("[data-act=aaNext]");
    }
    await page.click(`[data-act=aaMode][data-m=""]`);
  }
  // pathway lab: each pathway, hide toggles, every practice mode
  const pws = await page.evaluate(() => [...document.querySelectorAll("a")].length);
  await page.evaluate(() => { location.hash = "#pathways"; });
  await page.waitForTimeout(100);
  const pwLinks = await page.$$eval("a[href^='#pw-']", as => as.map(a => a.getAttribute("href")));
  for (const h of pwLinks) {
    await page.evaluate(x => { location.hash = x; }, h); await page.waitForTimeout(80);
    for (const k of ["met", "enz", "cof", "reg"]) { await page.click(`[data-act=pwHide][data-k=${k}]`); }
    const nsteps = await page.$$eval(".pstep", x => x.length);
    for (let i = 0; i < nsteps; i++) await page.click(`.pstep >> nth=${i}`);
    for (const m of ["enzyme", "metab", "dir", "energy", "reg", "build", "integ"]) {
      await page.evaluate(x => { location.hash = x; }, h); await page.waitForTimeout(60);
      await page.click(`[data-act=pwPractice][data-m=${m}]`); await page.waitForTimeout(60);
    }
  }
  // calc lab: graphs and each generator once
  await page.evaluate(() => { location.hash = "#calc"; }); await page.waitForTimeout(80);
  await page.click("[data-act=calcTab][data-t=graphs]");
  for (const t of ["mm", "lb", "hill"]) { await page.click(`[data-act=gPlot][data-t=${t}]`); }
  await page.click("[data-act=calcTab][data-t=gen]");
  const gens = await page.$$eval("[data-act=calcGenStart]", b => [...new Set(b.map(x => x.dataset.g))]);
  for (const g of gens) for (let k = 0; k < 4; k++) {
    await page.click(`[data-act=calcGenStart][data-g=${g}] >> nth=0`);
    await page.fill("#genin", "1"); await page.click("[data-act=genCheck]");
  }
  console.log(`checked ${gens.length} generators, ${pwLinks.length} pathways`);
  await page.setViewportSize({width: 390, height: 844});
  await page.evaluate(() => { location.hash = "#home"; }); await page.waitForTimeout(100);
  await page.screenshot({path: path.join(process.env.SHOT_DIR || "/tmp", "smoke-mobile.png")});
  await browser.close();
  if (errors.length) { console.log("ERRORS:\n" + [...new Set(errors)].join("\n")); process.exit(1); }
  console.log("smoke OK");
})();
