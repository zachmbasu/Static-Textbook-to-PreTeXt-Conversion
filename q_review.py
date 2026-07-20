"""Chapter 1 Review: multiple-choice and short-answer questions.

The multiple-choice items keep the printed distractors, but generate them from
the misconception that produces them rather than hard-coding numbers -- so every
random variant still offers the same *kinds* of wrong answer. Each distractor is
named in the feedback, which is the main thing plain multiple choice cannot do on
paper.
"""

from stackgen import Q, num, mcq, chain, PRT, Node
from qhelp import nq, nq2, TOL, TOL_TIGHT, TOL_WHOLE

RV = []
A = RV.append


def mc(label, name, vars, text, gf, note, design="", feedback=()):
    """A single-answer multiple-choice item.

    `vars` must define `opts` as a STACK MCQ list of [value, correct, display]
    and `ta1` as the correct value. `feedback` is a sequence of
    (maxima_value, html) pairs naming why that distractor is tempting.
    """
    nodes = [Node(test="AlgEquiv", sans="ans1", tans="ta1",
                  desc="Correct option", quiet=0,
                  tscore="1", tnext=-1, tnote="mc-correct",
                  fscore="0", fnext=(1 if feedback else -1),
                  fnote=("mc-0-F" if feedback else "mc-wrong"),
                  ffb=("" if feedback else
                       "<p>Not correct &mdash; see the worked solution.</p>"))]
    for i, (val, fb) in enumerate(feedback, start=1):
        last = (i == len(feedback))
        nodes.append(Node(test="AlgEquiv", sans="ans1", tans=val,
                          desc=f"Distractor {i}", quiet=1,
                          tscore="0", tnext=-1, tnote=f"mc-d{i}", tfb=fb,
                          fscore="0", fnext=(-1 if last else i + 1),
                          fnote=("mc-wrong" if last else f"mc-{i}-F"),
                          ffb=("<p>Not correct &mdash; see the worked solution.</p>"
                               if last else "")))
    tests = [("Correct option", {"ans1": "ta1"}, [("prt1", 1, "mc-correct")])]
    for i, (val, _fb) in enumerate(feedback, start=1):
        tests.append((f"Distractor {i}", {"ans1": val}, [("prt1", 0, f"mc-d{i}")]))
    return Q(label=label, name=name, vars=vars, design=design,
             text=text.rstrip() + "\n<div><p>[[input:ans1]] [[validation:ans1]] "
                                  "[[feedback:prt1]]</p></div>",
             gf=gf, note=note,
             inputs=[mcq("ans1", "opts", type="radio")],
             prts=[PRT(name="prt1", nodes=nodes)],
             tests=tests)


# ------------------------------------------------------- multiple choice ---

A(mc(
    "rev-mc-01-percentage-to-fraction",
    "Review MC Q1 - A percentage as a fraction in simplest form",
    design="Distractors reproduce the printed options: the decimal form, the "
           "unsimplified fraction, a decimal over 100, and a partially cancelled "
           "fraction.",
    vars="""plist : [24,28,32,36,44,48,52,56,64,68,72,76,84,88,92,96];
p : plist[rand(length(plist))+1];
ta1 : p/100;
dDec : float(p/100);
dHalf : (p/2)/50;
dDecOver100 : float(p/100)/100;
opts : [[ta1, true, ""], [dDec, false, ""], [dDecOver100, false, ""],
        [dHalf, false, ""]];""",
    text=r"""<p>\( {@p@}\% \) as a fraction in its simplest form is:</p>""",
    gf=r"""\[ {@p@}\% = \frac{ {@p@} }{100} = {@ta1@} \]
<p>Divide numerator and denominator by their highest common factor. Note that a
<em>decimal</em> is not a fraction in simplest form, and neither is a fraction whose
terms still share a common factor.</p>""",
    note=r"\( {@p@}\% = {@ta1@} \)",
    feedback=[
        ("dDec", "<p>That is the percentage written as a <em>decimal</em>. The "
                 "question asks for a fraction in simplest form.</p>"),
        ("dHalf", "<p>You have cancelled by 2, but the numerator and denominator "
                  "still share a common factor. Keep cancelling.</p>"),
    ],
))

A(mc(
    "rev-mc-02-percentage-of-amount",
    "Review MC Q2 - Finding a percentage of an amount",
    vars="""pc : 5*(1+rand(7));
amt : 100*(2+rand(28));
ta1 : float(pc/100*amt);
dTenth : float(amt/10);
dTimes : float(pc*amt);
dComp : float((100-pc)/100*amt);
opts : [[ta1, true, ""], [dTenth, false, ""], [dComp, false, ""],
        [dTimes, false, ""]];""",
    text=r"""<p>\( {@pc@}\% \) of \( \${@amt@} \) is equal to:</p>""",
    gf=r"""\[ {@pc@}\% \text{ of } {@amt@} = \frac{ {@pc@} }{100} \times {@amt@} = {@ta1@} \]""",
    note=r"\( {@pc@}\%\text{ of }{@amt@} = {@ta1@} \)",
    feedback=[
        ("dTimes", "<p>You multiplied by \\({@pc@}\\) without dividing by 100. A "
                   "percentage is a number <em>out of 100</em>.</p>"),
        ("dComp", "<p>That is \\({@100-pc@}\\%\\) &mdash; the rest of the amount.</p>"),
        ("dTenth", "<p>That is \\(10\\%\\) of the amount, not \\({@pc@}\\%\\).</p>"),
    ],
))

A(mc(
    "rev-mc-03-mark-up",
    "Review MC Q3 - Selling price after a mark-up",
    vars="""pc : 5*(2+rand(9));
cost : 50*(4+rand(17));
ta1 : float(cost*(100+pc)/100);
dMarkOnly : float(cost*pc/100);
dDown : float(cost*(100-pc)/100);
dTimes : float(cost*pc);
opts : [[ta1, true, ""], [dMarkOnly, false, ""], [dDown, false, ""],
        [dTimes, false, ""]];""",
    text=r"""<p>An item with a cost price of \( \${@cost@} \) is marked up by
\( {@pc@}\% \). Its selling price is:</p>""",
    gf=r"""<p>A mark-up of \({@pc@}\%\) makes the selling price \({@100+pc@}\%\) of the
cost price:</p>
\[ \frac{ {@100+pc@} }{100} \times {@cost@} = {@ta1@} \]""",
    note=r"\( {@cost@} + {@pc@}\% = {@ta1@} \)",
    feedback=[
        ("dMarkOnly", "<p>That is the mark-up itself. Add it to the cost price.</p>"),
        ("dDown", "<p>A mark-up <em>increases</em> the price. You have decreased "
                  "it.</p>"),
        ("dTimes", "<p>You multiplied by \\({@pc@}\\) rather than by "
                   "\\(\\frac{ {@100+pc@} }{100}\\).</p>"),
    ],
))

A(mc(
    "rev-mc-04-price-with-gst",
    "Review MC Q4 - Cost with GST added",
    vars="""base : 10*(100+rand(2900));
ta1 : float(base*1.1);
dGst : float(base/10);
dEleven : float(base/11);
dDiv : float(base/1.1);
opts : [[ta1, true, ""], [dGst, false, ""], [dDiv, false, ""],
        [dEleven, false, ""]];""",
    text=r"""<p>A motorbike's original price is \( \${@base@} \). The cost with GST
added is:</p>""",
    gf=r"""\[ \text{cost with GST} = \text{cost without GST} \times 1.1
   = {@base@} \times 1.1 = {@ta1@} \]""",
    note=r"\( {@base@}\times1.1 = {@ta1@} \)",
    feedback=[
        ("dGst", "<p>That is the GST alone. The question asks for the total price.</p>"),
        ("dDiv", "<p>Dividing by 1.1 removes GST from an inclusive price. Here GST "
                 "is being <em>added</em>, so multiply.</p>"),
        ("dEleven", "<p>Dividing by 11 finds the GST inside a price that already "
                    "includes it. This price does not.</p>"),
    ],
))

A(mc(
    "rev-mc-05-part-to-whole-ratio",
    "Review MC Q5 - A part-to-whole ratio",
    design="The tempting wrong answer is the part-to-part ratio, which is exactly "
           "what the printed distractors offer.",
    vars="""g : 3+rand(6);
b : 3+rand(7);
y : 2+rand(4);
tot : g+b+y;
gg : gcd(b,tot);
n1 : b/gg;  n2 : tot/gg;
ta1 : [n1,n2];
dPartPart : [b, g+y];
dAll : [g,b,y];
dRev : [n2,n1];
opts : [[ta1, true, ""], [dPartPart, false, ""], [dAll, false, ""],
        [dRev, false, ""]];""",
    text=r"""<p>A box contains \( {@g@} \) green marbles, \( {@b@} \) blue marbles and
\( {@y@} \) yellow marbles. The ratio of blue marbles to <strong>total</strong>
marbles is:</p>
<p><em>Ratios are shown here in list form, so \([3,4]\) means \(3:4\).</em></p>""",
    gf=r"""<p>There are \({@g@}+{@b@}+{@y@} = {@tot@}\) marbles altogether, of which
\({@b@}\) are blue:</p>
\[ {@b@} : {@tot@} = {@n1@} : {@n2@} \]
<p>This is a <em>part-to-whole</em> ratio, so the second term is the total &mdash;
not the number of marbles of the other colours.</p>""",
    note=r"\( {@b@}:{@tot@} = {@n1@}:{@n2@} \)",
    feedback=[
        ("dPartPart", "<p>That compares blue marbles with all the <em>other</em> "
                      "marbles. The question asks for blue against the "
                      "<em>total</em>.</p>"),
        ("dAll", "<p>That is the three-way ratio of the colours, not the ratio of "
                 "blue to the total.</p>"),
        ("dRev", "<p>Right numbers, wrong order &mdash; blue is named first.</p>"),
    ],
))

A(mc(
    "rev-mc-06-smallest-share",
    "Review MC Q6 - The smallest share when dividing in a ratio",
    vars="""p1 : 1; p2 : 2+rand(3); p3 : 2+rand(3);
parts : p1+p2+p3;
unit : 25*(1+rand(12));
tot : parts*unit;
ta1 : float(p1*unit);
dEqual : float(tot/3);
dLargest : float(max(p1,p2,p3)*unit);
dWhole : float(tot);
opts : [[ta1, true, ""], [dEqual, false, ""], [dLargest, false, ""],
        [dWhole, false, ""]];""",
    text=r"""<p>\( \${@tot@} \) is divided in the ratio \( {@p1@} : {@p2@} : {@p3@} \).
The smallest share is:</p>""",
    gf=r"""\[ \text{Total parts} = {@parts@}, \qquad
   \text{one part} = {@tot@} \div {@parts@} = {@unit@} \]
<p>The smallest share corresponds to the smallest term of the ratio, \({@p1@}\):</p>
\[ {@p1@} \times {@unit@} = {@ta1@} \]""",
    note=r"\( {@tot@}\div{@p1@}:{@p2@}:{@p3@},\ \min={@ta1@} \)",
    feedback=[
        ("dEqual", "<p>That is an equal three-way split. The ratio "
                   "\\({@p1@}:{@p2@}:{@p3@}\\) means the shares differ.</p>"),
        ("dLargest", "<p>That is the <em>largest</em> share.</p>"),
        ("dWhole", "<p>That is the whole amount, not one share of it.</p>"),
    ],
))

A(mc(
    "rev-mc-07-ratio-different-units",
    "Review MC Q7 - A ratio in simplest form with different units",
    vars="""kg : 2+rand(5);
gtot : 1000*kg;
gg0 : 50*(1+rand(17));
g : gg0;
d : gcd(g,gtot);
n1 : g/d;  n2 : gtot/d;
ta1 : [n1,n2];
dNoConv : [g, kg];
dRev : [n2,n1];
dUnsimp : [g, gtot];
opts : [[ta1, true, ""], [dNoConv, false, ""], [dUnsimp, false, ""],
        [dRev, false, ""]];""",
    text=r"""<p>In simplest ratio form, the ratio of \( {@g@} \) grams to
\( {@kg@} \) kilograms is:</p>
<p><em>Ratios are shown here in list form, so \([3,20]\) means \(3:20\).</em></p>""",
    gf=r"""<p>Convert the kilograms to grams first:</p>
\[ {@kg@}\text{ kg} = {@kg@} \times 1000 = {@gtot@}\text{ g} \]
\[ {@g@} : {@gtot@} = {@n1@} : {@n2@} \]""",
    note=r"\( {@g@}g:{@kg@}kg = {@n1@}:{@n2@} \)",
    feedback=[
        ("dNoConv", "<p>You compared grams directly with kilograms. Convert the "
                    "\\({@kg@}\\) kg into grams first &mdash; there are 1000 g in "
                    "1 kg.</p>"),
        ("dUnsimp", "<p>The units are right, but the ratio is not in simplest form. "
                    "Divide both terms by their highest common factor.</p>"),
        ("dRev", "<p>Right numbers, wrong order &mdash; the grams are named "
                 "first.</p>"),
    ],
))

# ---------------------------------------------------------- short answer ---

A(nq(
    "rev-sa-01-percentage-to-decimal",
    "Review SA Q1 - Expressing a percentage as a decimal",
    vars="""plist : [10,20,25,27.5,32.5,40,45,60,75,80,87.5,95];
p : plist[rand(length(plist))+1];
ta1 : float(p/100);
w_same : float(p);""",
    text=r"""<p>Express \( {@p@}\% \) as a decimal.</p>""",
    gf=r"""\[ {@p@}\% = \frac{ {@p@} }{100} = {@ta1@} \]""",
    note=r"\( {@p@}\% = {@ta1@} \)",
    misc=[("w_same", "<p>Divide the percentage by 100.</p>", "unchanged")],
    tol=TOL_TIGHT,
))

A(Q(
    label="rev-sa-02-percentage-to-fraction",
    name="Review SA Q2 - Expressing a percentage as a fraction in lowest terms",
    vars="""plist : [10,20,22,24,35,44,45,55,65,68,72,85,88,95];
p : plist[rand(length(plist))+1];
ta1 : p/100;
w_flip : 100/p;""",
    text=r"""<p>Express \( {@p@}\% \) as a fraction in its lowest terms.</p>
<div><p>Answer: [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""\[ {@p@}\% = \frac{ {@p@} }{100} = {@ta1@} \]""",
    note=r"\( {@p@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1", forbidfloat=1, lowestterms=1, checktype=1)],
    prts=[chain("prt1", "AlgEquiv", "", misconceptions=[
        ("w_flip", "<p>That is the reciprocal. The percentage goes on top.</p>",
         "reciprocal")],
        generic="<p>Not correct. Write the percentage over 100 and cancel.</p>")],
    tests=[("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
           ("Reciprocal", {"ans1": "w_flip"}, [("prt1", 0, "prt1-reciprocal")]),
           ("Wrong", {"ans1": "ev(ta1/3,simp)"}, [("prt1", 0, "prt1-wrong")])],
))

A(nq(
    "rev-sa-03-evaluate-percentage",
    "Review SA Q3 - Evaluating a percentage of a quantity",
    design="Includes the fractional percentage 12.5% used in the printed part c.",
    vars="""plist : [12.5,15,20,25,30,35,40,60,75];
p : plist[rand(length(plist))+1];
amt : 2*(20+rand(80));
ta1 : float(p/100*amt);
w_times : float(p*amt);""",
    text=r"""<p>Evaluate \( {@p@}\% \) of \( \${@amt@} \).</p>""",
    gf=r"""\[ {@p@}\% \text{ of } {@amt@} = \frac{ {@p@} }{100}\times{@amt@} = {@ta1@} \]""",
    note=r"\( {@p@}\%\text{ of }{@amt@} = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_times", "<p>You multiplied by \\({@p@}\\) without dividing by 100.</p>",
           "nodivide")],
))

A(nq2(
    "rev-sa-04-tv-discount",
    "Review SA Q4 - Discount amount and sale price",
    vars="""pc : [4,5,8,10,12,15,20][rand(7)+1];
price : 2*(200+rand(600));
tadisc : float(pc/100*price);
tasale : float(price-tadisc);
w_add : float(price+tadisc);""",
    text=r"""<p>A new smart TV was valued at \( \${@price@} \). During a sale it was
discounted by \( {@pc@}\% \).</p>""",
    gf=r"""\[ \text{Discount} = \frac{ {@pc@} }{100}\times{@price@} = {@tadisc@} \]
\[ \text{Sale price} = {@price@} - {@tadisc@} = {@tasale@} \]""",
    note=r"\( {@price@} - {@pc@}\% : {@tadisc@},{@tasale@} \)",
    parts=[
        dict(prompt="What was the amount of discount?", ta="tadisc", prefix="$ ",
             generic="<p>Not correct. Find the percentage of the original value.</p>"),
        dict(prompt="What was the sale price?", ta="tasale", prefix="$ ",
             misc=[("w_add", "<p>A discount reduces the price.</p>", "added")],
             generic="<p>Not correct. Subtract the discount from the original value.</p>"),
    ],
))

A(nq(
    "rev-sa-05-wage-increase",
    "Review SA Q5 - New wage after a percentage increase",
    vars="""pc : 5*(1+rand(5));
wage : 50*(10+rand(31));
inc : float(pc/100*wage);
ta1 : float(wage+inc);
w_inc : inc;""",
    text=r"""<p>Tom's weekly wage of \( \${@wage@} \) is increased by \( {@pc@}\% \).
What is his new weekly wage?</p>""",
    gf=r"""\[ \frac{ {@100+pc@} }{100} \times {@wage@} = {@ta1@} \]""",
    note=r"\( {@wage@} + {@pc@}\% = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_inc", "<p>That is the increase. Add it to the original wage.</p>",
           "increaseonly")],
))

A(nq(
    "rev-sa-06-pay-rise-percentage",
    "Review SA Q6 - Percentage increase in an hourly rate",
    vars="""old : (1000+rand(800))/100;
new : float(old + (100+rand(500))/100);
inc : float(new-old);
ta1 : float(round(100*inc/old));
w_onnew : float(round(100*inc/new));""",
    text=r"""<p>A 15-year-old girl working at a local bakery is paid \( \${@old@} \) per
hour. Her pay will increase to \( \${@new@} \) per hour when she turns 16. What will
be the percentage increase to her pay, <strong>to the nearest whole number</strong>?</p>""",
    gf=r"""\[ \text{Increase} = {@new@} - {@old@} = {@inc@} \]
\[ \frac{ {@inc@} }{ {@old@} } \times 100 = {@ta1@} \]""",
    note=r"\( {@old@}\to{@new@} = +{@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onnew", "<p>You divided by the new rate. Percentage change is measured "
                      "against the <em>original</em>.</p>", "newbase")],
    tol=TOL_WHOLE,
))

A(nq(
    "rev-sa-07-jacket-discount",
    "Review SA Q7 - Percentage discount on a reduced item",
    vars="""orig : 2*(150+rand(250));
sale : 2*(60+rand(120));
disc : float(orig-sale);
ta1 : float(round(100*disc/orig));
w_onsale : float(round(100*disc/sale));""",
    text=r"""<p>A leather jacket is reduced from \( \${@orig@} \) to \( \${@sale@} \).
Calculate the percentage discount, <strong>to the nearest whole number</strong>.</p>""",
    gf=r"""\[ \text{Discount} = {@orig@} - {@sale@} = {@disc@} \]
\[ \frac{ {@disc@} }{ {@orig@} } \times 100 = {@ta1@} \]""",
    note=r"\( {@orig@}\to{@sale@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onsale", "<p>Divide by the <em>original</em> price, not the reduced "
                       "one.</p>", "salebase")],
    tol=TOL_WHOLE,
))

A(nq(
    "rev-sa-08-gst-to-add",
    "Review SA Q8 - GST to be added to an item",
    vars="""cost : 10+rand(990);
ta1 : float(cost/10);
w_div11 : float(cost/11);""",
    text=r"""<p>Find the GST that needs to be added to an item costing
\( \${@cost@} \) (this price excludes GST).</p>""",
    gf=r"""\[ \text{GST} = \frac{ {@cost@} }{10} = {@ta1@} \]""",
    note=r"\( \text{GST on }{@cost@} = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_div11", "<p>Divide by 11 only when the price already includes GST.</p>",
           "divby11")],
))

A(nq(
    "rev-sa-09-gst-inside-price",
    "Review SA Q9 - GST contained in a listed price",
    vars="""unit : 2*(5+rand(120));
withgst : float(11*unit);
ta1 : float(unit);
w_div10 : float(withgst/10);""",
    text=r"""<p>The cost below includes GST. How much is the GST for an item listed at
\( \${@withgst@} \)?</p>""",
    gf=r"""\[ \text{GST} = \frac{ {@withgst@} }{11} = {@ta1@} \]""",
    note=r"\( {@withgst@}/11 = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_div10", "<p>The price already includes GST, so divide by 11 rather "
                      "than 10.</p>", "divby10")],
))

A(Q(
    label="rev-sa-10-true-false-ratios",
    name="Review SA Q10 - True or false: ratio statements",
    design="Both printed statements are false, which would make a two-part item "
           "guessable. The second statement is therefore randomly made true or "
           "false, so 'false' is not a winning strategy.",
    vars="""a : 2+rand(6);
b : a+1+rand(5);
k : 2+rand(6);
flip : rand(2);
c : if is(equal(flip,1)) then a*k else a*k+1+rand(3);
d : b*k;
ta1 : false;                       /* a:b is not the same as b:a */
ta2 : is(equal(a*d, b*c));
opts1 : [[true, ta1, "True"], [false, not ta1, "False"]];
opts2 : [[true, ta2, "True"], [false, not ta2, "False"]];""",
    text=r"""<p>Decide whether each statement is <strong>true</strong> or
<strong>false</strong>.</p>
<div><p><strong>a</strong>&nbsp; The ratio \( {@a@} : {@b@} \) is the same as
\( {@b@} : {@a@} \).&nbsp; [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<div><p><strong>b</strong>&nbsp; \( {@a@} : {@b@} = {@c@} : {@d@} \).&nbsp;
[[input:ans2]] [[validation:ans2]] [[feedback:prt2]]</p></div>""",
    gf=r"""<p><strong>a</strong> is <strong>false</strong>. The order of the numbers in
a ratio matters: \({@a@} : {@b@}\) is not the same as \({@b@} : {@a@}\).</p>
<p><strong>b</strong>: two ratios are equal exactly when their cross products match.
Here \({@a@} \times {@d@} = {@a*d@}\) and \({@b@} \times {@c@} = {@b*c@}\), so the
statement is <strong>{@if ta2 then "true" else "false"@}</strong>.</p>""",
    note=r"\( a:b={@a@}:{@b@},\ b\ {@ta2@} \)",
    grade="2",
    inputs=[mcq("ans1", "opts1", type="radio"), mcq("ans2", "opts2", type="radio")],
    prts=[
        PRT(name="prt1", nodes=[Node(
            test="AlgEquiv", sans="ans1", tans="ta1", desc="Order matters", quiet=0,
            tscore="1", tnext=-1, tnote="prt1-correct",
            fscore="0", fnext=-1, fnote="prt1-wrong",
            ffb="<p>Not quite. Think about what \\({@a@}:{@b@}\\) claims compared "
                "with \\({@b@}:{@a@}\\) &mdash; does swapping the two numbers leave "
                "the meaning unchanged?</p>")]),
        PRT(name="prt2", nodes=[Node(
            test="AlgEquiv", sans="ans2", tans="ta2", desc="Equivalent ratios", quiet=0,
            tscore="1", tnext=-1, tnote="prt2-correct",
            fscore="0", fnext=-1, fnote="prt2-wrong",
            ffb="<p>Not quite. Check whether both terms have been multiplied by the "
                "<em>same</em> number, or compare the cross products "
                "\\({@a@}\\times{@d@}\\) and \\({@b@}\\times{@c@}\\).</p>")]),
    ],
    tests=[
        ("Both correct", {"ans1": "ta1", "ans2": "ta2"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct")]),
        ("Both wrong", {"ans1": "not ta1", "ans2": "not ta2"},
         [("prt1", 0, "prt1-wrong"), ("prt2", 0, "prt2-wrong")]),
    ],
))

from q_ex_cf import divide_ratio  # reuse the 1E marking pattern

A(divide_ratio(
    "rev-sa-11-share-in-ratio",
    "Review SA Q11 - Sharing a sum in a given ratio",
    vars="""p1 : 1+rand(6);
p2 : 1+rand(6);
parts : p1+p2;
unit : 20*(1+rand(20));
tot : parts*unit;
t1 : p1*unit;  t2 : p2*unit;
halfval : float(tot/2);""",
    text=r"""<p>If a sum of \( \${@tot@} \) were to be shared among a group of people in
the ratio \( {@p1@} : {@p2@} \), how much would each person receive?</p>""",
    gf=r"""\[ \text{Total parts} = {@parts@}, \qquad
   \text{one part} = {@tot@} \div {@parts@} = {@unit@} \]
\[ \${@t1@} \text{ and } \${@t2@}, \qquad {@t1@}+{@t2@} = {@tot@} \]""",
    note=r"\( {@tot@}\div{@p1@}:{@p2@} \)",
    parts_n=2, tas=["t1", "t2"], equal_val="halfval",
))

A(nq(
    "rev-sa-12-pizza-dough",
    "Review SA Q12 - Using a ratio to scale a recipe",
    vars="""rw : 2+rand(4);
rp : rw+1+rand(4);
mult : 3+rand(8);
plain : rp*mult;
ta1 : float(rw*mult);
w_swap : float(plain*rp/rw);""",
    text=r"""<p>A recipe for pizza dough requires \( {@rw@} \) parts wholemeal flour for
each \( {@rp@} \) parts plain flour. How many cups of wholemeal flour are needed if
\( {@plain@} \) cups of plain flour are used?</p>""",
    gf=r"""<p>The \({@plain@}\) cups of plain flour correspond to \({@rp@}\) parts, so
one part is \({@plain@} \div {@rp@} = {@mult@}\) cups. Then</p>
\[ \text{wholemeal} = {@rw@} \times {@mult@} = {@ta1@}\text{ cups} \]""",
    note=r"\( {@rw@}:{@rp@},\ {@plain@}\to{@ta1@} \)",
    unit_suffix=" cups",
    misc=[("w_swap", "<p>You scaled the wrong way round. There is <em>less</em> "
                     "wholemeal than plain flour in this recipe, so your answer "
                     "should be smaller than \\({@plain@}\\).</p>", "inverted")],
    tol="0.005",
))

A(nq2(
    "rev-sa-13-map-scale-metres",
    "Review SA Q13 - Actual distances from a map scale",
    design="Two map distances, one in centimetres and one in millimetres, so the "
           "second part needs an extra unit conversion before the scale is applied.",
    vars="""scale : 1000*[1,2,5][rand(3)+1];
cmA : (10+rand(90))/10;
mmB : 10*(5+rand(25));
cmB : float(mmB/10);
taA : float(round(100*cmA*scale/100)/100);
taB : float(round(100*cmB*scale/100)/100);
w_mmdirect : float(round(100*mmB*scale/100)/100);""",
    text=r"""<p>The scale on a map is \( 1 : {@scale@} \) (in cm). Find the actual
distance <strong>in metres</strong> between two markers if the distance on the map
is:</p>""",
    gf=r"""<p>Each map centimetre represents \({@scale@}\) cm on the ground, and there
are 100 cm in a metre.</p>
\[ \textbf{a}\quad {@cmA@}\text{ cm} \times {@scale@} \div 100 = {@taA@}\text{ m} \]
\[ \textbf{b}\quad {@mmB@}\text{ mm} = {@cmB@}\text{ cm}, \quad
   {@cmB@} \times {@scale@} \div 100 = {@taB@}\text{ m} \]
<p>In part <strong>b</strong> the map distance is in millimetres, but the scale is
quoted in centimetres &mdash; convert before scaling.</p>""",
    note=r"\( 1:{@scale@} \)",
    parts=[
        dict(prompt=r"\( {@cmA@} \) cm", ta="taA", suffix=" m", tol="0.02",
             generic="<p>Not correct. Multiply by the scale, then convert "
                     "centimetres to metres.</p>"),
        dict(prompt=r"\( {@mmB@} \) mm", ta="taB", suffix=" m", tol="0.02",
             misc=[("w_mmdirect", "<p>You applied the scale to the millimetre figure. "
                                  "The scale is quoted in centimetres, so convert "
                                  "\\({@mmB@}\\) mm to \\({@cmB@}\\) cm first.</p>",
                    "nounitconv")],
             generic="<p>Not correct. Convert to centimetres, multiply by the scale, "
                     "then convert to metres.</p>"),
    ],
))

A(nq(
    "rev-sa-14-mincemeat-cost",
    "Review SA Q14 - Unitary method with mass and cost",
    vars="""kg1 : 5*(1+rand(3));
perkg : 5*(1+rand(6));
cost1 : kg1*perkg;
kg2 : 1+rand(kg1-1);
ta1 : float(kg2*perkg);
w_unit : float(perkg);""",
    text=r"""<p>If \( {@kg1@} \) kilograms of mincemeat costs \( \${@cost1@} \), how much
does \( {@kg2@} \) kilograms cost?</p>""",
    gf=r"""\[ \text{One kilogram} = \${@cost1@} \div {@kg1@} = \${@perkg@} \]
\[ \${@perkg@} \times {@kg2@} = \${@ta1@} \]""",
    note=r"\( {@kg1@}\to\${@cost1@},\ {@kg2@}\to\${@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_unit", "<p>That is the cost of one kilogram &mdash; now multiply by "
                     "\\({@kg2@}\\).</p>", "unitonly")],
))

A(nq(
    "rev-sa-15-truck-fuel",
    "Review SA Q15 - Unitary method with fuel and distance",
    vars="""L1 : 2*(4+rand(8));
kmperL : 5+rand(4);
km1 : L1*kmperL;
L2 : L1+2*(1+rand(15));
ta1 : float(round(100*L2*kmperL)/100);
w_inv : float(round(100*L2/kmperL)/100);""",
    text=r"""<p>A truck uses \( {@L1@} \) litres of petrol to travel \( {@km1@} \) km.
How far will it travel on \( {@L2@} \) litres?</p>""",
    gf=r"""\[ \text{Kilometres per litre} = \frac{ {@km1@} }{ {@L1@} } = {@kmperL@} \]
\[ {@kmperL@} \times {@L2@} = {@ta1@}\text{ km} \]""",
    note=r"\( {@kmperL@}\text{km/L},\ {@L2@}\to{@ta1@} \)",
    unit_suffix=" km",
    misc=[("w_inv", "<p>You divided by the rate. More petrol means further travelled "
                    "&mdash; multiply.</p>", "inverted")],
    tol="0.02",
))
