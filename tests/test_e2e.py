"""
End-to-end tests for AMAN Cyber Escape (Nuit de l'Info 2026 — Cyber Escape Challenge).

Runs the real page in headless Chromium with Playwright and plays it like a user.

    pip install -r tests/requirements.txt
    python -m playwright install --with-deps chromium
    python tests/test_e2e.py            # tests ../index.html
    python tests/test_e2e.py --shots    # also saves screenshots in tests/screenshots/

Exit code 0 = all tests passed, 1 = at least one failure.
"""
import sys, os, re, json
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PAGE = Path(next((a for a in sys.argv[1:] if not a.startswith("--")), HERE.parent / "index.html")).resolve()
URL = PAGE.as_uri()
SHOTS = HERE / "screenshots"
TAKE_SHOTS = "--shots" in sys.argv
if TAKE_SHOTS: SHOTS.mkdir(exist_ok=True)

# Correct answers: per level, the 4 phases (Apprendre, Détecter, Protéger, Comprendre)
SOL = {
    0: [("c", "b"), ("c", "b"), ("c", "b"), ("c", "b")],
    1: [("c", "d"), ("c", "ip2"), ("c", "lock"), ("c", "caissier01")],
    2: [("c", "a"), ("c", "sql"), ("c", "prep"), ("c", "nni")],
    3: [("c", "dist"), ("c", "ddos"), ("t", "45.13.0.0/16"), ("c", "botnet")],
    4: [("c", "enc"), ("c", "p3"), ("t", "SAHEL-42"), ("c", "backup")],
}
WRONG = {0: "a", 1: "a", 2: "b", 3: "direct", 4: "spam"}   # a wrong option for phase 1 of each level

results, errors = [], []
cur = ["-"]

def rec(tid, name, ok, detail=""):
    results.append({"id": tid, "name": name, "ok": bool(ok), "detail": str(detail)[:160]})
    print(("PASS" if ok else "FAIL"), tid, name, ("— " + str(detail)[:120]) if detail != "" else "")

def new_page(b, w=1280, h=860, clock=False):
    ctx = b.new_context(viewport={"width": w, "height": h})
    pg = ctx.new_page()
    if clock: pg.clock.install()
    pg.on("pageerror", lambda e: errors.append(f"[{cur[0]}] pageerror {e}"))
    pg.on("console", lambda m: m.type == "error" and "fonts.g" not in m.text and "ERR_" not in m.text
          and errors.append(f"[{cur[0]}] console {m.text}"))
    return ctx, pg

st = lambda pg: pg.evaluate("window.__AMAN__.state()")
txt = lambda pg, sel: pg.inner_text(sel)
def shot(pg, n):
    if TAKE_SHOTS: pg.wait_for_timeout(450); pg.screenshot(path=str(SHOTS / f"{n}.png"), full_page=True)
def choose(pg, o): pg.click(f"[data-opt='{o}']")
def submit(pg): pg.click("#ae-validate")
def node(pg, i): pg.click(f"[data-node='{i}']", force=True)
def login(pg, name="Medn", lang=None):
    pg.goto(URL)
    if lang: pg.click(f"[data-lang={lang}]")
    pg.fill("#ae-name", name); pg.click("#ae-login")
def answer(pg, kind, v):
    if kind == "c": choose(pg, v)
    else:
        if v == "SAHEL-42":
            pg.click("[data-tool=b64]"); pg.click("[data-tool=rot13]")
        pg.fill("#ae-ans", v)
    submit(pg)
def play_level(pg, i, shots_prefix=None):
    node(pg, i); pg.click("#ae-begin")
    for k, (kind, v) in enumerate(SOL[i]):
        if shots_prefix: shot(pg, f"{shots_prefix}_L{i+1}_{k+1}")
        answer(pg, kind, v)
def overflow(pg):
    pg.wait_for_timeout(250)
    return pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")

with sync_playwright() as p:
    b = p.chromium.launch()

    # ===================== A. Static checks: translations & content =====================
    cur[0] = "A"; ctx, pg = new_page(b); pg.goto(URL)
    miss = pg.evaluate("""() => {
      const {T, LEVELS} = window.__AMAN__, out = [];
      for (const lg of ['ar','en']) for (const k in T.fr) {
        if (!(k in T[lg])) out.push(lg+':'+k);
        else if (Array.isArray(T.fr[k]) && T.fr[k].length !== T[lg][k].length) out.push(lg+':'+k+'(len)');
      }
      const walk = (o, path) => {
        if (!o || typeof o !== 'object') return;
        if ('fr' in o) { for (const lg of ['ar','en']) if (o[lg] == null || o[lg] === '') out.push(path+'.'+lg);
                         if (Array.isArray(o.fr)) for (const lg of ['ar','en']) if (!Array.isArray(o[lg]) || o[lg].length !== o.fr.length) out.push(path+'.'+lg+'(len)');
                         return; }
        for (const k in o) if (typeof o[k] === 'object') walk(o[k], path+'.'+k);
      };
      LEVELS.forEach((l,i) => walk(l, 'L'+(i+1)));
      return out;
    }""")
    rec("A01", "Every UI string exists in AR, FR and EN", not [m for m in miss if not m.startswith("L")], miss[:6])
    rec("A02", "Every level text (story, questions, hints, options, lessons) exists in AR, FR and EN", not [m for m in miss if m.startswith("L")], miss[:6])
    shape = pg.evaluate("window.__AMAN__.LEVELS.map(l => l.steps.map(s => s.phase).join(','))")
    rec("A03", "5 levels × 4 phases (learn, detect, protect, understand)", len(shape) == 5 and all(s == "learn,detect,protect,understand" for s in shape), shape)
    hints = pg.evaluate("window.__AMAN__.LEVELS.slice(0,4).every(l => l.steps.every(s => s.hint))")
    rec("A04", "Levels 1–4 have a hint for every phase", hints)
    code = pg.evaluate("window.__AMAN__.FINAL_CODE")
    rec("A05", "Key fragments assemble the final code SAHEL-42", code == "SAHEL-42", code)
    diff = pg.evaluate("window.__AMAN__.LEVELS.map(l => [l.stars, l.pen, l.hintCost])")
    rec("A06", "Difficulty rises: stars 1→5, penalty 10→20, hint cost 0→none",
        [d[0] for d in diff] == [1, 2, 3, 4, 5] and [d[1] for d in diff] == sorted(d[1] for d in diff)
        and [d[2] for d in diff] == [0, 25, 50, 75, None], diff)
    ctx.close()

    # ===================== B. Main path in French + rules =====================
    ctx, pg = new_page(b)
    cur[0] = "B"; pg.goto(URL); shot(pg, "fr_01_login")
    rec("B01", "Page opens on the login screen", pg.query_selector("#ae-name") is not None)
    pg.click("#ae-login")
    rec("B02", "Empty player name is refused", st(pg)["screen"] == "login")
    pg.fill("#ae-name", "Medn"); pg.keyboard.press("Enter"); shot(pg, "fr_02_home")
    s = st(pg)
    rec("B03", "Login with Enter → home, progress 0/5", s["screen"] == "home" and s["player"]["done"] == [])
    pg.click("nav [data-go=map]"); shot(pg, "fr_03_map")
    node(pg, 3)
    rec("B04", "Locked level 4 cannot be opened before level 1", st(pg)["screen"] == "map" and "🔒" in txt(pg, "#ae-toast"))
    rec("B05", "City security starts at 50%", pg.text_content(".ring text").strip() == "50%")
    node(pg, 0); shot(pg, "fr_04_brief")
    v = txt(pg, "#ae-view")
    rec("B06", "Brief L1: 04:00, ★☆☆☆☆, free hints, 4 phases listed", "04:00" in v and "★☆☆☆☆" in v and "gratuits" in v and "Comprendre" in v)
    pg.click("#ae-begin"); shot(pg, "fr_05_learn")
    rec("B07", "Phase 1 'Apprendre' shows the lesson card and phase bar 1/4",
        pg.query_selector(".learn") is not None and "Apprendre" in txt(pg, ".steps .cur") and "1/4" in txt(pg, ".stepcount"))
    submit(pg)
    rec("B08", "Submit without an answer → message, no penalty", "Choisissez" in txt(pg, "#ae-fb") and st(pg)["M"]["sec"] == 100)
    t0 = st(pg)["M"]["left"]; choose(pg, "a"); submit(pg); m = st(pg)["M"]
    rec("B09", "Wrong answer → -10% security, -20 s, message", m["sec"] == 90 and t0 - m["left"] >= 20 and "Mauvaise" in txt(pg, "#ae-fb"), f"sec={m['sec']}")
    pg.click("#ae-hint")
    rec("B10", "Hint is shown (free at level 1)", "« À savoir »" in txt(pg, "#ae-fb"))
    choose(pg, "b"); submit(pg)
    rec("B11", "Correct → phase 2 'Détecter' (2/4)", st(pg)["M"]["step"] == 1 and "Détecter" in txt(pg, ".steps .cur"))
    shot(pg, "fr_06_detect")
    choose(pg, "b"); submit(pg); shot(pg, "fr_07_protect")
    rec("B12", "Phase 3 'Protéger' reached", "Protéger" in txt(pg, ".steps .cur"))
    choose(pg, "b"); submit(pg); shot(pg, "fr_08_understand")
    rec("B13", "Phase 4 'Comprendre' reached", "Comprendre" in txt(pg, ".steps .cur"))
    choose(pg, "b"); submit(pg); shot(pg, "fr_09_win_L1")
    s = st(pg)
    rec("B14", "Level 1 complete after 4 phases → win, fragment SA", s["screen"] == "win" and "SA" in txt(pg, ".gain") and s["player"]["done"] == ["school"])
    sc = s["player"]["scores"]["school"]
    rec("B15", "Level 1 score = 100 + 90 security + time bonus (no hint cost)", 190 < sc <= 240, sc)

    pg.click("[data-brief='1']")
    rec("B16", "'Mission suivante' opens level 2 (★★, hint -25)", "★★☆☆☆" in txt(pg, "#ae-view") and "-25" in txt(pg, "#ae-view"))
    pg.click("#ae-begin")
    choose(pg, "d"); submit(pg)
    rec("B17", "L2 Apprendre: long passphrase is the strongest", st(pg)["M"]["step"] == 1)
    rec("B18", "L2 Détecter shows the brute-force log", "102.164.9.77" in txt(pg, "pre.log"))
    pg.click("#ae-hint"); choose(pg, "ip2"); submit(pg); choose(pg, "lock"); submit(pg)
    choose(pg, "admin"); submit(pg)
    rec("B19", "L2 Comprendre: wrong account rejected", st(pg)["M"]["step"] == 3 and st(pg)["M"]["sec"] == 90)
    choose(pg, "caissier01"); submit(pg)
    s = st(pg)
    rec("B20", "L2 complete, fragment HEL, hint cost 25 deducted", s["screen"] == "win" and "HEL" in txt(pg, ".gain") and s["player"]["scores"]["bank"] <= 150 + 90 + 50 - 25, s["player"]["scores"]["bank"])

    pg.click("[data-brief='2']"); pg.click("#ae-begin")
    choose(pg, "a"); submit(pg); choose(pg, "sql"); submit(pg)
    rec("B21", "L3 Protéger shows the vulnerable query", "SELECT * FROM patients" in txt(pg, "#ae-view"))
    choose(pg, "hide"); submit(pg)
    rec("B22", "L3 wrong fix costs 15%", st(pg)["M"]["sec"] == 85)
    choose(pg, "prep"); submit(pg); choose(pg, "nni"); submit(pg)
    rec("B23", "L3 complete (NNI understood), fragment -4", st(pg)["screen"] == "win" and "-4" in txt(pg, ".gain"))

    pg.click("[data-brief='3']"); pg.click("#ae-begin")
    choose(pg, "dist"); submit(pg)
    rec("B24", "L4 Détecter shows the traffic spike chart", pg.query_selector(".chart .spike") is not None)
    choose(pg, "ddos"); submit(pg); shot(pg, "fr_10_L4_cidr")
    pg.fill("#ae-ans", "45.0.0.0/8"); submit(pg)
    rec("B25", "L4 wrong CIDR 45.0.0.0/8 rejected, answer kept", st(pg)["M"]["step"] == 2 and pg.input_value("#ae-ans") == "45.0.0.0/8")
    pg.fill("#ae-ans", " 45.13.0.0/16 "); pg.press("#ae-ans", "Enter")
    rec("B26", "L4 CIDR 45.13.0.0/16 accepted (spaces, Enter key)", st(pg)["M"]["step"] == 3)
    choose(pg, "botnet"); submit(pg)
    rec("B27", "L4 complete (botnet understood), fragment 2", st(pg)["screen"] == "win" and "2" in txt(pg, ".gain"))
    pg.click("nav [data-go=map]")
    rec("B28", "After 4 levels: city security 95%, 4 fragments", pg.text_content(".ring text").strip() == "95%" and len(pg.query_selector_all(".frag.got")) == 4)

    node(pg, 4); shot(pg, "fr_11_brief_L5")
    v = txt(pg, "#ae-view")
    rec("B29", "L5 brief: ★★★★★, 05:00, no hints", "★★★★★" in v and "05:00" in v and "aucun indice" in v)
    pg.click("#ae-begin"); pg.click("#ae-hint")
    rec("B30", "L5 hint button refuses", "Pas d'indice" in txt(pg, "#ae-fb") and st(pg)["M"]["hints"] == 0)
    choose(pg, "spam"); submit(pg)
    rec("B31", "L5 wrong answer costs 20%", st(pg)["M"]["sec"] == 80)
    choose(pg, "enc"); submit(pg); choose(pg, "p3"); submit(pg)
    pg.click("[data-tool=b64]"); pg.click("[data-tool=rot13]"); shot(pg, "fr_12_L5_decoded")
    rec("B32", "Base64 then ROT13 reveals 'KILL CODE = F1 + F2 + F3 + F4'", txt(pg, "#ae-cipher") == "KILL CODE = F1 + F2 + F3 + F4")
    pg.click("[data-tool=b64]")
    rec("B33", "Invalid Base64 → error message, no crash", "impossible" in txt(pg, "#ae-cipher"))
    pg.fill("#ae-ans", "SAHEL42"); submit(pg)
    rec("B34", "Wrong final code rejected", st(pg)["M"]["step"] == 2)
    pg.fill("#ae-ans", "sahel-42"); submit(pg)
    rec("B35", "Final code (any case) → phase 4", st(pg)["M"]["step"] == 3)
    choose(pg, "backup"); submit(pg); shot(pg, "fr_13_final")
    s = st(pg); v = txt(pg, "#ae-view")
    rec("B36", "Final screen 'Nouakchott est sauvée', 5/5, 5 lessons", s["screen"] == "win" and len(s["player"]["done"]) == 5 and "sauvée" in v and len(pg.query_selector_all(".explain li")) == 5)
    total = s["player"]["total"]
    rec("B37", "Total score = sum of level scores", total == sum(s["player"]["scores"].values()), total)
    pg.click("nav [data-go=map]")
    rec("B38", "Map: 100% and 'sauvée' alert", pg.text_content(".ring text").strip() == "100%" and "sauvée" in txt(pg, "#ae-view"))
    play_level(pg, 0)
    rec("B39", "Replay does not double-count the score", st(pg)["player"]["total"] <= total + 100, st(pg)["player"]["total"])
    pg.click("nav [data-go=lb]"); shot(pg, "fr_14_leaderboard")
    sc = [int(re.sub(r"\D", "", r.query_selector_all("td")[2].inner_text())) for r in pg.query_selector_all("tbody tr")]
    rec("B40", "Leaderboard: player highlighted, sorted", pg.query_selector("tr.me") is not None and sc == sorted(sc, reverse=True), sc)
    pg.click("nav [data-go=profile]"); shot(pg, "fr_15_profile")
    rec("B41", "Profile: 3/3 achievements unlocked", len(pg.query_selector_all(".ach.on")) == 3)
    pg.reload()
    rec("B42", "Progress persists after reload", st(pg)["screen"] == "home" and len(st(pg)["player"]["done"]) == 5)
    pg.click("nav [data-go=profile]"); pg.click("#ae-reset")
    rec("B43", "Reset clears progress", st(pg)["player"]["done"] == [] and st(pg)["player"]["total"] == 0)
    ctx.close()

    # ===================== C. Arabic (RTL) =====================
    cur[0] = "C"; ctx, pg = new_page(b); login(pg, "محمد", lang="ar"); shot(pg, "ar_01_home")
    rec("C01", "Arabic switches the layout to RTL", pg.get_attribute("#aman-escape", "dir") == "rtl" and pg.get_attribute("#aman-escape", "lang") == "ar")
    rec("C02", "Arabic UI texts shown", "احمِ المدينة" in txt(pg, "#ae-view") and "الخريطة" in txt(pg, "#ae-nav"))
    pg.click("nav [data-go=map]"); shot(pg, "ar_02_map")
    rec("C03", "Arabic map labels", "المدرسة" in pg.text_content(".map svg"))
    node(pg, 0); shot(pg, "ar_03_brief")
    rec("C04", "Arabic brief with 4 phases", "تعلّم" in txt(pg, "#ae-view") and "افهم" in txt(pg, "#ae-view"))
    pg.click("#ae-begin"); shot(pg, "ar_04_learn")
    rec("C05", "Arabic phase bar and lesson card", "تعلّم" in txt(pg, ".steps .cur") and "معلومة" in txt(pg, ".learn"))
    choose(pg, "a"); submit(pg)
    rec("C06", "Arabic error message", "إجابة خاطئة" in txt(pg, "#ae-fb"))
    for kind, v in SOL[0]: answer(pg, kind, v)
    rec("C07", "Arabic: level 1 completed", st(pg)["screen"] == "win" and "نجحت المهمة" in txt(pg, "#ae-view"))
    for i in range(1, 5):
        pg.click("nav [data-go=map]"); play_level(pg, i, "ar" if i in (1, 4) else None)
    shot(pg, "ar_05_final")
    rec("C08", "Arabic: whole game (5 levels × 4 phases) playable", len(st(pg)["player"]["done"]) == 5 and "نواكشوط في أمان" in txt(pg, "#ae-view"))
    pg.click("nav [data-go=lb]")
    rec("C09", "Arabic player name shown safely in leaderboard", "محمد" in txt(pg, "tr.me"))
    pg.click("nav [data-go=map]"); node(pg, 3); pg.click("#ae-begin"); choose(pg, "dist"); submit(pg); choose(pg, "ddos"); submit(pg)
    pg.fill("#ae-ans", "45.13.")
    rec("C10", "Technical input stays left-to-right in Arabic", pg.get_attribute("#ae-ans", "dir") == "ltr" and pg.get_attribute("table.data td", "dir") == "ltr"
        and pg.evaluate("getComputedStyle(document.querySelector('table.data td')).direction") == "ltr")
    pg.click("[data-lang=fr]")
    rec("C11", "Switching AR→FR mid-puzzle keeps answer and phase", pg.input_value("#ae-ans") == "45.13." and st(pg)["M"]["step"] == 2 and pg.get_attribute("#aman-escape", "dir") == "ltr")
    pg.click("[data-lang=en]")
    rec("C12", "English UI works", "Protect" in txt(pg, ".steps .cur") and "Submit" in txt(pg, "#ae-validate"))
    pg.fill("#ae-ans", "45.13.*.*"); submit(pg)
    rec("C13", "Alternative CIDR 45.13.*.* accepted", st(pg)["M"]["step"] == 3)
    pg.reload()
    rec("C14", "Language choice persists after reload", st(pg)["lang"] == "en")
    ctx.close()

    cur[0] = "C15"; ctx, pg = new_page(b); login(pg, "Eng", lang="en")
    for i in range(5):
        pg.click("nav [data-go=map]"); play_level(pg, i)
    rec("C15", "English: whole game playable", len(st(pg)["player"]["done"]) == 5 and "Nouakchott is safe" in txt(pg, "#ae-view"))
    ctx.close()

    # ===================== D. Failure & timer =====================
    cur[0] = "D"; ctx, pg = new_page(b); login(pg, "Failer")
    pg.click("nav [data-go=map]"); node(pg, 0); pg.click("#ae-begin")
    n = 0
    while st(pg)["screen"] == "play" and n < 10:
        choose(pg, "a"); submit(pg); n += 1
    shot(pg, "fr_16_fail")
    rec("D01", "L1 fails after 5 errors (security 50%)", st(pg)["screen"] == "fail" and n == 5, n)
    pg.click("#ae-explain")
    rec("D02", "'Voir l'explication' shows the lesson", "Phishing" in txt(pg, "#ae-exp"))
    pg.click("#ae-retry"); m = st(pg)["M"]
    rec("D03", "Retry restarts with full time, 100%, phase 1", m["sec"] == 100 and m["left"] == 240 and m["step"] == 0)
    ctx.close()

    ctx, pg = new_page(b, clock=True); login(pg, "Slow")
    pg.click("nav [data-go=map]"); node(pg, 0); pg.click("#ae-begin")
    pg.clock.run_for(100_000)
    rec("D04", "Timer counts down (100 s → 02:20)", "02:20" in txt(pg, "#ae-timer"), txt(pg, "#ae-timer"))
    pg.clock.run_for(115_000)
    rec("D05", "Timer turns red under 30 s", "low" in pg.get_attribute("#ae-timer", "class"))
    pg.clock.run_for(30_000)
    rec("D06", "Time out → mission failed", st(pg)["screen"] == "fail" and "écoulé" in txt(pg, "#ae-view"))
    pg.clock.run_for(5_000)
    rec("D07", "Timer stops after failure", st(pg)["screen"] == "fail")
    ctx.close()

    # ===================== E. Robustness & security =====================
    cur[0] = "E"; ctx, pg = new_page(b); login(pg, '<img src=x onerror="window.__xss=1">')
    pg.click("nav [data-go=lb]"); pg.wait_for_timeout(300)
    rec("E01", "Player name is HTML-escaped (no XSS)", pg.evaluate("window.__xss") is None and pg.query_selector("tbody img") is None)
    ctx.close()
    ctx, pg = new_page(b); pg.goto(URL)
    for bad in ["{broken json", '{"name":"x","done":"nope"}', "null", "42"]:
        pg.evaluate(f"localStorage.setItem('aman3_player', {json.dumps(bad)})"); pg.reload()
        if st(pg)["screen"] != "login": break
    rec("E02", "Corrupted saved data → falls back to login, no crash", st(pg)["screen"] == "login")
    pg.evaluate("localStorage.setItem('aman3_lang', JSON.stringify('xx'))"); pg.reload()
    rec("E03", "Unknown saved language → falls back to French", st(pg)["lang"] == "fr")
    ctx.close()

    # ===================== F. Mobile (375 px) in AR and FR =====================
    for lg in ["ar", "fr"]:
        cur[0] = f"F-{lg}"; ctx, pg = new_page(b, 375, 812); login(pg, "Mobile", lang=lg)
        over = {"home": overflow(pg)}
        pg.click("nav [data-go=map]"); over["map"] = overflow(pg)
        for i in range(5):
            node(pg, i); over[f"brief{i+1}"] = overflow(pg); pg.click("#ae-begin")
            for k, (kind, v) in enumerate(SOL[i]):
                over[f"L{i+1}p{k+1}"] = overflow(pg)
                if lg == "ar" and i in (2, 4) and k == 1: shot(pg, f"mobile_{lg}_L{i+1}")
                answer(pg, kind, v)
            over[f"win{i+1}"] = overflow(pg); pg.click("nav [data-go=map]")
        pg.click("nav [data-go=lb]"); over["lb"] = overflow(pg)
        pg.click("nav [data-go=profile]"); over["profile"] = overflow(pg)
        bad = {k: v for k, v in over.items() if v > 2}
        rec(f"F-{lg}-1", f"Mobile 375px ({lg.upper()}): no horizontal overflow on {len(over)} screens", not bad, bad or "OK")
        rec(f"F-{lg}-2", f"Mobile ({lg.upper()}): whole game playable", len(st(pg)["player"]["done"]) == 5)
        ctx.close()

    # ===================== H. Nouakchott heritage =====================
    cur[0] = "H"; ctx, pg = new_page(b); pg.goto(URL)
    hmiss = pg.evaluate("""() => { const out=[]; for (const [k,h] of Object.entries(window.__AMAN__.HERITAGE))
        for (const f of ['title','text']) for (const lg of ['ar','fr','en']) if (!h[f] || !h[f][lg]) out.push(k+'.'+f+'.'+lg);
        for (const p of window.__AMAN__.POIS) for (const lg of ['ar','fr','en']) if (!p.name[lg]) out.push('poi.'+p.k+'.'+lg);
        return out; }""")
    nh = pg.evaluate("Object.keys(window.__AMAN__.HERITAGE).length")
    rec("H01", f"{nh} heritage cards + map landmarks fully translated (AR/FR/EN) with sources", not hmiss and nh >= 8
        and pg.evaluate("Object.values(window.__AMAN__.HERITAGE).every(h => h.src)"), hmiss[:5])
    pg.fill("#ae-name", "Heritage"); pg.click("#ae-login")
    first = txt(pg, "#ae-hcar .hhead b")
    rec("H02", "Home shows a 'Le saviez-vous ?' heritage card (1/8)", "Le saviez-vous" in txt(pg, "#ae-hcar") and "1/8" in txt(pg, "#ae-hcar"), first)
    pg.click("[data-hnav='1']"); second = txt(pg, "#ae-hcar .hhead b")
    pg.click("[data-hnav='-1']"); pg.click("[data-hnav='-1']")
    rec("H03", "Carousel next/previous cycles through the facts", second != first and "8/8" in txt(pg, "#ae-hcar"), f"{first} → {second}")
    pg.click("nav [data-go=map]")
    svg = pg.text_content(".nkmap svg")
    rec("H04", "Map shows the Atlantic, real districts, roads and water pipeline",
        all(w in svg for w in ["Océan Atlantique", "Tevragh-Zeina", "Ksar", "Sebkha", "El Mina", "Arafat", "Gamal Abdel Nasser", "Aftout Es-Saheli", "Oumtounsy"]))
    rec("H05", "Map shows 5 clickable heritage landmarks", len(pg.query_selector_all(".nkmap [data-poi]")) == 5)
    pg.click("[data-poi='port']", force=True)
    rec("H06", "Clicking the fishing-port landmark opens its heritage card", "Port de pêche artisanale" in txt(pg, "#ae-toast") and "pirogues" in txt(pg, "#ae-toast"))
    pg.focus("[data-poi='saudi']"); pg.keyboard.press("Enter")
    rec("H07", "Landmarks work with the keyboard (Enter)", "Mosquée saoudienne" in txt(pg, "#ae-toast"))
    node(pg, 0)
    rec("H08", "Mission brief shows its heritage card", pg.query_selector("#ae-view .heritage") is not None and "Musée national" in txt(pg, ".heritage"))
    pg.click("#ae-begin")
    for kind, v in SOL[0]: answer(pg, kind, v)
    rec("H09", "Winning a mission unlocks a heritage card", "Carte patrimoine débloquée" in txt(pg, "#ae-view") and "Musée national" in txt(pg, ".unlock"))
    pg.click("nav [data-go=map]"); play_level(pg, 1)
    pg.click("nav [data-go=profile]")
    on = len(pg.query_selector_all(".acard.on"))
    pg.click(".acard.on >> nth=1")
    rec("H10", "Profile album: 2 of 5 cards unlocked, clicking one shows it", on == 2 and "Ksar" in txt(pg, "#ae-albumcard"), on)
    pg.click("[data-lang=ar]"); pg.click("nav [data-go=map]")
    rec("H11", "Arabic: map districts and landmarks in Arabic", "تفرغ زينة" in pg.text_content(".nkmap svg") and "ميناء الصيد" in pg.text_content(".nkmap svg"))
    pg.click("[data-poi='maroc']", force=True)
    rec("H12", "Arabic heritage card ('هل تعلم؟')", "هل تعلم" in txt(pg, "#ae-toast") and "المسجد المغربي" in txt(pg, "#ae-toast"))
    shot(pg, "ar_heritage_map")
    ctx.close()

    # ===================== G. Embedding inside a host app =====================
    cur[0] = "G"
    src = PAGE.read_text(encoding="utf-8")
    style = src[src.index("<style>"):src.index("</style>") + 8]
    embed = src[src.index("<!-- ============ EMBED START"):src.index("<!-- ============ EMBED END")]
    script = src[src.rindex("<script>"):src.rindex("</script>") + 9]
    host = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{{font-family:serif;background:#fff}} h1{{color:rgb(200,0,0)}} .btn{{color:rgb(0,128,0)}}</style>{style}</head>
    <body><h1 id="ht">Musée des Réussites</h1><a class="btn" id="hb" href="#">Accueil</a><section>{embed}</section>
    <script>window.AMAN_CONFIG={{hostName:{{ar:"متحف الإنجازات",fr:"Musée des Réussites",en:"Museum of Achievements"}}}};</script>{script}</body></html>"""
    hp = HERE / "_host_test.html"; hp.write_text(host, encoding="utf-8")
    ctx, pg = new_page(b); pg.goto(hp.as_uri()); pg.fill("#ae-name", "Host"); pg.click("#ae-login"); shot(pg, "embedded")
    rec("G01", "Embedded: host app name shown", "Musée des Réussites" in txt(pg, ".ctx"))
    pg.click("[data-lang=ar]")
    rec("G02", "Embedded: host name translated in Arabic", "متحف الإنجازات" in txt(pg, ".ctx"))
    rec("G03", "Embedded: host styles untouched & host page stays LTR",
        pg.evaluate("getComputedStyle(document.getElementById('ht')).color") == "rgb(200, 0, 0)"
        and pg.evaluate("getComputedStyle(document.getElementById('hb')).color") == "rgb(0, 128, 0)"
        and pg.evaluate("document.documentElement.dir") in ("", "ltr"))
    pg.click("nav [data-go=map]"); play_level(pg, 0)
    rec("G04", "Embedded: game fully playable inside host page", st(pg)["screen"] == "win")
    ctx.close(); hp.unlink()
    b.close()

rec("Z01", "No JavaScript errors during the whole run", not errors, errors[:5])
passed = sum(r["ok"] for r in results)
print(f"\n{passed}/{len(results)} tests passed")
(HERE / "results.json").write_text(json.dumps({"passed": passed, "total": len(results), "results": results, "errors": errors}, ensure_ascii=False, indent=1), encoding="utf-8")
sys.exit(0 if passed == len(results) else 1)
