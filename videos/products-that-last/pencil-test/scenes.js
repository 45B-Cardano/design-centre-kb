const POSTER = __P:sheet:7__;
const PENCIL = '<svg viewBox="0 0 100 100"><g transform="rotate(45 50 50)"><rect x="38" y="4" width="24" height="12" rx="4" fill="#ec6476"/><rect x="38" y="16" width="24" height="6" fill="#aaa"/><rect x="38" y="22" width="24" height="50" fill="#4455BB"/><path d="M38 72h24l-12 24z" fill="#f2d9b0"/><path d="M45.5 87h9l-4.5 9z" fill="#121314"/></g></svg>';
const put = (e, s) => { Object.assign(e.style, s); return e; };
const SCN = {
  title(sc, d) {
    el(d, "kicker", "45B · CARDANO DESIGN CENTRE", 0.4);
    el(d, "h bigtitle", "The pencil test", sc.lines[0].t - 0.2, "scale");
    put(el(d, "sub2", "Will your product still<br>be here in a year?", sc.lines[1].t), { position: "absolute", left: "120px", top: "520px", fontSize: "76px", lineHeight: "1.2", fontWeight: "700", color: "#aaddaa" });
    put(el(d, "pencil", PENCIL, sc.lines[1].t + 0.3, "scale"), { left: "1380px", top: "470px", width: "360px", height: "360px" });
    return ["", "One honest hour"];
  },
  sheet(sc, d) {
    const L = sc.lines, s = el(d, "sheet", '<div class="hd">Two people, one ticketing app</div>', L[0].t, "fade");
    const row = (c, a, b, t) => el(s, "r " + c, `<span>${a}</span><span>${b}</span>`, t, "fade");
    const ts = [at(sc,1,0.2), at(sc,1,0.47), at(sc,1,0.63), L[2].t + 0.6, at(sc,4,0.05), at(sc,5,0.3), at(sc,6,0.1)];
    const rows = [row("", "Hosting", "€120", ts[0]), row("", "Tools", "€30", ts[1]), row("", "Accountant, legal entity", "€150", ts[2]),
      row("sum", "Bills", "€300", ts[3]), row("time", "Time: 2 × 40 h × €20", "€1,600", ts[4]), row("real", "Real cost", "€1,900", ts[5]),
      row("inc", "Income: 6 venues × €50", "€300", ts[6])];
    const p = el(d, "pencil", PENCIL, L[1].t, "fade");
    moves.push({ el: p, keys: [[0, 1225, 90], ...rows.map((r, i) => [ts[i] - 0.5, 1225, 90 + r.offsetTop - 40])] });
    const reads = [["€300", "in bills, every month", ts[3]], ["+ time", "the line most people leave out", L[3].t + 0.8], ["€1,900", "the real cost, every month", ts[5]],
      ["€300", "earned, every month", at(sc,6,0.7)], ["€0", "for their work", at(sc,7,0.45)]].map(([a, b, t]) => [el(d, "read", `${a}<small>${b}</small>`, t, "scale"), t]);
    reads.forEach(([e], i) => { if (reads[i + 1]) e.outAt = reads[i + 1][1] - 0.4; });
    return ["Every month", "First, the bills", null, "Now, your own time", null, "The real cost", "What they earn", "Both work for free"];
  },
  levels(sc, d) {
    put(el(d, "h t1", "Four levels", sc.lines[0].t), { fontSize: "110px" });
    [["Hobby", "You pay the bills"], ["Break-even", "Income covers the bills"], ["Sustainable", "Bills, and everyone's time"], ["Thriving", "Money left to grow"]].forEach(([n, s], i) => {
      const h = 230 + 100 * i, g = { left: 120 + 430 * i + "px", top: 896 - h + "px", height: h + "px" };
      put(el(d, "lv", `<b>${n}</b>${s}`, sc.lines[i + 1].t), g);
      if (i === 1) put(el(d, "lv here", "", sc.lines[5].t, "fade"), g);
    });
    put(el(d, "pin", "They are here", sc.lines[5].t + 0.3), { top: "490px" });
    return ["Where are they?", "You pay the bills", "Bills covered", "Time covered too", "Room to grow", "Two people, break-even"];
  },
  target(sc, d) {
    put(el(d, "h t1", "To cover their time", sc.lines[0].t), { fontSize: "110px" });
    [["€50 a month", 38], ["€190 a month", 10]].forEach(([p, n], i) => {
      const c = put(el(d, "card", `<div class="p">At ${p}</div><div class="v">${n} venues</div>`, sc.lines[i + 1].t, "scale"), { left: 120 + 865 * i + "px" });
      const g = el(c, "dotsv"); for (let k = 0; k < n; k++) { const x = document.createElement("i"); x.className = "a"; g.appendChild(x); items.push({ el: x, t: at(sc, i + 1, 0.45) + k * 0.03, kind: "scale" }); }
    });
    return ["How many customers?", "38 venues", "Or only 10"];
  },
  grant(sc, d) {
    put(el(d, "h t1", "A grant of €11,400", sc.lines[0].t + 0.4), { fontSize: "110px" });
    put(el(d, "lab", "Counting only the bills", sc.lines[1].t), { top: "300px" });
    put(el(d, "bar", "", at(sc,1,0.4), "grow"), { top: "385px", width: "1680px", background: "#4455BB" });
    put(el(d, "num2", "38 months", at(sc,1,0.6)), { top: "385px", left: "170px", color: "#fff" });
    put(el(d, "lab", "Counting your time too", sc.lines[2].t), { top: "590px" });
    put(el(d, "bar", "", at(sc,2,0.2), "grow"), { top: "675px", width: "265px", background: "#ec6476" });
    put(el(d, "num2", "6 months", at(sc,2,0.35)), { top: "675px", left: "425px", color: "#ec6476" });
    return ["How long does it last?", "38 months?", "Plan with six"];
  },
  close(sc, d) {
    put(el(d, "h t1", "Now it's your turn", sc.lines[0].t), { fontSize: "120px" });
    const g = el(d, "trio"); ["Your bills", "Your time", "Your income"].forEach((x, i) => el(g, "", x, at(sc, 0, 0.35 + 0.2 * i), "scale"));
    el(d, "url", "design.45b.io/pages", sc.lines[1].t + 0.3);
    return ["Write it down", "How far are you?"];
  }
};
