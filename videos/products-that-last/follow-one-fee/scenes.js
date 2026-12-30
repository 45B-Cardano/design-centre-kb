const POSTER = __P:rows:4__;
const put = (e, s) => { Object.assign(e.style, s); return e; };
const SCN = {
  title(sc, d) {
    el(d, "kicker", "45B · CARDANO DESIGN CENTRE", 0.4);
    el(d, "h bigtitle", "Follow one fee", sc.lines[0].t - 0.2, "scale");
    put(el(d, "two", "Someone swaps 100 ADA.<br><span style='color:#aaddaa'>Who earns?</span>", sc.lines[1].t + 0.2), { top: "520px" });
    return ["", "Who earns?"];
  },
  rows(sc, d) {
    el(d, "swap", "A swap of 100 ADA", sc.start + 0.1, "fade");
    el(d, "rail", "", sc.start + 0.1, "fade");
    const W = [["yes", "The network", "Yes, automatically"], ["", "The app", "Only if it adds a fee"], ["", "The wallet", "Only if a fee is added or shared"],
               ["", "The data service", "Only if someone buys a plan"], ["no", "Whoever taught the user", "Almost never"]];
    const y = i => 210 + 134 * i;
    W.forEach(([c, n, s], i) => put(el(d, "who " + c, `${n}<span>${s}</span>`, sc.lines[i].t), { top: y(i) + "px" }));
    moves.push({ el: el(d, "coin", "A", sc.start + 0.2, "fade"), keys: [[0, 130, 85], ...W.map((_, i) => [sc.lines[i].t - 0.3, 130, y(i) + 8])] });
    return ["The network", "The app", "The wallet", "The data", "The teacher"];
  },
  close(sc, d) {
    const a = put(el(d, "two", "<b>1</b>is automatic", sc.lines[0].t), { top: "220px" }), b = put(el(d, "two", "<b>4</b>are design decisions", at(sc,0,0.45)), { top: "480px" });
    const z = put(el(d, "h mid", "0 ADA", sc.lines[1].t + 0.2, "scale"), { fontSize: "300px" });
    a.outAt = b.outAt = sc.lines[1].t - 0.2; z.outAt = sc.lines[2].t - 0.2;
    put(el(d, "h mid", "Who decides where<br>the money goes?", sc.lines[2].t + 0.2, "scale"), { fontSize: "120px" });
    put(el(d, "mid", "design.45b.io/pages", sc.lines[2].t + 1.6), { top: "640px", fontSize: "56px", fontWeight: "700", color: "#aaddaa" });
    return ["A design decision", "Nobody decides? Zero.", "In your product?"];
  }
};
