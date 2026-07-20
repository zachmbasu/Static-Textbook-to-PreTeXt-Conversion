"""Exercises 1C (GST), 1D (Ratio and proportion), 1E (Dividing quantities in
given ratios) and 1F (Unitary method).

Ratio answers use one numerical box per term rather than a single "a:b" box:
Maxima reads ':' as assignment, so a colon cannot be typed into an algebraic
input. Separate boxes also let the marking distinguish "equivalent but not
simplified" and "right numbers, wrong order" from a genuinely wrong ratio.
"""

from stackgen import Q, num, mcq, chain, PRT, Node
from qhelp import nq, nq2, TOL, TOL_TIGHT, TOL_WHOLE

EX_CF = []
A = EX_CF.append


def ratio2(label, name, vars, text, gf, note, t1="t1", t2="t2", design="",
           extra_nodes=None, extra_fbvars="", tests_extra=None):
    """Two-term ratio in simplest form, marked with order and simplification checks."""
    nodes = [
        Node(test="AlgEquiv", sans="[ans1,ans2]", tans=f"[{t1},{t2}]",
             desc="Simplest form, correct order", quiet=0,
             tscore="1", tnext=-1, tnote="prt1-correct",
             fscore="0", fnext=1, fnote="prt1-0-F"),
    ]
    nodes += (extra_nodes or [])
    base = len(nodes)
    nodes += [
        Node(test="AlgEquiv", sans="equiv_ok", tans="true",
             desc="Equivalent but not in simplest form", quiet=1,
             tscore="0", tnext=-1, tnote="prt1-notsimplest",
             tfb="<p>That ratio is <em>equivalent</em>, but not in simplest form. "
                 "Divide both terms by their highest common factor.</p>",
             fscore="0", fnext=base + 1, fnote=f"prt1-{base}-F"),
        Node(test="AlgEquiv", sans="swapped_ok", tans="true",
             desc="Correct terms, wrong order", quiet=1,
             tscore="0", tnext=-1, tnote="prt1-order",
             tfb="<p>Right numbers, wrong order. \\(a:b\\) is not the same as "
                 "\\(b:a\\) &mdash; follow the order named in the question.</p>",
             fscore="0", fnext=-1, fnote="prt1-wrong",
             ffb="<p>Not correct. Put both quantities in the same units if needed, "
                 "then divide each term by their highest common factor.</p>"),
    ]
    body = (text.rstrip()
            + "\n<div><p>[[input:ans1]] : [[input:ans2]]</p></div>"
              "\n<div><p>[[validation:ans1]] [[validation:ans2]] "
              "[[feedback:prt1]]</p></div>")
    fbv = (f"equiv_ok : is(equal(ans1*{t2}, ans2*{t1}));\n"
           f"swapped_ok : is([ans1,ans2] = [{t2},{t1}]);")
    if extra_fbvars:
        fbv += "\n" + extra_fbvars
    tests = [("Simplest form", {"ans1": t1, "ans2": t2},
              [("prt1", 1, "prt1-correct")])]
    tests += (tests_extra or [])
    tests += [("Reversed order", {"ans1": t2, "ans2": t1},
               [("prt1", 0, "prt1-order")]),
              ("Wrong ratio", {"ans1": f"ev({t1}+3,simp)", "ans2": f"ev({t2}+7,simp)"},
               [("prt1", 0, "prt1-wrong")])]
    return Q(label=label, name=name, vars=vars, text=body, gf=gf, note=note,
             design=design,
             inputs=[num("ans1", t1, boxsize=6), num("ans2", t2, boxsize=6)],
             prts=[PRT(name="prt1", nodes=nodes, fbvars=fbv)],
             tests=tests)


# ====================================================================== 1C ===

A(nq(
    "ex1c-01-find-ten-percent",
    "Exercise 1C Q1 - Finding 10% of an amount",
    vars="""amt : (500+rand(4999500))/100;    /* $5.00 .. $50000.00 */
ta1 : float(round(100*amt/10)/100);
w_mult : float(amt*10);""",
    text=r"""<p>Find \( 10\% \) of \( \${@amt@} \), to the nearest cent.</p>""",
    gf=r"""<p>\(10\% = \frac{10}{100} = \frac{1}{10}\), so finding 10% is the same as
dividing by 10:</p>
\[ {@amt@} \div 10 = {@ta1@} \]""",
    note=r"\( 10\%\text{ of }{@amt@} = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_mult", "<p>You multiplied by 10. Finding 10% means <em>dividing</em> "
                     "by 10.</p>", "multiplied")],
))

A(nq(
    "ex1c-02-gst-payable",
    "Exercise 1C Q2 - GST payable on a bill",
    vars="""amt : (5000+rand(150000))/100;
ta1 : float(round(100*amt/10)/100);
w_div11 : float(round(100*amt/11)/100);
w_total : float(round(100*amt*1.1)/100);""",
    text=r"""<p>Find the GST payable on a bill of \( \${@amt@} \) (this price does not
yet include GST). Give your answer <strong>to the nearest cent</strong>.</p>""",
    gf=r"""\[ \text{Amount of GST} = \frac{\text{cost without GST}}{10}
   = \frac{ {@amt@} }{10} = {@ta1@} \]""",
    note=r"\( \text{GST on }{@amt@} = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_div11", "<p>Dividing by 11 applies when the price <em>already "
                      "includes</em> GST. This one does not, so divide by 10.</p>",
           "divby11"),
          ("w_total", "<p>That is the total including GST. The question asks for the "
                      "GST alone.</p>", "gavetotal")],
))

A(nq(
    "ex1c-03-price-after-gst",
    "Exercise 1C Q3 - Price after GST has been added",
    vars="""amt : 100+rand(9900);
gst : float(amt/10);
ta1 : float(amt*1.1);
w_gst : gst;
w_minus : float(amt-gst);""",
    text=r"""<p>An item is worth \( \${@amt@} \) without GST. Find the price after GST
has been added.</p>""",
    gf=r"""\[ \text{GST} = \frac{ {@amt@} }{10} = {@gst@} \qquad
{@amt@} + {@gst@} = {@ta1@} \]
<p>Equivalently, multiply the original cost by 1.1.</p>""",
    note=r"\( {@amt@}\times 1.1 = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_gst", "<p>That is the GST alone; add it to the original price.</p>",
           "gstonly"),
          ("w_minus", "<p>GST is added, so the total must be larger.</p>", "subtracted")],
))

A(nq(
    "ex1c-04-computer-without-gst",
    "Exercise 1C Q4 - Cost without GST from an advertised price",
    vars="""base : (5000+rand(495000))/100;
withgst : float(round(100*base*1.1)/100);
ta1 : float(round(100*withgst/1.1)/100);
w_div10 : float(round(100*withgst/10)/100);
w_off10 : float(round(100*withgst*0.9)/100);""",
    text=r"""<p>A computer is advertised for \( \${@withgst@} \) including GST. How much
would the computer have cost without GST, <strong>to the nearest cent</strong>?</p>""",
    gf=r"""\[ \text{cost without GST} = \frac{\text{cost with GST}}{1.1}
   = \frac{ {@withgst@} }{1.1} = {@ta1@} \]""",
    note=r"\( {@withgst@}/1.1 = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_off10", "<p>Taking 10% off does not undo adding 10%, because the two "
                      "percentages are of different amounts. Divide by 1.1.</p>",
           "tookoff10"),
          ("w_div10", "<p>Dividing by 10 gives the GST, not the original price.</p>",
           "divby10")],
))

A(nq(
    "ex1c-05-car-gst-included",
    "Exercise 1C Q5 - GST included in an advertised car price",
    vars="""withgst : (100000+rand(4900000))/100;
ta1 : float(round(100*withgst/11)/100);
w_div10 : float(round(100*withgst/10)/100);
w_base : float(round(100*withgst/1.1)/100);""",
    text=r"""<p>What is the amount of the GST that has been added if the price of a car
is advertised as \( \${@withgst@} \) including GST? Give your answer
<strong>to the nearest cent</strong>.</p>""",
    gf=r"""\[ \text{Amount of GST} = \frac{\text{cost with GST}}{11}
   = \frac{ {@withgst@} }{11} = {@ta1@} \]""",
    note=r"\( {@withgst@}/11 = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_div10", "<p>Divide by 10 only when the price <em>excludes</em> GST. "
                      "This one includes it, so divide by 11.</p>", "divby10"),
          ("w_base", "<p>That is the pre-GST price, not the GST.</p>", "gavebase")],
))

A(nq2(
    "ex1c-06-gas-bill-before-and-gst",
    "Exercise 1C Q6 - Price before GST and the GST paid",
    design="Both parts come from the same inclusive figure, and the two rules "
           "(divide by 1.1, divide by 11) are exactly what students confuse, so "
           "each part diagnoses the other's rule.",
    vars="""base : (5000+rand(20000))/100;
withgst : float(round(100*base*1.1)/100);
tabefore : float(round(100*withgst/1.1)/100);
tagst : float(round(100*withgst/11)/100);
w_div11 : float(round(100*withgst/11)/100);
w_div10 : float(round(100*withgst/10)/100);""",
    text=r"""<p>A gas bill is \( \${@withgst@} \) after GST is added. Give both answers
<strong>to the nearest cent</strong>.</p>""",
    gf=r"""\[ \text{Price before GST} = \frac{ {@withgst@} }{1.1} = {@tabefore@} \]
\[ \text{GST paid} = \frac{ {@withgst@} }{11} = {@tagst@} \]
<p>Check: \({@tabefore@} + {@tagst@} = {@withgst@}\).</p>""",
    note=r"\( {@withgst@}: {@tabefore@} + {@tagst@} \)",
    parts=[
        dict(prompt="What was the price before GST was added?", ta="tabefore",
             prefix="$ ",
             misc=[("w_div11", "<p>Dividing by 11 gives the <em>GST</em>. To recover "
                               "the original price, divide by 1.1.</p>", "divby11")],
             generic="<p>Not correct. Divide the inclusive price by 1.1.</p>"),
        dict(prompt="How much GST must be paid?", ta="tagst", prefix="$ ",
             misc=[("w_div10", "<p>Divide by 10 only when the price excludes GST. "
                               "Here it is included, so divide by 11.</p>", "divby10")],
             generic="<p>Not correct. When the price includes GST, the GST is that "
                     "price divided by 11.</p>"),
    ],
))

A(nq2(
    "ex1c-07-car-gst-and-pregst",
    "Exercise 1C Q7 - GST on a car and its pre-GST price",
    vars="""withgst : (500000+rand(5000000))/100;
tagst : float(round(100*withgst/11)/100);
tabase : float(round(100*withgst/1.1)/100);
w_div10 : float(round(100*withgst/10)/100);""",
    text=r"""<p>A car sold for \( \${@withgst@} \), a price that includes GST. Give both
answers <strong>to the nearest cent</strong>.</p>""",
    gf=r"""\[ \text{GST} = \frac{ {@withgst@} }{11} = {@tagst@} \]
\[ \text{Pre-GST price} = \frac{ {@withgst@} }{1.1} = {@tabase@} \]""",
    note=r"\( {@withgst@}: \text{GST }{@tagst@} \)",
    parts=[
        dict(prompt="How much was the GST on the car?", ta="tagst", prefix="$ ",
             misc=[("w_div10", "<p>The price includes GST, so divide by 11 rather "
                               "than 10.</p>", "divby10")],
             generic="<p>Not correct. Divide the inclusive price by 11.</p>"),
        dict(prompt="What was the pre-GST price of the car?", ta="tabase", prefix="$ ",
             generic="<p>Not correct. Divide the inclusive price by 1.1.</p>"),
    ],
))

A(nq(
    "ex1c-08-camera-gst",
    "Exercise 1C Q8 - GST contained in a camera price",
    vars="""withgst : (50000+rand(500000))/100;
ta1 : float(round(100*withgst/11)/100);
w_div10 : float(round(100*withgst/10)/100);""",
    text=r"""<p>Chris buys a camera for \( \${@withgst@} \), including GST. How much of
this price is GST, <strong>to the nearest cent</strong>?</p>""",
    gf=r"""\[ \text{Amount of GST} = \frac{ {@withgst@} }{11} = {@ta1@} \]""",
    note=r"\( {@withgst@}/11 = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_div10", "<p>The price already includes GST, so divide by 11.</p>",
           "divby10")],
))

A(Q(
    label="ex1c-09-compare-gst-inclusive-exclusive",
    name="Exercise 1C Q9 - Comparing a GST-inclusive with a GST-exclusive price",
    design="The whole point is that the two advertised prices are not directly "
           "comparable until both include GST. Prices are chosen so neither option "
           "always wins, and so the two totals are never equal.",
    vars="""incl : 5*(100+rand(120));               /* already includes GST */
excl : 5*(80+rand(120));                /* GST still to be added */
totalB : float(round(100*excl*1.1)/100);
totalB : if is(equal(totalB,incl)) then float(totalB+5) else totalB;
tachoice : if is(incl < totalB) then 1 else 2;
tasave : float(round(100*abs(incl-totalB))/100);
lblA : sconcat("the $", string(incl), " mower (GST included)");
lblB : sconcat("the $", string(excl), " mower (GST to be added)");
opts : [[1, is(equal(tachoice,1)), lblA], [2, is(equal(tachoice,2)), lblB]];""",
    text=r"""<p>John sees a lawn mower advertised for \( \${@incl@} \), including GST.
He then sees another lawn mower for \( \${@excl@} \) which has not as yet had GST
added.</p>
<div><p>Which lawn mower should he buy? [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<div><p>How much will he save? $ [[input:ans2]] [[validation:ans2]] [[feedback:prt2]]</p></div>""",
    gf=r"""<p>The two advertised prices cannot be compared directly, because one
already includes GST and the other does not. Put both on the same footing:</p>
\[ \text{Second mower with GST} = {@excl@} \times 1.1 = {@totalB@} \]
<p>Comparing \(\${@incl@}\) with \(\${@totalB@}\), the saving is</p>
\[ \left| {@incl@} - {@totalB@} \right| = {@tasave@} \]
<p>Always compare like with like: add GST to the exclusive price before deciding.</p>""",
    note=r"\( {@incl@} \text{ vs } {@totalB@} \)",
    inputs=[mcq("ans1", "opts", type="radio"), num("ans2", "tasave")],
    prts=[
        chain("prt1", "AlgEquiv", "", ta="tachoice", sans="ans1",
              generic="<p>Not correct. Add GST to the second price first &mdash; only "
                      "then are the two prices comparable.</p>"),
        chain("prt2", "NumAbsolute", TOL, ta="tasave", sans="ans2",
              misconceptions=[
                  ("ev(abs(incl-excl),simp)",
                   "<p>You compared the two <em>advertised</em> prices. One of them "
                   "still needs GST added before the comparison is fair.</p>",
                   "noGSTadded")],
              generic="<p>Not correct. Work out what each mower really costs, then "
                      "take the difference.</p>"),
    ],
    tests=[
        ("Both correct", {"ans1": "tachoice", "ans2": "tasave"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct")]),
        ("Compared advertised prices", {"ans1": "tachoice",
                                        "ans2": "ev(abs(incl-excl),simp)"},
         [("prt1", 1, "prt1-correct"), ("prt2", 0, "prt2-noGSTadded")]),
        ("Wrong choice", {"ans1": "ev(3-tachoice,simp)", "ans2": "tasave"},
         [("prt1", 0, "prt1-wrong"), ("prt2", 1, "prt2-correct")]),
    ],
))

# ====================================================================== 1D ===

A(Q(
    label="ex1d-01-rolls-ratios",
    name="Exercise 1D Q1 - Ratios of two kinds of roll",
    design="Three parts share one shopping basket. Part c uses the total rather "
           "than the other kind, which is the step students most often miss, so it "
           "gets its own diagnostic against the part-to-part answer.",
    vars="""w : 5+rand(20);      /* wholemeal */
s : 5+rand(20);      /* sourdough */
tot : w+s;
gws : gcd(w,s);   aw : w/gws;   as : s/gws;
gwt : gcd(w,tot); bw : w/gwt;   bt : tot/gwt;""",
    text=r"""<p>A shopper buys \( {@w@} \) wholemeal rolls and \( {@s@} \) sourdough
rolls. Give each ratio in <strong>simplest form</strong>.</p>
<div><p><strong>a</strong>&nbsp; wholemeal to sourdough:
[[input:ans1]] : [[input:ans2]] [[validation:ans1]] [[validation:ans2]] [[feedback:prt1]]</p></div>
<div><p><strong>b</strong>&nbsp; sourdough to wholemeal:
[[input:ans3]] : [[input:ans4]] [[validation:ans3]] [[validation:ans4]] [[feedback:prt2]]</p></div>
<div><p><strong>c</strong>&nbsp; wholemeal to the total number of rolls:
[[input:ans5]] : [[input:ans6]] [[validation:ans5]] [[validation:ans6]] [[feedback:prt3]]</p></div>""",
    gf=r"""<p>There are \({@w@}\) wholemeal, \({@s@}\) sourdough and
\({@w@}+{@s@} = {@tot@}\) rolls altogether.</p>
\[ \textbf{a}\quad {@w@} : {@s@} = {@aw@} : {@as@} \]
\[ \textbf{b}\quad {@s@} : {@w@} = {@as@} : {@aw@} \]
\[ \textbf{c}\quad {@w@} : {@tot@} = {@bw@} : {@bt@} \]
<p>Parts <strong>a</strong> and <strong>b</strong> show that order matters. Part
<strong>c</strong> is a <em>part-to-whole</em> ratio &mdash; the second term is the
total, not the other kind of roll.</p>""",
    note=r"\( {@w@}:{@s@},\ \text{tot }{@tot@} \)",
    grade="3",
    inputs=[num("ans1", "aw", boxsize=6), num("ans2", "as", boxsize=6),
            num("ans3", "as", boxsize=6), num("ans4", "aw", boxsize=6),
            num("ans5", "bw", boxsize=6), num("ans6", "bt", boxsize=6)],
    prts=[
        PRT(name="prt1", fbvars="eq1 : is(equal(ans1*as, ans2*aw));", nodes=[
            Node(test="AlgEquiv", sans="[ans1,ans2]", tans="[aw,as]",
                 desc="wholemeal:sourdough simplified", quiet=0,
                 tscore="1", tnext=-1, tnote="prt1-correct",
                 fscore="0", fnext=1, fnote="prt1-0-F"),
            Node(test="AlgEquiv", sans="eq1", tans="true",
                 desc="equivalent but unsimplified", quiet=1,
                 tscore="0", tnext=-1, tnote="prt1-notsimplest",
                 tfb="<p>Equivalent, but not in simplest form &mdash; divide both "
                     "terms by their highest common factor.</p>",
                 fscore="0", fnext=-1, fnote="prt1-wrong",
                 ffb="<p>Not correct. Count the wholemeal rolls first, then the "
                     "sourdough, and cancel any common factor.</p>"),
        ]),
        PRT(name="prt2", fbvars="eq2 : is(equal(ans3*aw, ans4*as));", nodes=[
            Node(test="AlgEquiv", sans="[ans3,ans4]", tans="[as,aw]",
                 desc="sourdough:wholemeal simplified", quiet=0,
                 tscore="1", tnext=-1, tnote="prt2-correct",
                 fscore="0", fnext=1, fnote="prt2-0-F"),
            Node(test="AlgEquiv", sans="[ans3,ans4]", tans="[aw,as]",
                 desc="repeated part a", quiet=1,
                 tscore="0", tnext=-1, tnote="prt2-sameasa",
                 tfb="<p>That is the same ratio as part <strong>a</strong>. Here "
                     "sourdough is named first, so it comes first.</p>",
                 fscore="0", fnext=2, fnote="prt2-1-F"),
            Node(test="AlgEquiv", sans="eq2", tans="true",
                 desc="equivalent but unsimplified", quiet=1,
                 tscore="0", tnext=-1, tnote="prt2-notsimplest",
                 tfb="<p>Equivalent, but not in simplest form.</p>",
                 fscore="0", fnext=-1, fnote="prt2-wrong",
                 ffb="<p>Not correct. Sourdough is named first in this part.</p>"),
        ]),
        PRT(name="prt3", fbvars="eq3 : is(equal(ans5*bt, ans6*bw));", nodes=[
            Node(test="AlgEquiv", sans="[ans5,ans6]", tans="[bw,bt]",
                 desc="wholemeal:total simplified", quiet=0,
                 tscore="1", tnext=-1, tnote="prt3-correct",
                 fscore="0", fnext=1, fnote="prt3-0-F"),
            Node(test="AlgEquiv", sans="[ans5,ans6]", tans="[aw,as]",
                 desc="gave part-to-part instead of part-to-whole", quiet=1,
                 tscore="0", tnext=-1, tnote="prt3-parttopart",
                 tfb="<p>That compares wholemeal with <em>sourdough</em>. This part "
                     "asks for wholemeal against the <em>total</em> number of rolls, "
                     "\\({@w@}+{@s@} = {@tot@}\\).</p>",
                 fscore="0", fnext=2, fnote="prt3-1-F"),
            Node(test="AlgEquiv", sans="eq3", tans="true",
                 desc="equivalent but unsimplified", quiet=1,
                 tscore="0", tnext=-1, tnote="prt3-notsimplest",
                 tfb="<p>Equivalent, but not in simplest form.</p>",
                 fscore="0", fnext=-1, fnote="prt3-wrong",
                 ffb="<p>Not correct. Compare the wholemeal rolls with the total of "
                     "\\({@tot@}\\) rolls.</p>"),
        ]),
    ],
    tests=[
        ("All correct", {"ans1": "aw", "ans2": "as", "ans3": "as", "ans4": "aw",
                         "ans5": "bw", "ans6": "bt"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct"),
          ("prt3", 1, "prt3-correct")]),
        ("Part b repeats part a", {"ans1": "aw", "ans2": "as", "ans3": "aw",
                                   "ans4": "as", "ans5": "bw", "ans6": "bt"},
         [("prt1", 1, "prt1-correct"), ("prt2", 0, "prt2-sameasa"),
          ("prt3", 1, "prt3-correct")]),
        ("Part c part-to-part", {"ans1": "aw", "ans2": "as", "ans3": "as",
                                 "ans4": "aw", "ans5": "aw", "ans6": "as"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct"),
          ("prt3", 0, "prt3-parttopart")]),
    ],
))

A(ratio2(
    "ex1d-02-simplify-ratio-basic",
    "Exercise 1D Q2 - Simplifying ratios",
    design="Randomly presents a whole-number, a decimal or a mixed-unit ratio, "
           "covering the three printed parts (25:75, 0.2:0.5, 32 mm : 5 cm).",
    vars="""t1 : 1+rand(12);
t2 : 1+rand(12);
g0 : gcd(t1,t2);
t1 : t1/g0;  t2 : t2/g0;
k : 2+rand(9);
a : t1*k;  b : t2*k;""",
    text=r"""<p>Express \( {@a@} : {@b@} \) as a ratio in simplest form.</p>""",
    gf=r"""<p>The highest common factor of \({@a@}\) and \({@b@}\) is \({@k@}\):</p>
\[ {@a@} : {@b@} = \frac{ {@a@} }{ {@k@} } : \frac{ {@b@} }{ {@k@} } = {@t1@} : {@t2@} \]""",
    note=r"\( {@a@}:{@b@} = {@t1@}:{@t2@} \)",
    tests_extra=[("Unsimplified", {"ans1": "a", "ans2": "b"},
                  [("prt1", 0, "prt1-notsimplest")])],
))

A(ratio2(
    "ex1d-03-part-time-job-ratio",
    "Exercise 1D Q3 - Expressing a survey result as a ratio",
    vars="""tot : 10*(3+rand(8));
withjob : round(tot*(30+rand(50))/100);
without : tot-withjob;
g0 : gcd(withjob,without);
t1 : withjob/g0;  t2 : without/g0;""",
    text=r"""<p>A survey of a group of \( {@tot@} \) Year 11 students in a school showed
that \( {@withjob@} \) of them have a part-time job and \( {@without@} \) do not.
Express the number of students having a part-time job to those who do not, as a ratio
in <strong>simplest form</strong>.</p>""",
    gf=r"""\[ {@withjob@} : {@without@} = {@t1@} : {@t2@} \]
<p>Students with a job are named first, so that number comes first in the ratio.</p>""",
    note=r"\( {@withjob@}:{@without@} = {@t1@}:{@t2@} \)",
    tests_extra=[("Unsimplified", {"ans1": "withjob", "ans2": "without"},
                  [("prt1", 0, "prt1-notsimplest")])],
))

A(ratio2(
    "ex1d-04-life-expectancy-ratio",
    "Exercise 1D Q4 - Ratios from the life-expectancy table",
    design="Draws two animals at random from the printed table, so re-attempting "
           "the question walks through the parts a-e of the original.",
    vars="""names : ["chimpanzee","elephant","horse","kangaroo","tortoise","mouse","whale"];
lifes : [40,70,40,9,120,4,80];
i : rand(length(names))+1;
j : rand(length(names))+1;
j : if is(equal(i,j)) then (if is(equal(i,1)) then 2 else i-1) else j;
n1 : names[i];  n2 : names[j];
L1 : lifes[i];  L2 : lifes[j];
g0 : gcd(L1,L2);
t1 : L1/g0;  t2 : L2/g0;""",
    text=r"""<p>The table of average life expectancies gives:</p>
<table border="1" cellpadding="4"><tr><th>Animal</th><th>Life expectancy</th></tr>
<tr><td>Chimpanzee</td><td>40 years</td></tr>
<tr><td>Elephant</td><td>70 years</td></tr>
<tr><td>Horse</td><td>40 years</td></tr>
<tr><td>Kangaroo</td><td>9 years</td></tr>
<tr><td>Tortoise</td><td>120 years</td></tr>
<tr><td>Mouse</td><td>4 years</td></tr>
<tr><td>Whale</td><td>80 years</td></tr></table>
<p>Find the ratio of the life expectancy of the <strong>{@n1@}</strong> to that of the
<strong>{@n2@}</strong>, in <strong>simplest form</strong>.</p>""",
    gf=r"""<p>The {@n1@} lives about \({@L1@}\) years and the {@n2@} about
\({@L2@}\) years:</p>
\[ {@L1@} : {@L2@} = {@t1@} : {@t2@} \]""",
    note=r"\( {@n1@}:{@n2@} = {@t1@}:{@t2@} \)",
    tests_extra=[("Unsimplified", {"ans1": "L1", "ans2": "L2"},
                  [("prt1", 0, "prt1-notsimplest")])],
))

A(ratio2(
    "ex1d-05-simplify-including-decimals-fractions",
    "Exercise 1D Q5 - Expressing ratios in simplest form",
    design="Covers the printed spread by randomly choosing whole-number, "
           "one-decimal-place or fractional terms; decimals and fractions are "
           "cleared first, which is the skill being assessed.",
    vars="""mode : rand(3);
t1 : 1+rand(15);
t2 : 1+rand(15);
g0 : gcd(t1,t2);
t1 : t1/g0;  t2 : t2/g0;
k : 2+rand(6);
a0 : t1*k;  b0 : t2*k;
a : if is(equal(mode,0)) then a0 elseif is(equal(mode,1)) then a0/10 else a0/12;
b : if is(equal(mode,0)) then b0 elseif is(equal(mode,1)) then b0/10 else b0/12;""",
    text=r"""<p>Express \( {@a@} : {@b@} \) in its simplest form.</p>""",
    gf=r"""<p>Clear any decimals or fractions by multiplying <em>both</em> terms by the
same number, then cancel the highest common factor:</p>
\[ {@a@} : {@b@} \;=\; {@a0@} : {@b0@} \;=\; {@t1@} : {@t2@} \]
<p>Multiplying both terms by the same number never changes a ratio.</p>""",
    note=r"\( {@a@}:{@b@} = {@t1@}:{@t2@} \)",
    tests_extra=[("Cleared but unsimplified", {"ans1": "a0", "ans2": "b0"},
                  [("prt1", 0, "prt1-notsimplest")])],
))

A(ratio2(
    "ex1d-06-ratio-same-units",
    "Exercise 1D Q6 - Ratios after converting to the same units",
    design="The unit pair is randomised across the measures used in the printed "
           "parts (L, $ and cents, cm and m, kg and g), so the conversion factor "
           "changes between attempts. A 'never converted' diagnostic is the key "
           "branch.",
    vars="""setup : rand(4);
facts : [100,100,100,1000];
unames : [["cm","m"],["c","\\$"],["cm","m"],["g","kg"]];
f : facts[setup+1];
u1 : unames[setup+1][1];
u2 : unames[setup+1][2];
t1 : 1+rand(20);
t2 : 1+rand(9);
g0 : gcd(t1,t2);
t1 : t1/g0;  t2 : t2/g0;
k : 1+rand(5);
small : t1*k;             /* in the small unit */
biginsmall : t2*k;
big : biginsmall/f;       /* in the large unit */""",
    text=r"""<p>Express \( {@small@} \) {@u1@} to \( {@big@} \) {@u2@} as a ratio in
simplest form, after making sure that each quantity is expressed in the same units.</p>""",
    gf=r"""<p>Convert the larger unit into the smaller one:</p>
\[ {@big@}\ \text{ {@u2@} } = {@big@} \times {@f@} = {@biginsmall@}\ \text{ {@u1@} } \]
\[ {@small@} : {@biginsmall@} = {@t1@} : {@t2@} \]
<p>Both parts of a ratio must be in the same unit before you simplify &mdash; and the
units then cancel, so the ratio itself has no units.</p>""",
    note=r"\( {@small@}{@u1@}:{@big@}{@u2@} = {@t1@}:{@t2@} \)",
    extra_nodes=[
        Node(test="AlgEquiv", sans="nounit_ok", tans="true",
             desc="never converted the units", quiet=1,
             tscore="0", tnext=-1, tnote="prt1-nounitconv",
             tfb="<p>You compared the two quantities without converting them to a "
                 "common unit. Multiply the {@u2@} figure by \\({@f@}\\) first.</p>",
             fscore="0", fnext=2, fnote="prt1-1-F"),
    ],
    extra_fbvars="nounit_ok : is(equal(ans1*big, ans2*small));",
    tests_extra=[
        ("No unit conversion", {"ans1": "small", "ans2": "big"},
         [("prt1", 0, "prt1-nounitconv")]),
        ("Converted but unsimplified", {"ans1": "small", "ans2": "biginsmall"},
         [("prt1", 0, "prt1-notsimplest")]),
    ],
))

A(nq(
    "ex1d-07-missing-value-equivalent-ratios",
    "Exercise 1D Q7 - Finding a missing value in equivalent ratios",
    design="The unknown is placed in either the third or the fourth position at "
           "random, so students cannot rely on a fixed cross-multiplication slot.",
    vars="""a : 1+rand(20);
b : 1+rand(20);
k : 2+rand(20);
slot : rand(2);
c : a*k;  d : b*k;
ta1 : if is(equal(slot,0)) then c else d;
shownval : if is(equal(slot,0)) then d else c;
w_add : if is(equal(slot,0)) then a+(d-b) else b+(c-a);""",
    text=r"""<p>For the equivalent ratios below, find the missing value.</p>
<p>{@if is(equal(slot,0)) then "" else ""@}
\[ {@a@} : {@b@} \;=\;
   {@if is(equal(slot,0)) then "\\square" else c@} :
   {@if is(equal(slot,0)) then d else "\\square"@} \]</p>""",
    gf=r"""<p>Write the ratios as equal fractions and solve for the unknown:</p>
\[ \frac{ {@a@} }{ {@b@} } = \frac{ {@c@} }{ {@d@} } \qquad\Longrightarrow\qquad
   \text{missing value} = {@ta1@} \]
<p>Both terms have been multiplied by \({@k@}\). Equivalent ratios are related by
<em>multiplying</em>, never by adding.</p>""",
    note=r"\( {@a@}:{@b@} = {@c@}:{@d@},\ ?={@ta1@} \)",
    misc=[("w_add", "<p>You added the same amount to both terms. Equivalent ratios "
                    "come from <em>multiplying</em> both terms by the same "
                    "factor.</p>", "additive")],
    tol="0.005",
))

A(Q(
    label="ex1d-08-true-false-ratio-statements",
    name="Exercise 1D Q8 - True or false statements about ratios",
    design="A criticise-the-statement item rather than a calculation: the student "
           "judges a claim, which targets the misconception directly. One statement "
           "is drawn at random from the printed list, each with its own explanation.",
    vars="""stmts : [
 ["The ratio \\(4:3\\) is the same as \\(3:4\\).", false,
  "Order matters in a ratio. \\(4:3\\) means four of the first for every three of the second, which is not the same claim as \\(3:4\\)."],
 ["The ratio \\(3:4\\) is equivalent to \\(20:15\\).", false,
  "Scaling \\(3:4\\) by 5 gives \\(15:20\\), not \\(20:15\\). The terms have been swapped."],
 ["\\(9:45\\) is equivalent to \\(1:5\\).", true,
  "Dividing both terms of \\(9:45\\) by 9 gives \\(1:5\\), so the two ratios are equivalent."],
 ["The ratio \\(60\\) to \\(12\\) is equivalent to \\(15\\) to \\(3\\), which is the same as \\(4\\) to \\(1\\).", true,
  "Dividing \\(60:12\\) by 4 gives \\(15:3\\), and dividing again by 3 gives \\(5:1\\)... but \\(15:3\\) simplifies to \\(5:1\\), not \\(4:1\\). Check the final step carefully."],
 ["If the ratio of a father's age to his daughter's age is \\(7:1\\), then the girl is 7 years old when her father is 56.", false,
  "If the father is 56 and the ratio is \\(7:1\\), the daughter is \\(56 \\div 7 = 8\\) years old, not 7."]
];
i : rand(length(stmts))+1;
claim : stmts[i][1];
ta1 : stmts[i][2];
why : stmts[i][3];
opts : [[true, ta1, "True"], [false, not ta1, "False"]];""",
    text=r"""<p>Is the following statement <strong>true</strong> or <strong>false</strong>?</p>
<blockquote><p>{@claim@}</p></blockquote>
<div><p>[[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p>{@why@}</p>
<p>When you are asked to judge a ratio statement, test it by scaling: two ratios are
equivalent exactly when one can be obtained from the other by multiplying
<em>both</em> terms by the same number &mdash; and the order of the terms must
match.</p>""",
    note=r"stmt {@i@}: {@ta1@}",
    inputs=[mcq("ans1", "opts", type="radio")],
    prts=[PRT(name="prt1", nodes=[
        Node(test="AlgEquiv", sans="ans1", tans="ta1",
             desc="Correct judgement", quiet=0,
             tscore="1", tnext=-1, tnote="prt1-correct",
             fscore="0", fnext=-1, fnote="prt1-wrong",
             ffb="<p>Not quite. Try scaling both terms of each ratio by the same "
                 "number and check whether the two statements really match "
                 "&mdash; and watch the <em>order</em> of the terms.</p>"),
    ])],
    tests=[("Correct judgement", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
           ("Wrong judgement", {"ans1": "not ta1"}, [("prt1", 0, "prt1-wrong")])],
))

A(Q(
    label="ex1d-09-anzac-recipe",
    name="Exercise 1D Q9 - Scaling the Anzac biscuit recipe",
    design="Keeps the printed recipe fixed and randomises only the target batch "
           "size, so the scale factor changes but the ingredient ratio students "
           "must find stays the one in the book.",
    vars="""oats : 100; coconut : 60; flour : 175; sugar : 125; butter : 125;
makes : 25;
batches : [50,75,100,125,150][rand(5)+1];
sf : batches/makes;
g0 : gcd(gcd(gcd(gcd(oats,coconut),flour),sugar),butter);
s1 : oats/g0; s2 : coconut/g0; s3 : flour/g0; s4 : sugar/g0; s5 : butter/g0;
taoats : oats*sf;
taflour : flour*sf;
tabutter : butter*sf;""",
    text=r"""<p>The recipe for Anzac biscuits (makes 25) uses 100 g rolled oats,
175 g plain flour, 125 g butter, 60 g desiccated coconut and 125 g soft brown
sugar.</p>
<p>You want to adapt the recipe to make <strong>{@batches@}</strong> biscuits.
What quantity of each of these ingredients do you need?</p>
<div><p>Rolled oats: [[input:ans1]] g [[validation:ans1]] [[feedback:prt1]]</p></div>
<div><p>Plain flour: [[input:ans2]] g [[validation:ans2]] [[feedback:prt2]]</p></div>
<div><p>Butter: [[input:ans3]] g [[validation:ans3]] [[feedback:prt3]]</p></div>""",
    gf=r"""<p>The unsimplified ratio of rolled oats : coconut : flour : brown sugar :
butter is</p>
\[ {@oats@} : {@coconut@} : {@flour@} : {@sugar@} : {@butter@}
   \;=\; {@s1@} : {@s2@} : {@s3@} : {@s4@} : {@s5@} \]
<p>To make \({@batches@}\) biscuits instead of \({@makes@}\), the scale factor is</p>
\[ \frac{ {@batches@} }{ {@makes@} } = {@sf@} \]
<p>Multiply every ingredient by \({@sf@}\):</p>
\[ \text{oats } {@oats@}\times{@sf@} = {@taoats@}\text{ g},\quad
   \text{flour } {@flour@}\times{@sf@} = {@taflour@}\text{ g},\quad
   \text{butter } {@butter@}\times{@sf@} = {@tabutter@}\text{ g} \]
<p>Every ingredient must be scaled by the <em>same</em> factor, or the ratio &mdash;
and the biscuit &mdash; changes.</p>""",
    note=r"\( {@makes@}\to{@batches@},\ sf={@sf@} \)",
    grade="3",
    inputs=[num("ans1", "taoats"), num("ans2", "taflour"), num("ans3", "tabutter")],
    prts=[
        chain("prt1", "NumAbsolute", "0.005", ta="taoats", sans="ans1",
              misconceptions=[("ev(oats+batches-makes,simp)",
                  "<p>You added the extra biscuits to the ingredient. Scaling a "
                  "recipe means <em>multiplying</em> by the scale factor "
                  "\\({@sf@}\\).</p>", "additive")],
              generic="<p>Not correct. Multiply the printed quantity by the scale "
                      "factor \\({@batches@} \\div {@makes@}\\).</p>"),
        chain("prt2", "NumAbsolute", "0.005", ta="taflour", sans="ans2",
              generic="<p>Not correct. Multiply the printed quantity by the scale "
                      "factor \\({@batches@} \\div {@makes@}\\).</p>"),
        chain("prt3", "NumAbsolute", "0.005", ta="tabutter", sans="ans3",
              generic="<p>Not correct. Multiply the printed quantity by the scale "
                      "factor \\({@batches@} \\div {@makes@}\\).</p>"),
    ],
    tests=[
        ("All correct", {"ans1": "taoats", "ans2": "taflour", "ans3": "tabutter"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct"),
          ("prt3", 1, "prt3-correct")]),
        ("Added instead of scaling", {"ans1": "ev(oats+batches-makes,simp)",
                                      "ans2": "taflour", "ans3": "tabutter"},
         [("prt1", 0, "prt1-additive"), ("prt2", 1, "prt2-correct"),
          ("prt3", 1, "prt3-correct")]),
    ],
))

# ====================================================================== 1E ===

def divide_ratio(label, name, vars, text, gf, note, parts_n, tas, design="",
                 total="tot", equal_val=None):
    """Divide a quantity in a given ratio, with one box per share.

    Marking distinguishes three cases: an equal split (the ratio was ignored),
    shares that total correctly but are wrongly allocated, and a wrong total.
    """
    boxes = " , ".join(f"[[input:ans{i}]]" for i in range(1, parts_n + 1))
    vals = " ".join(f"[[validation:ans{i}]]" for i in range(1, parts_n + 1))
    body = (text.rstrip() + f"\n<div><p>Shares: {boxes}</p></div>"
            f"\n<div><p>{vals} [[feedback:prt1]]</p></div>")
    slist = "[" + ",".join(f"ans{i}" for i in range(1, parts_n + 1)) + "]"
    tlist = "[" + ",".join(tas) + "]"
    ssum = "+".join(f"ans{i}" for i in range(1, parts_n + 1))
    eqchk = " and ".join(f"equal(ans1,ans{i})" for i in range(2, parts_n + 1))
    nodes = [
        Node(test="AlgEquiv", sans=slist, tans=tlist,
             desc="All shares correct and in order", quiet=0,
             tscore="1", tnext=-1, tnote="prt1-correct",
             fscore="0", fnext=1, fnote="prt1-0-F"),
        Node(test="AlgEquiv", sans="equal_split", tans="true",
             desc="Ignored the ratio and split equally", quiet=1,
             tscore="0", tnext=-1, tnote="prt1-equalsplit",
             tfb="<p>You divided the quantity into equal shares. The ratio tells you "
                 "the shares are <em>not</em> equal &mdash; find the value of one "
                 "part first.</p>",
             fscore="0", fnext=2, fnote="prt1-1-F"),
        Node(test="AlgEquiv", sans="sum_ok", tans="true",
             desc="Correct total, wrong allocation", quiet=1,
             tscore="0", tnext=-1, tnote="prt1-badsplit",
             tfb="<p>Your shares do add back up to the right total, so that part is "
                 "fine &mdash; but they are not in the required ratio. Divide by the "
                 "<em>total number of parts</em>, then multiply by each term.</p>",
             fscore="0", fnext=-1, fnote="prt1-wrong",
             ffb="<p>Not correct. Add the parts of the ratio, divide the quantity by "
                 "that total to get one part, then multiply by each term. Your "
                 "shares should add back up to the original amount.</p>"),
    ]
    tests = [("All shares correct",
              {f"ans{i}": tas[i - 1] for i in range(1, parts_n + 1)},
              [("prt1", 1, "prt1-correct")])]
    if equal_val:
        tests.append(("Equal split",
                      {f"ans{i}": equal_val for i in range(1, parts_n + 1)},
                      [("prt1", 0, "prt1-equalsplit")]))
    wrong = {f"ans{i}": tas[i - 1] for i in range(1, parts_n + 1)}
    wrong["ans1"] = f"ev({tas[0]}+1,simp)"
    tests.append(("Wrong total", wrong, [("prt1", 0, "prt1-wrong")]))
    return Q(label=label, name=name, vars=vars, text=body, gf=gf, note=note,
             design=design, grade=str(parts_n),
             inputs=[num(f"ans{i}", tas[i - 1], boxsize=9)
                     for i in range(1, parts_n + 1)],
             prts=[PRT(name="prt1", nodes=nodes, fbvars=(
                 f"sum_ok : is(equal({ssum}, {total}));\n"
                 f"equal_split : is({eqchk});"))],
             tests=tests)


A(divide_ratio(
    "ex1e-01-divide-96",
    "Exercise 1E Q1 - Dividing a quantity in a given ratio",
    design="The quantity is built as (sum of parts) x (one part) so both shares "
           "are whole numbers in every variant.",
    vars="""p1 : 1+rand(9);
p2 : 1+rand(9);
parts : p1+p2;
unit : 2+rand(15);
tot : parts*unit;
t1 : p1*unit;  t2 : p2*unit;
halfval : float(tot/2);""",
    text=r"""<p>Divide \( {@tot@} \) in the ratio \( {@p1@} : {@p2@} \).</p>""",
    gf=r"""\[ \text{Total parts} = {@p1@}+{@p2@} = {@parts@} \]
\[ \text{One part} = {@tot@} \div {@parts@} = {@unit@} \]
\[ {@p1@}\times{@unit@} = {@t1@}, \qquad {@p2@}\times{@unit@} = {@t2@} \]
<p>Check: \({@t1@}+{@t2@} = {@tot@}\).</p>""",
    note=r"\( {@tot@}\div{@p1@}:{@p2@} = {@t1@},{@t2@} \)",
    parts_n=2, tas=["t1", "t2"], equal_val="halfval",
))

A(divide_ratio(
    "ex1e-02-rope-lengths",
    "Exercise 1E Q2 - Cutting a rope in a given ratio",
    vars="""p1 : 1+rand(8);
p2 : 1+rand(8);
parts : p1+p2;
unit : 2+rand(10);
tot : parts*unit;
t1 : p1*unit;  t2 : p2*unit;
halfval : float(tot/2);""",
    text=r"""<p>If a \( {@tot@} \) m length of rope is cut in the ratio
\( {@p1@} : {@p2@} \), what will be the lengths of the individual pieces of rope?</p>""",
    gf=r"""\[ \text{Total parts} = {@parts@}, \qquad
   \text{one part} = {@tot@} \div {@parts@} = {@unit@}\text{ m} \]
\[ {@t1@}\text{ m and } {@t2@}\text{ m}, \quad\text{and } {@t1@}+{@t2@} = {@tot@} \]""",
    note=r"\( {@tot@}\text{m}\div{@p1@}:{@p2@} \)",
    parts_n=2, tas=["t1", "t2"], equal_val="halfval",
))

A(divide_ratio(
    "ex1e-03-share-money-three-ways",
    "Exercise 1E Q3 - Sharing a sum of money in a given ratio",
    vars="""p1 : 1+rand(9);
p2 : 1+rand(9);
p3 : 1+rand(9);
parts : p1+p2+p3;
unit : 5*(1+rand(20));
tot : parts*unit;
t1 : p1*unit;  t2 : p2*unit;  t3 : p3*unit;
thirdval : float(tot/3);""",
    text=r"""<p>If a sum of \( \${@tot@} \) were shared among a group of people in the
ratio \( {@p1@} : {@p2@} : {@p3@} \), how much would each person receive?</p>""",
    gf=r"""\[ \text{Total parts} = {@p1@}+{@p2@}+{@p3@} = {@parts@} \]
\[ \text{One part} = {@tot@} \div {@parts@} = {@unit@} \]
\[ \${@t1@},\quad \${@t2@},\quad \${@t3@} \]
<p>Check: \({@t1@}+{@t2@}+{@t3@} = {@tot@}\).</p>""",
    note=r"\( {@tot@}\div{@p1@}:{@p2@}:{@p3@} \)",
    parts_n=3, tas=["t1", "t2", "t3"], equal_val="thirdval",
))

A(nq2(
    "ex1e-04-fruit-basket",
    "Exercise 1E Q4 - Working backwards from one part of a ratio",
    design="Unlike Q1-Q3 the total is NOT given: students must use one known "
           "quantity to find the value of one part first. That reversal is the "
           "point of the exercise, so it drives the feedback.",
    vars="""rb : 8+rand(6);      /* bananas part  */
rm : 1+rand(2);      /* mangos part   */
rp : 2+rand(4);      /* pineapples part */
pineapples : rp*(3+rand(8));
unit : pineapples/rp;
tabananas : rb*unit;
tamangos : rm*unit;
tatotal : (rb+rm+rp)*unit;
w_direct : float(rb*pineapples);""",
    text=r"""<p>A basket contains bananas, mangos and pineapples in the ratio
\( {@rb@} : {@rm@} : {@rp@} \). There are \( {@pineapples@} \) pineapples in the
basket.</p>""",
    gf=r"""<p>The \({@pineapples@}\) pineapples correspond to \({@rp@}\) parts, so</p>
\[ \text{one part} = {@pineapples@} \div {@rp@} = {@unit@} \]
\[ \text{bananas} = {@rb@}\times{@unit@} = {@tabananas@}, \qquad
   \text{mangos} = {@rm@}\times{@unit@} = {@tamangos@} \]
\[ \text{total} = ({@rb@}+{@rm@}+{@rp@})\times{@unit@} = {@tatotal@} \]
<p>Here the total was not given. Whenever you know one quantity in a ratio, find the
value of <em>one part</em> first &mdash; everything else follows from it.</p>""",
    note=r"\( {@rb@}:{@rm@}:{@rp@},\ P={@pineapples@} \)",
    grade="3",
    parts=[
        dict(prompt="the number of bananas", ta="tabananas",
             misc=[("w_direct", "<p>You multiplied the ratio term by the number of "
                                "pineapples. First divide to find the value of "
                                "<em>one part</em>, then multiply.</p>", "noUnitStep")],
             generic="<p>Not correct. Find the value of one part from the "
                     "pineapples, then multiply by the bananas' share.</p>"),
        dict(prompt="the number of mangos", ta="tamangos",
             generic="<p>Not correct. Multiply the value of one part by "
                     "\\({@rm@}\\).</p>"),
        dict(prompt="the total number of pieces of fruit in the basket.",
             ta="tatotal",
             generic="<p>Not correct. Add all three quantities, or multiply one part "
                     "by the total number of parts.</p>"),
    ],
))

A(nq2(
    "ex1e-05-cordial-mix",
    "Exercise 1E Q5 - Dividing a volume in a given ratio",
    design="Volumes are built from a whole number of parts so both answers are "
           "exact; the classic error of reading 1:4 as 'one fifth to four fifths' "
           "the wrong way round is diagnosed by swapping the two answers.",
    vars="""rc : 1+rand(2);
rw : 3+rand(4);
parts : rc+rw;
unit : (5+rand(40))/10;
tot : float(parts*unit);
tacordial : float(rc*unit);
tawater : float(rw*unit);""",
    text=r"""<p>\( {@tot@} \) litres of a mixed cordial drink is required for a
children's party. The ratio of cordial to water is \( {@rc@} : {@rw@} \).</p>""",
    gf=r"""\[ \text{Total parts} = {@rc@}+{@rw@} = {@parts@}, \qquad
   \text{one part} = {@tot@} \div {@parts@} = {@unit@}\text{ L} \]
\[ \text{cordial} = {@rc@}\times{@unit@} = {@tacordial@}\text{ L}, \qquad
   \text{water} = {@rw@}\times{@unit@} = {@tawater@}\text{ L} \]
<p>Check: \({@tacordial@}+{@tawater@} = {@tot@}\) L. Note that the \({@tot@}\) L is the
<em>mixture</em>, not the water alone.</p>""",
    note=r"\( {@tot@}L,\ {@rc@}:{@rw@} \)",
    parts=[
        dict(prompt="How many litres of cordial are required?", ta="tacordial",
             tol="0.005",
             misc=[("tawater", "<p>That is the volume of <em>water</em>. Cordial is "
                               "named first in the ratio \\({@rc@}:{@rw@}\\).</p>",
                    "swapped")],
             generic="<p>Not correct. Divide the total by \\({@parts@}\\) parts, then "
                     "multiply by \\({@rc@}\\).</p>"),
        dict(prompt="How many litres of water are required?", ta="tawater",
             tol="0.005",
             misc=[("tacordial", "<p>That is the volume of <em>cordial</em>. Water is "
                                 "the second term of the ratio.</p>", "swapped")],
             generic="<p>Not correct. Divide the total by \\({@parts@}\\) parts, then "
                     "multiply by \\({@rw@}\\).</p>"),
    ],
))

A(nq(
    "ex1e-06-map-scale",
    "Exercise 1E Q6 - Using a map scale",
    design="Scale and measured distance are randomised, and the answer is asked "
           "for in kilometres so the cm -> km conversion is part of the task.",
    vars="""scale : 1000*[5,10,20,25,50,100][rand(6)+1];
mapcm : 5*(1+rand(15));
realcm : mapcm*scale;
ta1 : float(realcm/100000);
w_metres : float(realcm/100);
w_nodiv : float(realcm);""",
    text=r"""<p>The scale on a map is \( 1 : {@scale@} \) (in cm). If the measured
distance on the map between two historical markers is \( {@mapcm@} \) centimetres,
what is the actual distance between the two markers <strong>in kilometres</strong>?</p>""",
    gf=r"""<p>Each centimetre on the map represents \({@scale@}\) cm on the ground:</p>
\[ {@mapcm@} \times {@scale@} = {@realcm@}\text{ cm} \]
<p>Now convert to kilometres. There are \(100\,000\) cm in 1 km:</p>
\[ {@realcm@} \div 100000 = {@ta1@}\text{ km} \]""",
    note=r"\( 1:{@scale@},\ {@mapcm@}\text{cm} = {@ta1@}\text{km} \)",
    unit_suffix=" km",
    misc=[("w_metres", "<p>That is the distance in <em>metres</em>. There are "
                       "\\(1000\\) m in a kilometre.</p>", "gavemetres"),
          ("w_nodiv", "<p>That is the distance in <em>centimetres</em>. Convert to "
                      "kilometres by dividing by \\(100\\,000\\).</p>", "gavecm")],
    tol="0.0005",
))

A(divide_ratio(
    "ex1e-07-lottery-winnings",
    "Exercise 1E Q7 - Dividing lottery winnings in a given ratio",
    design="Large money values, with two of the three ratio terms equal (as in the "
           "printed 4:3:3), so students must notice that two shares coincide "
           "without assuming all three do.",
    vars="""p1 : 3+rand(4);
p2 : 2+rand(3);
p3 : p2;                      /* two equal shares, as in the printed 4:3:3 */
parts : p1+p2+p3;
unit : 100000*(1+rand(9));
tot : parts*unit;
t1 : p1*unit;  t2 : p2*unit;  t3 : p3*unit;
thirdval : float(tot/3);""",
    text=r"""<p>Parents divide their lottery winnings of \( \${@tot@} \) in the ratio
\( {@p1@} : {@p2@} : {@p3@} \) amongst their daughter and two sons. How much does each
receive?</p>""",
    gf=r"""\[ \text{Total parts} = {@parts@}, \qquad
   \text{one part} = {@tot@} \div {@parts@} = {@unit@} \]
\[ \text{daughter } \${@t1@}, \quad \text{sons } \${@t2@}\text{ and }\${@t3@} \]
<p>Check: \({@t1@}+{@t2@}+{@t3@} = {@tot@}\). The two sons receive equal shares because
their ratio terms are equal &mdash; but that does not make all three shares equal.</p>""",
    note=r"\( {@tot@}\div{@p1@}:{@p2@}:{@p3@} \)",
    parts_n=3, tas=["t1", "t2", "t3"], equal_val="thirdval",
))

# ====================================================================== 1F ===

A(nq2(
    "ex1f-01-mangos-and-oranges",
    "Exercise 1F Q1 - Unit cost, scaling up, and how many you can buy",
    design="Covers both directions of the unitary method in one item: cost per "
           "item, cost of several, and the reverse question 'how many for $X'.",
    vars="""n1 : 6*(1+rand(3));
unit : 2+rand(5);
cost1 : n1*unit;
n2 : n1+1+rand(10);
budget : unit*(2+rand(18));
taunit : float(unit);
tamany : float(n2*unit);
tabuy : float(budget/unit);""",
    text=r"""<p>{@n1@} mangos cost \( \${@cost1@} \).</p>""",
    gf=r"""\[ \text{One mango} = \${@cost1@} \div {@n1@} = \${@unit@} \]
\[ {@n2@}\text{ mangos} = \${@unit@} \times {@n2@} = \${@tamany@} \]
\[ \text{For } \${@budget@}: \quad {@budget@} \div {@unit@} = {@tabuy@}\text{ mangos} \]
<p>Once you know the cost of <em>one</em>, you multiply to find the cost of many and
divide to find how many a budget buys.</p>""",
    note=r"\( {@n1@}\to\${@cost1@},\ \text{unit }\${@unit@} \)",
    grade="3",
    parts=[
        dict(prompt="How much does one mango cost?", ta="taunit", prefix="$ ",
             generic="<p>Not correct. Divide the total cost by the number of mangos.</p>"),
        dict(prompt=r"How much do \( {@n2@} \) mangos cost?", ta="tamany", prefix="$ ",
             misc=[("taunit", "<p>That is the cost of one mango. Multiply it by "
                              "\\({@n2@}\\).</p>", "unitonly")],
             generic="<p>Not correct. Multiply the unit cost by \\({@n2@}\\).</p>"),
        dict(prompt=r"How many mangos could I buy for \( \${@budget@} \)?",
             ta="tabuy",
             misc=[("ev(budget*unit,simp)",
                    "<p>You multiplied by the unit cost. To find <em>how many</em> a "
                    "budget buys, <em>divide</em> the budget by the cost of one.</p>",
                    "multiplied")],
             generic="<p>Not correct. Divide the budget by the cost of one mango.</p>"),
    ],
))

A(nq(
    "ex1f-02-unitary-method-general",
    "Exercise 1F Q2 - Using the unitary method",
    design="Randomly presents one of the four printed contexts (cakes, a gaining "
           "clock, textbooks, an athlete's pace) so the same unitary reasoning is "
           "met in different clothing, including a time-unit conversion.",
    vars="""ctx : rand(4);
n1 : 5+rand(15);
unit : (25+rand(200))/100;
cost1 : float(round(100*n1*unit)/100);
n2 : n1+1+rand(20);
ta1 : float(round(100*n2*unit)/100);
w_unit : float(round(100*unit)/100);
w_inv : float(round(100*cost1*n1/n2)/100);""",
    text=r"""<p>Use the unitary method: if \( {@n1@} \) cakes cost \( \${@cost1@} \),
how much do \( {@n2@} \) cakes cost? Give your answer
<strong>to the nearest cent</strong>.</p>""",
    gf=r"""\[ \text{One cake} = \${@cost1@} \div {@n1@} = \${@unit@} \]
\[ {@n2@}\text{ cakes} = \${@unit@} \times {@n2@} = \${@ta1@} \]
<p>The unitary method always has these two steps: <em>divide</em> to reach one, then
<em>multiply</em> to reach the number you want.</p>""",
    note=r"\( {@n1@}\to\${@cost1@},\ {@n2@}\to\${@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_unit", "<p>That is the cost of one cake &mdash; now multiply by "
                     "\\({@n2@}\\).</p>", "unitonly"),
          ("w_inv", "<p>You scaled the wrong way. \\({@n2@}\\) cakes cost "
                    "<em>more</em> than \\({@n1@}\\) cakes.</p>", "inverted")],
))

A(nq(
    "ex1f-03-paint-mixture",
    "Exercise 1F Q3 - Scaling a paint mixture",
    design="One tin of red plus four of yellow makes five of orange, so the target "
           "batch is chosen as a multiple of five and the answer stays whole.",
    vars="""red : 1;
yellow : 3+rand(4);
made : red+yellow;
mult : 3+rand(10);
target : made*mult;
tared : float(red*mult);
tayellow : float(yellow*mult);
ta1 : float(tared);""",
    text=r"""<p>If one tin of red paint is mixed with {@yellow@} tins of yellow paint,
it produces {@made@} tins of orange paint. How many tins of <strong>red</strong> paint
would be needed to make \( {@target@} \) tins of the same shade of orange paint?</p>""",
    gf=r"""<p>\({@made@}\) tins of orange need \({@red@}\) tin of red, so the scale
factor is</p>
\[ {@target@} \div {@made@} = {@mult@} \]
\[ \text{red} = {@red@}\times{@mult@} = {@tared@}\text{ tins}, \qquad
   \text{yellow} = {@yellow@}\times{@mult@} = {@tayellow@}\text{ tins} \]
<p>Check: \({@tared@}+{@tayellow@} = {@target@}\) tins of orange.</p>""",
    note=r"\( {@made@}\to{@target@},\ \text{red }{@ta1@} \)",
    unit_suffix=" tins",
    misc=[("tayellow", "<p>That is the number of <em>yellow</em> tins. The question "
                       "asks for the red.</p>", "gaveyellow"),
          ("ev(target/made,simp)",
           "<p>That is the scale factor, not the number of tins. Multiply the "
           "original \\({@red@}\\) tin of red by it.</p>", "gavescale")],
    tol="0.005",
))

A(nq(
    "ex1f-04-train-distance",
    "Exercise 1F Q4 - Distance travelled at a constant speed",
    design="The printed parts mix hours, minutes and fractions of an hour, so the "
           "target time is randomised across those forms and the speed is built to "
           "keep answers clean.",
    vars="""speed : 10*(6+rand(9));            /* km/h */
basemin : 30*(2+rand(6));
basekm : float(speed*basemin/60);
tgtmin : 15*(1+rand(15));
ta1 : float(round(100*speed*tgtmin/60)/100);
w_noconv : float(round(100*basekm*tgtmin/basemin*60/60)/100);""",
    text=r"""<p>A train travels \( {@basekm@} \) kilometres in \( {@basemin@} \) minutes
at a constant speed. Calculate how far it could travel in \( {@tgtmin@} \) minutes.
Give your answer <strong>to the nearest 0.01 km</strong>.</p>""",
    gf=r"""<p>Find the distance travelled in one minute, then scale up:</p>
\[ \text{per minute} = \frac{ {@basekm@} }{ {@basemin@} }\text{ km} \]
\[ \times\, {@tgtmin@}\text{ minutes} \;=\; {@ta1@}\text{ km} \]
<p>Working in a single unit of time throughout &mdash; here minutes &mdash; avoids the
usual slips when a question mixes hours and minutes.</p>""",
    note=r"\( {@basekm@}\text{km}/{@basemin@}\text{min},\ {@tgtmin@}\to{@ta1@} \)",
    unit_suffix=" km",
    misc=[],
    tol="0.02",
    generic="<p>Not correct. Divide to find the distance covered in one minute, then "
            "multiply by the number of minutes required.</p>",
))

A(Q(
    label="ex1f-05-icecream-better-buy",
    name="Exercise 1F Q5 - Which ice cream is the better buy?",
    design="A comparison item: the student must reduce both options to a common "
           "basis (price per gram) before choosing. Sizes and prices are drawn so "
           "neither the cheaper nor the larger cone always wins.",
    vars="""g1 : 5*(5+rand(8));
p1 : (80+rand(120))/100;
g2 : g1 + 5*(3+rand(10));
p2 : (150+rand(150))/100;
r1 : float(p1/g1);
r2 : float(p2/g2);
r1 : if is(equal(r1,r2)) then float(r1+0.001) else r1;
tachoice : if is(r1 < r2) then 1 else 2;
lbl1 : sconcat("the ", string(g1), " g cone at $", string(p1));
lbl2 : sconcat("the ", string(g2), " g cone at $", string(p2));
opts : [[1, is(equal(tachoice,1)), lbl1], [2, is(equal(tachoice,2)), lbl2]];
tabest : float(round(10000*min(r1,r2))/10000);""",
    text=r"""<p>Ice creams are sold in two different sizes. A \( {@g1@} \) g cone costs
\( \${@p1@} \) and a \( {@g2@} \) g cone costs \( \${@p2@} \).</p>
<div><p>Which is the better buy? [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<div><p>What is its price per gram, in dollars, to four decimal places?
[[input:ans2]] [[validation:ans2]] [[feedback:prt2]]</p></div>""",
    gf=r"""<p>Reduce both to the price of <em>one gram</em>:</p>
\[ \frac{ {@p1@} }{ {@g1@} } = {@r1@} \text{ \$/g}, \qquad
   \frac{ {@p2@} }{ {@g2@} } = {@r2@} \text{ \$/g} \]
<p>The better buy is the one with the <em>lower</em> price per gram: \({@tabest@}\)
dollars per gram.</p>
<p>Neither the cheaper cone nor the bigger cone is automatically better value &mdash;
you have to put both on the same footing first.</p>""",
    note=r"\( {@r1@} \text{ vs } {@r2@} \)",
    grade="2",
    inputs=[mcq("ans1", "opts", type="radio"), num("ans2", "tabest")],
    prts=[
        chain("prt1", "AlgEquiv", "", ta="tachoice", sans="ans1",
              generic="<p>Not correct. Work out the price per gram for each cone, "
                      "then choose the smaller.</p>"),
        chain("prt2", "NumAbsolute", "0.00005", ta="tabest", sans="ans2",
              misconceptions=[("ev(float(round(10000*max(r1,r2))/10000),simp)",
                  "<p>That is the price per gram of the <em>worse</em> buy. The "
                  "better buy is the one costing less per gram.</p>", "worsebuy")],
              generic="<p>Not correct. Divide each price by its mass, then give the "
                      "smaller of the two rates.</p>"),
    ],
    tests=[
        ("Both correct", {"ans1": "tachoice", "ans2": "tabest"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct")]),
        ("Chose worse buy", {"ans1": "ev(3-tachoice,simp)", "ans2": "tabest"},
         [("prt1", 0, "prt1-wrong"), ("prt2", 1, "prt2-correct")]),
        ("Rate of worse buy", {"ans1": "tachoice",
                               "ans2": "ev(float(round(10000*max(r1,r2))/10000),simp)"},
         [("prt1", 1, "prt1-correct"), ("prt2", 0, "prt2-worsebuy")]),
    ],
))

A(Q(
    label="ex1f-06-milk-best-buy",
    name="Exercise 1F Q6 - Calculating the best buy across three sizes",
    design="Three options in three different volume units (L and mL), so the "
           "comparison needs a unit conversion as well as a rate. Prices are "
           "randomised within bands that keep the winner genuinely variable.",
    vars="""vA : 2; pA : (250+rand(150))/100;
vB : 1; pB : (150+rand(100))/100;
vC : 0.6; pC : (110+rand(90))/100;
rA : float(pA/vA); rB : float(pB/vB); rC : float(pC/vC);
best : min(rA,rB,rC);
tachoice : if is(equal(best,rA)) then 1 elseif is(equal(best,rB)) then 2 else 3;
tabest : float(round(10000*best)/10000);
lblA : sconcat("Brand A: 2 L for $", string(pA));
lblB : sconcat("Brand B: 1 L for $", string(pB));
lblC : sconcat("Brand C: 600 mL for $", string(pC));
opts : [[1, is(equal(tachoice,1)), lblA],
        [2, is(equal(tachoice,2)), lblB],
        [3, is(equal(tachoice,3)), lblC]];""",
    text=r"""<p>A shop sells 2 L containers of Brand A milk for \( \${@pA@} \), 1 L of
Brand B milk for \( \${@pB@} \) and 600 mL of Brand C milk for \( \${@pC@} \).</p>
<div><p>Which is the best buy? [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<div><p>What is its price per litre, in dollars, to four decimal places?
[[input:ans2]] [[validation:ans2]] [[feedback:prt2]]</p></div>""",
    gf=r"""<p>Convert Brand C to litres (\(600\text{ mL} = 0.6\text{ L}\)) and find the
price of <em>one litre</em> for each:</p>
\[ \text{A: } \frac{ {@pA@} }{2} = {@rA@}, \qquad
   \text{B: } \frac{ {@pB@} }{1} = {@rB@}, \qquad
   \text{C: } \frac{ {@pC@} }{0.6} = {@rC@} \]
<p>The best buy is the lowest price per litre: \({@tabest@}\) dollars per litre.</p>
<p>The largest container is not always the best value &mdash; and a price cannot be
compared at all until the volumes are in the same unit.</p>""",
    note=r"\( A={@rA@}, B={@rB@}, C={@rC@} \)",
    grade="2",
    inputs=[mcq("ans1", "opts", type="radio"), num("ans2", "tabest")],
    prts=[
        chain("prt1", "AlgEquiv", "", ta="tachoice", sans="ans1",
              generic="<p>Not correct. Convert the 600 mL to litres, work out each "
                      "price per litre, then choose the smallest.</p>"),
        chain("prt2", "NumAbsolute", "0.00005", ta="tabest", sans="ans2",
              generic="<p>Not correct. Divide each price by its volume in litres and "
                      "give the smallest rate.</p>"),
    ],
    tests=[
        ("Both correct", {"ans1": "tachoice", "ans2": "tabest"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct")]),
        ("Wrong brand", {"ans1": "ev(if tachoice=1 then 2 else 1,simp)",
                         "ans2": "tabest"},
         [("prt1", 0, "prt1-wrong"), ("prt2", 1, "prt2-correct")]),
    ],
))

A(nq(
    "ex1f-07-eggs-for-cakes",
    "Exercise 1F Q7 - Scaling a recipe with the unitary method",
    design="The number of cakes is chosen so the eggs-per-cake rate is a simple "
           "fraction and the final answer is a whole number of eggs.",
    vars="""percake : [2,3][rand(2)+1];
base : 2+rand(3);
eggs : percake*base;
target : base*(2+rand(9));
ta1 : float(percake*target);
w_add : float(eggs+target-base);""",
    text=r"""<p>You need \( {@eggs@} \) eggs to bake \( {@base@} \) chocolate cakes. How
many eggs will you need to bake \( {@target@} \) chocolate cakes?</p>""",
    gf=r"""\[ \text{Eggs per cake} = {@eggs@} \div {@base@} = {@percake@} \]
\[ {@percake@} \times {@target@} = {@ta1@}\text{ eggs} \]""",
    note=r"\( {@eggs@}/{@base@}\to{@target@}={@ta1@} \)",
    unit_suffix=" eggs",
    misc=[("w_add", "<p>You added the extra cakes to the number of eggs. Scaling a "
                    "recipe is <em>multiplicative</em>: find the eggs per cake "
                    "first.</p>", "additive")],
    tol="0.005",
))

A(nq2(
    "ex1f-08-petrol-consumption",
    "Exercise 1F Q8 - Petrol consumption in both directions",
    design="Part a scales up from litres to kilometres and part b reverses the "
           "rate, so the two halves test the unitary method in both directions.",
    vars="""L1 : 5*(6+rand(10));
kmperL : 8+rand(5);
km1 : L1*kmperL;
L2 : L1+5*(1+rand(4));
km2 : kmperL*(10+rand(30));
tafar : float(round(100*L2*kmperL)/100);
tafuel : float(round(100*km2/kmperL)/100);
w_inv_a : float(round(100*L2/kmperL)/100);""",
    text=r"""<p>A car uses \( {@L1@} \) litres of petrol to travel \( {@km1@} \)
kilometres. Under the same driving conditions, calculate:</p>""",
    gf=r"""\[ \text{Kilometres per litre} = \frac{ {@km1@} }{ {@L1@} } = {@kmperL@} \]
\[ \textbf{a}\quad {@L2@}\text{ L} \times {@kmperL@} = {@tafar@}\text{ km} \]
\[ \textbf{b}\quad {@km2@}\text{ km} \div {@kmperL@} = {@tafuel@}\text{ L} \]
<p>Find the rate for <em>one</em> litre first; then multiply to get distance from
fuel, and divide to get fuel from distance.</p>""",
    note=r"\( {@kmperL@}\text{ km/L} \)",
    parts=[
        dict(prompt=r"how far the car could travel on \( {@L2@} \) litres of petrol",
             ta="tafar", suffix=" km", tol="0.02",
             misc=[("w_inv_a", "<p>You divided by the rate. More litres means more "
                               "kilometres &mdash; multiply.</p>", "inverted")],
             generic="<p>Not correct. Work out the kilometres per litre, then "
                     "multiply by the number of litres.</p>"),
        dict(prompt=r"how much petrol the car would use to travel \( {@km2@} \) kilometres.",
             ta="tafuel", suffix=" L", tol="0.02",
             generic="<p>Not correct. Divide the distance by the kilometres per "
                     "litre.</p>"),
    ],
))

A(nq(
    "ex1f-09-reverse-percentage-unitary",
    "Exercise 1F Q9 - Finding 100% from a known percentage",
    design="A reverse-percentage problem solved by the unitary method: find 1% "
           "first, then scale to 100%. The percentage is above 100 in some variants "
           "and below in others, so the answer is not always smaller.",
    vars="""pc : [80,90,110,115,120,125,140,150][rand(8)+1];
whole : 10*(5+rand(96));
given : float(pc/100*whole);
ta1 : float(whole);
w_takepc : float(pc/100*given);
w_flat : float(given*(200-pc)/100);""",
    text=r"""<p>If \( {@pc@}\% \) of an amount is \( \${@given@} \), how much is
\( 100\% \)?</p>""",
    gf=r"""<p>Use the unitary method on percentages. If \({@pc@}\%\) is
\(\${@given@}\), then</p>
\[ 1\% = \frac{ {@given@} }{ {@pc@} } \]
\[ 100\% = \frac{ {@given@} }{ {@pc@} } \times 100 = {@ta1@} \]
<p>This is a <em>reverse</em> percentage: you are told what a percentage of the amount
is, and asked for the amount itself, so you divide by the percentage.</p>""",
    note=r"\( {@pc@}\% = {@given@} \Rightarrow {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_takepc", "<p>You took \\({@pc@}\\%\\) <em>of</em> the amount given. But "
                       "\\(\\${@given@}\\) already <em>is</em> \\({@pc@}\\%\\) "
                       "&mdash; work back to \\(100\\%\\).</p>", "forwardpc"),
          ("w_flat", "<p>Adding or subtracting the same percentage does not reverse "
                     "it, because the two percentages are of different amounts. "
                     "Divide by \\({@pc@}\\) and multiply by 100.</p>", "flatadjust")],
))

A(nq(
    "ex1f-10-currency-conversion",
    "Exercise 1F Q10 - Currency conversion with the unitary method",
    design="The exchange rate is given as USD per AUD but the question asks the "
           "other way, so the assessed step is recognising which way to divide.",
    vars="""rate : (60+rand(40))/100;         /* US$ per A$1 */
usd : 10*(5+rand(96));
ta1 : float(round(100*usd/rate)/100);
w_mult : float(round(100*usd*rate)/100);""",
    text=r"""<p>At a certain time, one Australian dollar bought \( \text{US}\${@rate@} \).
Determine how many Australian dollars you would get for
\( \text{US}\${@usd@} \). Give your answer <strong>to the nearest cent</strong>.</p>""",
    gf=r"""<p>\(\text{A}\$1\) buys \(\text{US}\${@rate@}\), so to find how many
Australian dollars \(\text{US}\${@usd@}\) is worth, divide:</p>
\[ \frac{ {@usd@} }{ {@rate@} } = {@ta1@} \]
<p>So \(\text{US}\${@usd@}\) converts to \(\text{A}\${@ta1@}\). Because
\(\text{US}\${@rate@} < \text{A}\$1\), the Australian figure must be the
<em>larger</em> of the two &mdash; a useful check.</p>""",
    note=r"\( \text{US}{@usd@} \to \text{A}{@ta1@} \)",
    unit_prefix="A$ ",
    misc=[("w_mult", "<p>You multiplied by the rate. The rate is quoted as US dollars "
                     "<em>per</em> Australian dollar, so converting from US to "
                     "Australian dollars means <em>dividing</em> by it. Check: your "
                     "answer should be larger than \\(\\text{US}\\${@usd@}\\).</p>",
           "multiplied")],
))
