const POSTER = __P:intro:3__;
const TITLES = ["Good products still close","What is sustainable?","Who pays, and for what?","Four ways to get there","Follow one fee","Design the ask","Test before you build","Not only about money","Your one-page plan"];
// title, subheading, chips [text, line, fraction of the line, kind], captions per line
const SEC = {
  s1: ["Good products still close", "Used, and still without income", [["Closing",2,0.4,"warn"],["Changing course",2,0.5,"warn"],["Users: yes",3,0.0,"good"],["Income: no",3,0.6,"warn"]], ["Section 1","Good products still close","Not for lack of users","Use is not income"]],
  s2: ["What does “sustainable” mean for you?", "Count your own time", [["Hobby",2,0.0],["Break-even",2,0.2],["Sustainable",2,0.45,"good"],["Thriving",2,0.75,"good"],["The pencil test",3,0.05]], ["Section 2","Sustainable, for you","Four levels","The pencil test"]],
  s3: ["Who pays, and for what?", "Utility out, value back", [["Infrastructure",2,0.3],["Product",2,0.42],["Service",2,0.5],["Users",2,0.58],["7 models: fits, breaks",3,0.2,"good"]], ["Section 3","Who pays, and for what?","Value has to flow back","Seven models compared"]],
  s4: ["Four ways to get there", "From people on our calls", [["Find revenue first",2,0.0],["Build what earns soonest",2,0.3],["Share the fee",2,0.58],["Learn it together",2,0.8]], ["Section 4","Four ways to get there","Pick your path","From our calls"]],
  s5: ["Follow one fee", "100 ADA, five possible earners", [["The network: always",2,0.25,"good"],["Everyone else: by design",2,0.5]], ["Section 5","Follow one fee","Who earns?"]],
  s6: ["Design the ask", "Asking is an interface", [["Easy to see",3,0.0],["Right after the value",3,0.25],["A suggested amount",3,0.5],["What it pays for",3,0.75]], ["Section 6","Design the ask","Money needs design too","How to ask well"]],
  s7: ["Test it before you build it", "A guess, until someone pays", [["Show a price",3,0.0],["Open a fake door",3,0.3],["Sell it early",3,0.6]], ["Section 7","Test it before you build","A guess, until paid","Three cheap tests"]],
  s8: ["Lasting is not only about money", "Habits that keep you going", [["Lower the bills",2,0.0],["Share what is costly",2,0.2],["Easy to switch suppliers",2,0.45],["Plan a good ending",2,0.75]], ["Section 8","Not only about money","Spend less, last longer"]],
  s9: ["Your one-page plan", "Copy it, fill it in", [["With your team",2,0.15],["Leave blanks",2,0.45],["Blanks are next steps",2,0.7,"good"]], ["Section 9","Your one-page plan","One hour, one page"]],
};
const SCN = {
  intro(sc, d) {
    const L = sc.lines, out = [];
    el(d, "kicker", "45B · CARDANO DESIGN CENTRE", 0.4);
    out.push(el(d, "h bigtitle", "Products that last", L[0].t - 0.2, "scale"));
    const q = el(d, "qrow"); [["After the grant?",1,0.3],["Our calls",2,0.35],["Wider research",2,0.75]].forEach(([x, l, f]) => out.push(el(q, "q", x, at(sc, l, f))));
    out.forEach(e => e.outAt = L[3].t - 0.3);
    const g = el(d, "grid9"); TITLES.forEach((n, i) => el(g, "cell", `<b>${i + 1}</b><span>${n}</span>`, L[3].t + 0.15 * i));
    return ["", "After the grant?", "Calls and research", "Nine sections"];
  },
  outro(sc, d) {
    const h = el(d, "h bigtitle", "Pick your section", sc.lines[0].t, "scale"); h.outAt = sc.lines[1].t - 0.2;
    el(d, "where", '<div class="h" style="font-size:100px">Give feedback on<br>real projects</div><div class="pill">Sign up</div><div class="url">design.45b.io/interventions</div>', sc.lines[1].t + 0.2, "scale").style.top = "200px";
    return ["Start where it hurts", "A few minutes each"];
  }
};
for (const k in SEC) SCN[k] = (sc, d) => {
  const [title, sub, chips, cap] = SEC[k], L = sc.lines, s = el(d, "sec"), top = el(s, "top");
  el(top, "num", k.slice(1), L[0].t - 0.15, "scale");
  const w = el(top, "ti"); el(w, "h stitle", title, L[1].t - 0.1); el(w, "sub", sub, L[1].t + L[1].d * 0.6);
  const c = el(s, "chips"); chips.forEach(([x, l, f, kind]) => el(c, "chip " + (kind || ""), x, at(sc, l, f), "scale"));
  return cap;
};
