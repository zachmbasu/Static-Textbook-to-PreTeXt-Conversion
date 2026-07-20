"""Exercises 1A (Percentages) and 1B (Percentage increase and decrease).

One randomised STACK question per numbered exercise. Where the printed exercise
lists parts a-j that drill the same skill on different numbers, the randomisation
covers that spread: a student who re-attempts the question meets the other cases.
Where the parts ask genuinely different things (find the discount, then the sale
price), they are kept as separate inputs with separate PRTs so partial credit
survives.
"""

from stackgen import Q, num, alg, mcq, chain, PRT, Node
from qhelp import nq, nq2, TOL, TOL_TIGHT, TOL_WHOLE

EX_AB = []
A = EX_AB.append

# ====================================================================== 1A ===
# Building understanding

A(Q(
    label="ex1a-01-percentage-as-fraction-over-100",
    name="Exercise 1A Q1 - Percentages as fractions out of 100",
    design="Percentages are drawn coprime to 100 so that p/100 is already in "
           "lowest terms. Without that, STACK's auto-simplification would rewrite "
           "94/100 as 47/50 and the 'out of 100' instruction could not be marked.",
    vars="""plist : [3,7,9,11,13,17,19,21,23,27,29,31,33,37,39,41,43,47,49,51,53,
         57,59,61,63,67,69,71,73,77,79,81,83,87,89,91,93,97,99];
p : plist[rand(length(plist))+1];
ta1 : p/100;
w_flip : 100/p;""",
    text=r"""<p>Express \( {@p@}\% \) as a fraction out of 100.</p>
<div><p>Answer: [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<p><em>Type it as a fraction, for example <code>17/100</code>.</em></p>""",
    gf=r"""<p>Per cent means &quot;by the hundred&quot;, so \({@p@}\%\) is
\({@p@}\) parts out of every 100:</p>
\[ {@p@}\% = \frac{ {@p@} }{100} \]""",
    note=r"\( {@p@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1", forbidfloat=1, checktype=1)],
    prts=[chain("prt1", "AlgEquiv", "", misconceptions=[
        ("w_flip", "<p>You have written the reciprocal. The percentage goes on top "
                   "and 100 underneath.</p>", "reciprocal"),
    ], generic="<p>Not correct. Write the percentage over a denominator of 100.</p>")],
    tests=[("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
           ("Reciprocal", {"ans1": "w_flip"}, [("prt1", 0, "prt1-reciprocal")]),
           ("Wrong", {"ans1": "ev(ta1/7,simp)"}, [("prt1", 0, "prt1-wrong")])],
))

A(Q(
    label="ex1a-02-percentage-as-fraction-simplified",
    name="Exercise 1A Q2 - Percentages as fractions, simplified",
    design="Percentages share a factor with 100 so a genuine cancellation is "
           "always needed; requirelowestterms enforces the instruction.",
    vars="""plist : [2,4,5,6,8,10,12,14,15,16,18,20,22,24,25,26,28,30,32,34,35,36,
         38,40,42,44,45,46,48,50,52,54,55,56,58,60,62,64,65,66,68,70,72,75,80,85,90,95];
p : plist[rand(length(plist))+1];
ta1 : p/100;
w_over100 : 'p/100;""",
    text=r"""<p>Write \( {@p@}\% \) as a fraction, simplifying where possible.</p>
<div><p>Answer: [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""\[ {@p@}\% = \frac{ {@p@} }{100} = {@ta1@} \]
<p>Divide the numerator and the denominator by their highest common factor.</p>""",
    note=r"\( {@p@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1", forbidfloat=1, lowestterms=1, checktype=1)],
    prts=[chain("prt1", "AlgEquiv", "",
                generic="<p>Not correct. Write the percentage over 100, then cancel "
                        "the highest common factor.</p>")],
    tests=[("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
           ("Wrong", {"ans1": "ev(ta1/3,simp)"}, [("prt1", 0, "prt1-wrong")])],
))

A(nq(
    "ex1a-03-hundredths-to-percentage",
    "Exercise 1A Q3 - Fractions with denominator 100 as percentages",
    vars="""n : 2+rand(97);
ta1 : float(n);
w_dec : float(n/100);""",
    text=r"""<p>Rewrite \( \displaystyle\frac{ {@n@} }{100} \) as a percentage.</p>""",
    gf=r"""\[ \frac{ {@n@} }{100} \times 100 = {@ta1@} \]
<p>A fraction whose denominator is already 100 can be read straight off as a
percentage: \( \frac{ {@n@} }{100} = {@ta1@}\% \).</p>""",
    note=r"\( {@n@}/100 = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_dec", "<p>That is the fraction as a decimal. A fraction over 100 is "
                    "already a number of hundredths, so the percentage is the "
                    "numerator itself.</p>", "asdecimal")],
    tol=TOL_TIGHT,
))

A(nq(
    "ex1a-04-simple-fraction-to-percentage",
    "Exercise 1A Q4 - Converting simple fractions to percentages",
    design="Denominators restricted to factors of 100 so every variant gives a "
           "whole-number percentage, as in the printed parts (1/2, 2/5, 1/4).",
    vars="""dd : [2,4,5,10,20,25,50][rand(7)+1];
nn : 1+rand(dd-1);
ta1 : float(100*nn/dd);
w_dec : float(nn/dd);
w_inv : float(100*dd/nn);""",
    text=r"""<p>Convert \( \displaystyle\frac{ {@nn@} }{ {@dd@} } \) to a percentage
by multiplying by 100.</p>""",
    gf=r"""\[ \frac{ {@nn@} }{ {@dd@} } \times 100 = {@ta1@} \]
<p>So \( \frac{ {@nn@} }{ {@dd@} } = {@ta1@}\% \).</p>""",
    note=r"\( {@nn@}/{@dd@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_dec", "<p>That is the fraction as a decimal &mdash; you still need to "
                    "multiply by 100.</p>", "asdecimal"),
          ("w_inv", "<p>You divided the wrong way round. The denominator is the "
                    "whole.</p>", "inverted")],
    tol=TOL_TIGHT,
))

A(nq(
    "ex1a-05-decimal-to-percentage",
    "Exercise 1A Q5 - Converting decimals to percentages",
    vars="""k : 100+rand(900);
dec : k/1000;
ta1 : float(k/10);
w_same : float(dec);
w_div : float(dec/100);""",
    text=r"""<p>Convert \( {@dec@} \) to a percentage by multiplying by 100.</p>""",
    gf=r"""\[ {@dec@} \times 100 = {@ta1@} \]
<p>So \( {@dec@} = {@ta1@}\% \).</p>""",
    note=r"\( {@dec@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_same", "<p>That is the decimal unchanged. Multiply by 100.</p>", "unchanged"),
          ("w_div", "<p>You divided by 100. Converting <em>to</em> a percentage means "
                    "multiplying.</p>", "divided")],
    tol=TOL_TIGHT,
))

# Developing understanding

A(nq(
    "ex1a-06-mixed-to-percentage",
    "Exercise 1A Q6 - Expressing fractions and decimals as percentages",
    design="Randomly presents either a fraction or a decimal (the printed exercise "
           "mixes both across parts a-j), including values above 1 so students meet "
           "percentages over 100%.",
    vars="""isfrac : rand(2);
dd : [2,4,5,8,10,20,25][rand(7)+1];
nn : 1+rand(2*dd);              /* may exceed dd, giving over 100% */
k  : 1+rand(4000);
dec : k/1000;
shown : if isfrac=1 then nn/dd else dec;
ta1 : float(100*shown);
w_same : float(shown);
w_div : float(shown/100);""",
    text=r"""<p>Express \( {@shown@} \) as a percentage.</p>""",
    gf=r"""\[ {@shown@} \times 100 = {@ta1@} \]
<p>So \( {@shown@} = {@ta1@}\% \). Note that a value greater than 1 gives a
percentage greater than \(100\%\) &mdash; that is perfectly normal.</p>""",
    note=r"\( {@shown@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_same", "<p>Multiply by 100 to convert to a percentage.</p>", "unchanged"),
          ("w_div", "<p>You divided by 100 instead of multiplying.</p>", "divided")],
    tol=TOL_TIGHT,
))

A(nq2(
    "ex1a-07-percentage-to-fraction-and-decimal",
    "Exercise 1A Q7 - Percentages as common fractions and as decimals",
    design="The printed exercise asks both forms of the same percentage, so the two "
           "parts share one randomised value and are marked independently.",
    vars="""plist : [5,8,12,15,20,24,25,30,35,36,40,44,45,48,50,52,55,60,64,65,68,
         70,72,75,80,84,85,88,90,92,95,96];
p : plist[rand(length(plist))+1];
tafr : p/100;
tadec : float(p/100);
w_flip : 100/p;
w_same : float(p);""",
    text=r"""<p>Express \( {@p@}\% \) as:</p>""",
    gf=r"""\[ {@p@}\% = \frac{ {@p@} }{100} = {@tafr@} \qquad\text{and}\qquad
{@p@}\% = {@tadec@} \]
<p>Both come from the same step &mdash; dividing by 100. One is left as an exact
fraction in lowest terms, the other written in decimal form.</p>""",
    note=r"\( {@p@}\% = {@tafr@} = {@tadec@} \)",
    parts=[
        dict(prompt="a common fraction in its lowest terms:", ta="tafr", tol="",
             misc=[("w_flip", "<p>That is the reciprocal. The percentage goes on "
                              "top, 100 underneath.</p>", "reciprocal")],
             generic="<p>Not correct. Write the percentage over 100 and cancel.</p>"),
        dict(prompt="a decimal:", ta="tadec", tol=TOL_TIGHT,
             misc=[("w_same", "<p>That is the percentage itself. Divide by 100 to "
                              "get the decimal.</p>", "unchanged")],
             generic="<p>Not correct. Divide the percentage by 100.</p>"),
    ],
))
# Part (a) must be marked exactly, not numerically: swap in an AlgEquiv tree.
EX_AB[-1].prts[0] = chain("prt1", "AlgEquiv", "", ta="tafr", sans="ans1",
                          misconceptions=[("w_flip",
                              "<p>That is the reciprocal. The percentage goes on "
                              "top, 100 underneath.</p>", "reciprocal")],
                          generic="<p>Not correct. Write the percentage over 100 "
                                  "and cancel.</p>")
EX_AB[-1].inputs[0] = num("ans1", "tafr", forbidfloat=1, lowestterms=1, checktype=1)

A(nq(
    "ex1a-08-percentage-of-quantity-3sf",
    "Exercise 1A Q8 - Finding a percentage of a quantity, to 3 significant figures",
    design="Deliberately untidy percentages and amounts so rounding to three "
           "significant figures is a real step, matching the printed parts.",
    vars="""p : (5+rand(2000))/100;        /* 0.05 .. 20.05 % */
amt : 10+rand(99990);
exact : float(p/100*amt);
ta1 : float(ev(signum(exact)*10^(floor(log(abs(exact))/log(10))-2)
        *round(abs(exact)/10^(floor(log(abs(exact))/log(10))-2)),simp));
w_unrounded : exact;""",
    text=r"""<p>Find \( {@p@}\% \) of \( {@amt@} \), correct to
<strong>three significant figures</strong>.</p>""",
    gf=r"""\[ {@p@}\% \text{ of } {@amt@} = \frac{ {@p@} }{100} \times {@amt@}
   = {@exact@}\ldots \]
<p>Rounded to three significant figures this is \({@ta1@}\).</p>""",
    note=r"\( {@p@}\%\text{ of }{@amt@} = {@ta1@} \)",
    misc=[],
    tol="0.6",
    generic="<p>Not correct. Write the percentage as a fraction out of 100, multiply "
            "by the quantity, then round to three significant figures.</p>",
))

A(nq(
    "ex1a-09-class-percentage",
    "Exercise 1A Q9 - Expressing a count as a percentage of a class",
    vars="""tot : [20,25,35,40,50][rand(5)+1];
part : 5+rand(tot-6);
ta1 : float(round(10000*part/tot)/100);
w_inv : float(round(10000*tot/part)/100);
w_comp : float(100-ta1);""",
    text=r"""<p>From a class, \( {@part@} \) out of \( {@tot@} \) students wanted to
take part in a project. What percentage of the class wanted to take part?
Give your answer correct to two decimal places if it is not exact.</p>""",
    gf=r"""\[ \frac{ {@part@} }{ {@tot@} } \times 100 = {@ta1@} \]
<p>So \({@ta1@}\%\) of the class wanted to take part.</p>""",
    note=r"\( {@part@}/{@tot@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_comp", "<p>That is the percentage who did <em>not</em> want to take "
                     "part.</p>", "complement"),
          ("w_inv", "<p>You divided the wrong way round &mdash; the class size is "
                    "the whole.</p>", "inverted")],
))

A(nq(
    "ex1a-10-flock-percentage",
    "Exercise 1A Q10 - Percentage of a flock lost",
    vars="""tot : 100*(4+rand(17));
lost : 50*(1+rand(floor(tot/100)));
ta1 : float(round(10000*lost/tot)/100);
w_left : float(100-ta1);""",
    text=r"""<p>A farmer lost \( {@lost@} \) sheep out of a flock of \( {@tot@} \)
during a drought. What percentage of the flock were lost?</p>""",
    gf=r"""\[ \frac{ {@lost@} }{ {@tot@} } \times 100 = {@ta1@} \]
<p>So \({@ta1@}\%\) of the flock were lost.</p>""",
    note=r"\( {@lost@}/{@tot@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_left", "<p>That is the percentage of the flock that <em>survived</em>. "
                     "Re-read which group the question asks about.</p>", "complement")],
))

A(nq(
    "ex1a-11-satisfactory-globes",
    "Exercise 1A Q11 - Percentage satisfactory, to one decimal place",
    design="The trap here is answering about the defective globes rather than the "
           "satisfactory ones, so that complement gets its own diagnostic.",
    vars="""tot : 20*(10+rand(21));
bad : 5+rand(30);
good : tot-bad;
ta1 : float(round(1000*good/tot)/10);
w_bad : float(round(1000*bad/tot)/10);""",
    text=r"""<p>In a laboratory test on \( {@tot@} \) light globes, \( {@bad@} \)
globes were found to be defective. What percentage were satisfactory, correct to
<strong>one decimal place</strong>?</p>""",
    gf=r"""<p>First find how many were satisfactory:</p>
\[ {@tot@} - {@bad@} = {@good@} \]
\[ \frac{ {@good@} }{ {@tot@} } \times 100 = {@ta1@} \]
<p>So \({@ta1@}\%\) were satisfactory.</p>""",
    note=r"\( {@good@}/{@tot@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_bad", "<p>That is the percentage that were <em>defective</em>. Subtract "
                    "from the total first to find how many were satisfactory.</p>",
           "defective")],
    tol="0.05",
))

A(nq(
    "ex1a-12-points-percentage",
    "Exercise 1A Q12 - Points scored as a percentage of points against",
    design="The two numbers are close, so the answer is near 100% and the "
           "'which is the base?' decision genuinely matters.",
    vars="""against : 10*(20+rand(40));
scored : 10*(20+rand(40));
ta1 : float(round(10000*scored/against)/100);
w_inv : float(round(10000*against/scored)/100);""",
    text=r"""<p>After three rounds of a competition, a basketball team had scored
\( {@scored@} \) points, and \( {@against@} \) points had been scored against them.
Express the points scored by the team as a percentage of the points scored against
them. Give the answer <strong>to two decimal places</strong>.</p>""",
    gf=r"""\[ \frac{ {@scored@} }{ {@against@} } \times 100 = {@ta1@} \]
<p>So the team scored \({@ta1@}\%\) of the points scored against them. A value above
\(100\%\) means they outscored their opponents.</p>""",
    note=r"\( {@scored@}/{@against@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_inv", "<p>You divided the wrong way round. &quot;A as a percentage of "
                    "B&quot; means \\(\\frac{A}{B}\\times 100\\) &mdash; B is the "
                    "base.</p>", "inverted")],
))

A(nq(
    "ex1a-13-year-level-percentage",
    "Exercise 1A Q13 - Percentage of students in a year level",
    vars="""tot : 400+rand(400);
yr : 80+rand(120);
ta1 : float(round(100*yr/tot));
w_inv : float(round(100*tot/yr));""",
    text=r"""<p>In a school of \( {@tot@} \) students, \( {@yr@} \) are in Year 10.
What percentage of the students are in Year 10? Give your answer
<strong>to the nearest whole number</strong>.</p>""",
    gf=r"""\[ \frac{ {@yr@} }{ {@tot@} } \times 100 = {@ta1@} \]
<p>So about \({@ta1@}\%\) of the students are in Year 10.</p>""",
    note=r"\( {@yr@}/{@tot@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_inv", "<p>You divided the wrong way round &mdash; the school roll is "
                    "the whole.</p>", "inverted")],
    tol=TOL_WHOLE,
))

A(nq(
    "ex1a-14-cm-as-percentage-of-m",
    "Exercise 1A Q14 - Expressing centimetres as a percentage of metres",
    design="Centimetres against metres: the unit conversion is the assessed step.",
    vars="""m : 2+rand(8);
cmtot : 100*m;
pc : [5,10,15,20,25,30,40,50,60,75][rand(10)+1];
cm : pc/100*cmtot;
ta1 : float(pc);
w_nounits : float(100*cm/m);""",
    text=r"""<p>Express \( {@cm@} \) cm as a percentage of \( {@m@} \) m.</p>""",
    gf=r"""<p>Convert the metres to centimetres so both quantities share a unit:</p>
\[ {@m@}\text{ m} = {@m@}\times 100 = {@cmtot@}\text{ cm} \]
\[ \frac{ {@cm@} }{ {@cmtot@} } \times 100 = {@ta1@} \]""",
    note=r"\( {@cm@}\text{cm of }{@m@}\text{m} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_nounits", "<p>You compared centimetres directly with metres. Convert "
                        "the \\({@m@}\\) m into centimetres first &mdash; there are "
                        "100 cm in 1 m.</p>", "nounitconv")],
))

A(nq(
    "ex1a-15-population-under-16",
    "Exercise 1A Q15 - Percentage of a population under 16",
    design="Population given in millions and the count in plain units, so students "
           "must reconcile the two scales before dividing.",
    vars="""mill : (200+rand(300))/100;      /* 2.00 .. 5.00 million */
tot : mill*1000000;
under : 100*round((0.2+rand(40)/100)*tot/100);
ta1 : float(round(10000*under/tot)/100);
w_scale : float(round(10000*under/mill)/100);""",
    text=r"""<p>In a population of \( {@mill@} \) million people, \( {@under@} \) are
under the age of 16. Calculate the percentage, <strong>to two decimal places</strong>,
of the population who are under the age of 16.</p>""",
    gf=r"""<p>First write the population in full:</p>
\[ {@mill@}\text{ million} = {@tot@} \]
\[ \frac{ {@under@} }{ {@tot@} } \times 100 = {@ta1@} \]
<p>So \({@ta1@}\%\) of the population are under 16.</p>""",
    note=r"\( {@under@}/{@tot@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_scale", "<p>You divided by the number of <em>millions</em> rather than "
                      "by the population itself. Write \\({@mill@}\\) million out in "
                      "full first.</p>", "scaleerror")],
))

A(nq(
    "ex1a-16-profit-as-percentage-of-cost",
    "Exercise 1A Q16 - Profit as a percentage of production cost",
    design="The base is the production cost, not the selling price -- that choice is "
           "the whole point of the exercise, so the wrong base is diagnosed.",
    vars="""cost : (30+rand(90))/100;       /* $0.30 .. $1.19 */
sell : cost + (50+rand(200))/100;
profit : float(sell-cost);
ta1 : float(round(10000*profit/cost)/100);
w_onsell : float(round(10000*profit/sell)/100);""",
    text=r"""<p>The cost of producing a chocolate bar that sells for \( \${@sell@} \)
is \( \${@cost@} \). Calculate the profit made on a bar of chocolate as a percentage
of the production cost of a bar of chocolate. Give your answer
<strong>to two decimal places</strong>.</p>""",
    gf=r"""\[ \text{Profit} = {@sell@} - {@cost@} = {@profit@} \]
\[ \frac{ {@profit@} }{ {@cost@} } \times 100 = {@ta1@} \]
<p>The question asks for the profit as a percentage of the <em>production cost</em>,
so the cost is what goes on the bottom.</p>""",
    note=r"\( {@profit@}/{@cost@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onsell", "<p>You used the <em>selling price</em> as the base. The "
                       "question asks for the profit as a percentage of the "
                       "<em>production cost</em>.</p>", "wrongbase")],
))

# Testing understanding

A(nq(
    "ex1a-17-percent-more-than",
    "Exercise 1A Q17 - Working with 'per cent more than'",
    vars="""base : 20*(4+rand(17));
pc : [5,10,15,20,25][rand(5)+1];
ta1 : float(base*(100+pc)/100);
w_justpc : float(base*pc/100);
w_less : float(base*(100-pc)/100);""",
    text=r"""<p>Kate and Tim were distributing letters. Tim had \( {@pc@}\% \) more
letters than Kate. Kate had \( {@base@} \) letters. How many did Tim have?</p>""",
    gf=r"""<p>Tim had \({@pc@}\%\) more than Kate, so he had
\((100+{@pc@})\% = {@100+pc@}\%\) of Kate's total:</p>
\[ \frac{ {@100+pc@} }{100} \times {@base@} = {@ta1@} \]
<p>The percentage is always taken of the quantity being compared <em>to</em> &mdash;
here, Kate's \({@base@}\) letters.</p>""",
    note=r"\( {@base@} + {@pc@}\% = {@ta1@} \)",
    misc=[("w_justpc", "<p>That is \\({@pc@}\\%\\) of Kate's letters, i.e. the extra "
                       "amount. Add it to Kate's total.</p>", "extraonly"),
          ("w_less", "<p>Tim had <em>more</em> letters than Kate, so your answer "
                     "should be larger than \\({@base@}\\).</p>", "subtracted")],
))

A(nq(
    "ex1a-18-percent-less-than",
    "Exercise 1A Q18 - Working with 'per cent less than'",
    vars="""base : 10*(3+rand(15));
pc : [10,20,25,30,40,50][rand(6)+1];
ta1 : float(base*(100-pc)/100);
w_justpc : float(base*pc/100);
w_more : float(base*(100+pc)/100);""",
    text=r"""<p>Martin and Simon were comparing their marble collections. Martin had
\( {@pc@}\% \) fewer marbles than Simon. Simon had \( {@base@} \) marbles. How many
marbles did Martin have?</p>""",
    gf=r"""<p>Martin had \({@pc@}\%\) fewer than Simon, so he had
\((100-{@pc@})\% = {@100-pc@}\%\) of Simon's total:</p>
\[ \frac{ {@100-pc@} }{100} \times {@base@} = {@ta1@} \]""",
    note=r"\( {@base@} - {@pc@}\% = {@ta1@} \)",
    misc=[("w_justpc", "<p>That is \\({@pc@}\\%\\) of Simon's marbles, i.e. the "
                       "shortfall. Subtract it from Simon's total.</p>", "gaponly"),
          ("w_more", "<p>Martin had <em>fewer</em> marbles, so your answer should be "
                     "smaller than \\({@base@}\\).</p>", "added")],
))

A(nq(
    "ex1a-19-reverse-percentage",
    "Exercise 1A Q19 - Finding the whole from a known percentage",
    design="A reverse-percentage problem: the given amount IS the percentage, so "
           "the classic error is to take that percentage of it again.",
    vars="""pc : [10,20,25,30,40,50,60,75][rand(8)+1];
whole : 10*(2+rand(19));
have : pc/100*whole;
ta1 : float(whole);
w_takepc : float(pc/100*have);
w_addpc : float(have*(100+pc)/100);""",
    text=r"""<p>Ruby wanted to decorate the local hall for her party. She had
\( {@have@} \) balloons. This was only \( {@pc@}\% \) of the balloons that she
required. How many balloons did she need in total?</p>""",
    gf=r"""<p>\({@have@}\) balloons represent \({@pc@}\%\) of the total, so one per cent
is \( {@have@} \div {@pc@} \) balloons, and the total (\(100\%\)) is</p>
\[ \frac{ {@have@} }{ {@pc@} } \times 100 = {@ta1@} \]
<p>This is a <em>reverse</em> percentage: you are given the part and asked for the
whole, so you divide by the percentage rather than multiplying by it.</p>""",
    note=r"\( {@have@} = {@pc@}\% \Rightarrow {@ta1@} \)",
    misc=[("w_takepc", "<p>You took \\({@pc@}\\%\\) <em>of</em> the balloons she "
                       "already has. She <em>has</em> \\({@pc@}\\%\\) &mdash; you "
                       "need to work back to \\(100\\%\\).</p>", "forwardpc"),
          ("w_addpc", "<p>Adding \\({@pc@}\\%\\) does not undo the problem: "
                      "\\({@have@}\\) is \\({@pc@}\\%\\) of the answer, not "
                      "\\({@100-pc@}\\%\\) short of it.</p>", "addedpc")],
))

# ====================================================================== 1B ===
# Building understanding

A(nq2(
    "ex1b-01-watch-discount",
    "Exercise 1B Q1 - Discount and sale price of a watch",
    vars="""pc : 5*(2+rand(7));
price : 10*(5+rand(46));
tadisc : float(pc/100*price);
tasale : float(price-tadisc);
w_add : float(price+tadisc);""",
    text=r"""<p>A \( \${@price@} \) watch is for sale with a \( {@pc@}\% \) discount.</p>""",
    gf=r"""\[ {@pc@}\% \text{ of } {@price@} = \frac{ {@pc@} }{100}\times{@price@} = {@tadisc@} \]
\[ \text{Sale price} = {@price@} - {@tadisc@} = {@tasale@} \]""",
    note=r"\( {@price@} - {@pc@}\% : {@tadisc@}, {@tasale@} \)",
    parts=[
        dict(prompt=f"By finding the percentage of the marked price, work out how "
                    "much the discount is.", ta="tadisc", prefix="$ ",
             generic="<p>Not correct. Write the percentage as a fraction out of 100 "
                     "and multiply by the marked price.</p>"),
        dict(prompt="What will be the new sale price of the watch?", ta="tasale",
             prefix="$ ",
             misc=[("w_add", "<p>A discount makes the price <em>lower</em>. Subtract "
                             "the discount from the marked price.</p>", "added")],
             generic="<p>Not correct. Subtract the discount from the marked price.</p>"),
    ],
))

A(nq2(
    "ex1b-02-hourly-rate-increase",
    "Exercise 1B Q2 - Increase and new hourly rate",
    vars="""pc : 5*(1+rand(5));
rate : 5*(4+rand(13));
tainc : float(pc/100*rate);
tanew : float(rate+tainc);
w_sub : float(rate-tainc);""",
    text=r"""<p>Sally's hourly work rate of \( \${@rate@} \) is increased by
\( {@pc@}\% \).</p>""",
    gf=r"""\[ {@pc@}\% \text{ of } {@rate@} = {@tainc@} \]
\[ \text{New rate} = {@rate@} + {@tainc@} = {@tanew@} \]
<p>Equivalently, the new rate is \({@100+pc@}\%\) of the old rate.</p>""",
    note=r"\( {@rate@} + {@pc@}\% : {@tainc@}, {@tanew@} \)",
    parts=[
        dict(prompt="By how much will her hourly rate be increased?", ta="tainc",
             prefix="$ ",
             generic="<p>Not correct. Find the percentage of the original rate.</p>"),
        dict(prompt="What is her new hourly rate?", ta="tanew", prefix="$ ",
             misc=[("w_sub", "<p>The rate <em>increased</em>, so add the increase to "
                             "the original.</p>", "subtracted")],
             generic="<p>Not correct. Add the increase to the original rate.</p>"),
    ],
))

A(nq2(
    "ex1b-03-book-decrease",
    "Exercise 1B Q3 - Decrease and new price of a book",
    vars="""pc : [4,5,8,10,12,15,20][rand(7)+1];
price : 5*(3+rand(10));
tadec : float(pc/100*price);
tanew : float(price-tadec);
w_add : float(price+tadec);""",
    text=r"""<p>The price of a \( \${@price@} \) book is decreased by \( {@pc@}\% \).</p>""",
    gf=r"""\[ {@pc@}\% \text{ of } {@price@} = {@tadec@} \]
\[ \text{New price} = {@price@} - {@tadec@} = {@tanew@} \]""",
    note=r"\( {@price@} - {@pc@}\% : {@tadec@}, {@tanew@} \)",
    parts=[
        dict(prompt="By how much is it decreased?", ta="tadec", prefix="$ ",
             generic="<p>Not correct. Find the percentage of the original price.</p>"),
        dict(prompt="What is the new price of the book?", ta="tanew", prefix="$ ",
             misc=[("w_add", "<p>The price <em>decreased</em>, so subtract.</p>",
                    "added")],
             generic="<p>Not correct. Subtract the decrease from the original price.</p>"),
    ],
))

# Developing understanding

A(nq2(
    "ex1b-04-jewellery-discount",
    "Exercise 1B Q4 - Discount and sale price on a marked watch",
    vars="""pc : 5*(2+rand(7));
price : 5*(20+rand(60));
tadisc : float(pc/100*price);
tasale : float(price-tadisc);
w_disc_as_sale : tadisc;""",
    text=r"""<p>A jewellery store has a promotion of \( {@pc@}\% \) discount on all
watches.</p>""",
    gf=r"""\[ \text{Discount} = \frac{ {@pc@} }{100}\times{@price@} = {@tadisc@} \]
\[ \text{Sale price} = {@price@} - {@tadisc@} = {@tasale@} \]""",
    note=r"\( {@price@} @ {@pc@}\% : {@tadisc@}, {@tasale@} \)",
    parts=[
        dict(prompt=f"How much discount will you get on a watch marked "
                    r"\( \${@price@} \)?", ta="tadisc", prefix="$ ",
             generic="<p>Not correct. Find the percentage of the marked price.</p>"),
        dict(prompt="What is the sale price of the watch?", ta="tasale", prefix="$ ",
             misc=[("w_disc_as_sale", "<p>That is the discount, not the price you "
                                      "pay.</p>", "gavediscount")],
             generic="<p>Not correct. Subtract the discount from the marked price.</p>"),
    ],
))

A(nq2(
    "ex1b-05-saving-and-sale-price",
    "Exercise 1B Q5 - Saving and sale price from a discount table",
    design="The printed exercise is a nine-row table of (normal price, % discount) "
           "with saving and sale price to complete. One randomised row reproduces "
           "each of those rows across attempts, including the fractional "
           "percentages such as 22.5% and 27.5%.",
    vars="""pclist : [5,10,15,20,22.5,25,27.5,30,33];
pc : pclist[rand(length(pclist))+1];
price : (500+rand(99500))/100;      /* $5.00 .. $1000.00 */
tasav : float(round(100*pc/100*price)/100);
tasale : float(round(100*(price-tasav))/100);
w_add : float(round(100*(price+tasav))/100);""",
    text=r"""<p>A store gave different savings discounts on a range of items in a sale.
An item has a normal price of \( \${@price@} \) with a discount of \( {@pc@}\% \).
Complete the row of the table, <strong>rounding to the nearest cent</strong>.</p>""",
    gf=r"""\[ \text{Saving} = \frac{ {@pc@} }{100}\times{@price@} = {@tasav@} \]
\[ \text{Sale price} = {@price@} - {@tasav@} = {@tasale@} \]""",
    note=r"\( {@price@} @ {@pc@}\% : {@tasav@}, {@tasale@} \)",
    parts=[
        dict(prompt="Saving:", ta="tasav", prefix="$ ",
             generic="<p>Not correct. The saving is the percentage of the normal price.</p>"),
        dict(prompt="Sale price:", ta="tasale", prefix="$ ",
             misc=[("w_add", "<p>A discount reduces the price &mdash; subtract the "
                             "saving.</p>", "added")],
             generic="<p>Not correct. Subtract the saving from the normal price.</p>"),
    ],
))

A(nq(
    "ex1b-06-employee-discount",
    "Exercise 1B Q6 - Price paid with an employee discount",
    design="Uses the printed 12.5% staff discount, so the percentage is not a whole "
           "number and students must handle the fraction.",
    vars="""pc : 12.5;
price : 2*(100+rand(651));
disc : float(pc/100*price);
ta1 : float(price-disc);
w_disc : disc;
w_add : float(price+disc);""",
    text=r"""<p>In a particular shop the employees are given a
\( 12\frac{1}{2}\% \) discount on any items they purchase. Calculate the actual price
an employee would pay for an item priced at \( \${@price@} \).</p>""",
    gf=r"""<p>\(12\frac{1}{2}\% = 12.5\%\), so</p>
\[ \text{Discount} = \frac{12.5}{100}\times{@price@} = {@disc@} \]
\[ \text{Price paid} = {@price@} - {@disc@} = {@ta1@} \]
<p>Equivalently, the employee pays \(87.5\%\) of the marked price.</p>""",
    note=r"\( {@price@} - 12.5\% = {@ta1@} \)",
    unit_prefix="$ ",
    misc=[("w_disc", "<p>That is the discount, not the price paid.</p>", "gavediscount"),
          ("w_add", "<p>A discount reduces the price.</p>", "added")],
))

A(nq2(
    "ex1b-07-cash-discount-multiple-items",
    "Exercise 1B Q7 - Total saving and amount paid on several items",
    design="Three items must be totalled before the percentage is applied; the "
           "common slip is discounting only one item, so that is diagnosed.",
    vars="""pc : [4,5,6,8,10][rand(5)+1];
p1 : (1000+rand(9000))/100;
p2 : (1000+rand(4000))/100;
p3 : (1000+rand(6000))/100;
tot : float(p1+p2+2*p3);
tasav : float(round(100*pc/100*tot)/100);
tapaid : float(round(100*(tot-tasav))/100);
w_oneitem : float(round(100*pc/100*p1)/100);""",
    text=r"""<p>A clothing store offers \( {@pc@}\% \) discount for cash sales. A
customer who paid cash purchased the following items: a pair of jeans at
\( \${@p1@} \), a leather belt at \( \${@p2@} \), and two jumpers at \( \${@p3@} \)
each. Calculate, <strong>to the nearest cent</strong>:</p>""",
    gf=r"""<p>First find the total bill:</p>
\[ {@p1@} + {@p2@} + 2\times{@p3@} = {@tot@} \]
\[ \text{Saving} = \frac{ {@pc@} }{100}\times{@tot@} = {@tasav@} \]
\[ \text{Paid} = {@tot@} - {@tasav@} = {@tapaid@} \]
<p>Note the two jumpers: the discount applies to the <em>whole</em> bill.</p>""",
    note=r"\( \text{total }{@tot@}, {@pc@}\% : {@tasav@}, {@tapaid@} \)",
    parts=[
        dict(prompt="the total savings", ta="tasav", prefix="$ ",
             misc=[("w_oneitem", "<p>You discounted only one item. Add up the cost "
                                 "of everything first &mdash; remember there are "
                                 "<em>two</em> jumpers.</p>", "oneitem")],
             generic="<p>Not correct. Total the bill first, then take the percentage.</p>"),
        dict(prompt="the actual amount paid for the goods.", ta="tapaid", prefix="$ ",
             generic="<p>Not correct. Subtract the total saving from the total bill.</p>"),
    ],
))

A(nq(
    "ex1b-08-production-increase",
    "Exercise 1B Q8 - New production figure after an increase",
    vars="""base : 1000*(6+rand(20));
pc : [4,5,6,8,10,12][rand(6)+1];
inc : float(pc/100*base);
ta1 : float(base+inc);
w_inc : inc;
w_dec : float(base-inc);""",
    text=r"""<p>The number of cars of a particular model produced by a company is
increased from \( {@base@} \) by \( {@pc@}\% \) over a 12-month period. In 12 months'
time, what is the new production figure?</p>""",
    gf=r"""\[ {@pc@}\% \text{ of } {@base@} = {@inc@} \]
\[ {@base@} + {@inc@} = {@ta1@} \]
<p>Equivalently, the new figure is \({@100+pc@}\%\) of \({@base@}\).</p>""",
    note=r"\( {@base@} + {@pc@}\% = {@ta1@} \)",
    misc=[("w_inc", "<p>That is the increase itself. Add it to the original figure.</p>",
           "increaseonly"),
          ("w_dec", "<p>Production <em>increased</em>, so the new figure is larger.</p>",
           "decreased")],
))

A(nq(
    "ex1b-09-depreciation",
    "Exercise 1B Q9 - Percentage decrease (depreciation)",
    vars="""orig : 100*(150+rand(200));
new : 100*(60+rand(100));
drop : float(orig-new);
ta1 : float(round(10000*drop/orig)/100);
w_onnew : float(round(10000*drop/new)/100);
w_ratio : float(round(10000*new/orig)/100);""",
    text=r"""<p>If a new car is sold for \( \${@orig@} \), and three years later it is
valued at \( \${@new@} \), calculate the percentage decrease (called depreciation)
<strong>to two decimal places</strong>.</p>""",
    gf=r"""\[ \text{Decrease} = {@orig@} - {@new@} = {@drop@} \]
\[ \frac{ {@drop@} }{ {@orig@} } \times 100 = {@ta1@} \]
<p>So the car depreciated by \({@ta1@}\%\). Percentage change is always measured
against the <em>original</em> value.</p>""",
    note=r"\( {@orig@}\to{@new@} = -{@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onnew", "<p>You divided by the <em>new</em> value. Percentage change is "
                      "measured against the original.</p>", "newbase"),
          ("w_ratio", "<p>That is the value <em>retained</em> as a percentage. The "
                      "question asks for the percentage lost.</p>", "retained")],
))

A(nq(
    "ex1b-10-tyre-life",
    "Exercise 1B Q10 - Percentage increase in tyre life",
    vars="""base : 1000*(15+rand(20));
pc : [8,10,12,15,20,25][rand(6)+1];
ta1 : float(base*(100+pc)/100);
w_inc : float(base*pc/100);""",
    text=r"""<p>A leading tyre manufacturer claims that a new tyre will average
\( {@pc@}\% \) more life than a previous tyre. The owner of a taxi fleet finds that
the previous tyre averaged \( {@base@} \) km before replacement. How many kilometres
should the new tyre average?</p>""",
    gf=r"""<p>\({@pc@}\%\) more means \({@100+pc@}\%\) of the old life:</p>
\[ \frac{ {@100+pc@} }{100} \times {@base@} = {@ta1@} \]""",
    note=r"\( {@base@} + {@pc@}\% = {@ta1@} \)",
    unit_suffix=" km",
    misc=[("w_inc", "<p>That is the extra distance. Add it to the original "
                    "\\({@base@}\\) km.</p>", "extraonly")],
))

A(nq(
    "ex1b-11-percentage-discount-table",
    "Exercise 1B Q11 - Calculating percentage discount from a price pair",
    design="Reproduces one row of the printed six-row table; the price pairs span "
           "small and large values so the arithmetic stays varied.",
    vars="""orig : (300+rand(499700))/100;      /* $3.00 .. $5000.00 */
sale : float(round(100*orig*(40+rand(55))/100)/100);
disc : float(orig-sale);
ta1 : float(round(100*disc/orig));
w_onsale : float(round(100*disc/sale));
w_paid : float(round(100*sale/orig));""",
    text=r"""<p>An item has a normal price of \( \${@orig@} \) and a selling price of
\( \${@sale@} \). Calculate the percentage discount,
<strong>to the nearest whole number</strong>.</p>""",
    gf=r"""\[ \text{Discount} = {@orig@} - {@sale@} = {@disc@} \]
\[ \frac{ {@disc@} }{ {@orig@} } \times 100 = {@ta1@} \]""",
    note=r"\( {@orig@}\to{@sale@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onsale", "<p>You divided by the selling price. A discount is measured "
                       "against the normal price.</p>", "salebase"),
          ("w_paid", "<p>That is the percentage you still pay, not the percentage "
                     "saved.</p>", "pctpaid")],
    tol=TOL_WHOLE,
))

A(nq(
    "ex1b-12-car-discount",
    "Exercise 1B Q12 - Percentage discount on a second-hand car",
    vars="""orig : 10*(800+rand(1200));
sale : 10*(500+rand(floor(orig/10)-500));
disc : float(orig-sale);
ta1 : float(round(10000*disc/orig)/100);
w_onsale : float(round(10000*disc/sale)/100);""",
    text=r"""<p>A second-hand car advertised for sale at \( \${@orig@} \) was sold for
\( \${@sale@} \). Calculate, <strong>to two decimal places</strong>, the percentage
discount obtained by the purchaser.</p>""",
    gf=r"""\[ \text{Discount} = {@orig@} - {@sale@} = {@disc@} \]
\[ \frac{ {@disc@} }{ {@orig@} } \times 100 = {@ta1@} \]""",
    note=r"\( {@orig@}\to{@sale@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onsale", "<p>You divided by the price actually paid. The discount is "
                       "measured against the advertised price.</p>", "salebase")],
))

A(nq(
    "ex1b-13-sports-discount-table",
    "Exercise 1B Q13 - Percentage discount on end-of-year sale items",
    design="One row of the printed sports-shop table; prices use the .99/.95 endings "
           "of the original so the rounding instruction bites.",
    vars="""endings : [0.99,0.95,0.00,0.49];
e1 : endings[rand(length(endings))+1];
orig : float(floor(10+rand(1090))+e1);
sale : float(round(100*orig*(50+rand(45))/100)/100);
disc : float(orig-sale);
ta1 : float(round(100*disc/orig));
w_onsale : float(round(100*disc/sale));""",
    text=r"""<p>A sport shop advertised an item in their end-of-year sale. Its normal
price is \( \${@orig@} \) and its selling price is \( \${@sale@} \). Calculate the
percentage discount, <strong>to the nearest whole number</strong>.</p>""",
    gf=r"""\[ \text{Discount} = {@orig@} - {@sale@} = {@disc@} \]
\[ \frac{ {@disc@} }{ {@orig@} } \times 100 = {@ta1@} \]""",
    note=r"\( {@orig@}\to{@sale@} = {@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onsale", "<p>Divide by the <em>normal</em> price, not the selling "
                       "price.</p>", "salebase")],
    tol=TOL_WHOLE,
))

A(nq(
    "ex1b-14-find-percentage-increase",
    "Exercise 1B Q14 - Finding the percentage increase applied",
    vars="""orig : 10*(2+rand(59));
pc : [5,10,12,15,20,25,30,40][rand(8)+1];
new : float(orig*(100+pc)/100);
inc : float(new-orig);
ta1 : float(pc);
w_onnew : float(round(10000*inc/new)/100);
w_ratio : float(round(10000*new/orig)/100);""",
    text=r"""<p>Find the percentage increase that has been applied when a price is
increased from \( \${@orig@} \) to \( \${@new@} \).</p>""",
    gf=r"""\[ \text{Increase} = {@new@} - {@orig@} = {@inc@} \]
\[ \frac{ {@inc@} }{ {@orig@} } \times 100 = {@ta1@} \]
<p>So the increase applied was \({@ta1@}\%\).</p>""",
    note=r"\( {@orig@}\to{@new@} = +{@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_onnew", "<p>You divided by the new price. Percentage increase is "
                      "measured against the original.</p>", "newbase"),
          ("w_ratio", "<p>That is the new price as a percentage of the old one. "
                      "Subtract \\(100\\%\\) to get the <em>increase</em>.</p>",
           "wholeratio")],
))

# Testing understanding

A(Q(
    label="ex1b-15-compare-two-changes",
    name="Exercise 1B Q15 - Comparing an increase with a decrease",
    design="Values are chosen so the two results are never equal and neither side "
           "always wins, so the student must actually compute both rather than "
           "learn a pattern. The comparison is asked as a choice, then justified "
           "by a numerical answer.",
    vars="""amtA : 10*(3+rand(10));
pcA : [5,10,15,20,25][rand(5)+1];
amtB : 10*(3+rand(10));
pcB : [5,8,10,12,15][rand(5)+1];
resA : float(amtA*(100+pcA)/100);
resB : float(amtB*(100-pcB)/100);
resA : if is(equal(resA,resB)) then float(resA+10) else resA;
tachoice : if is(resA > resB) then 1 else 2;
talarger : float(max(resA,resB));
lblA : sconcat("increasing $", string(amtA), " by ", string(pcA), "%");
lblB : sconcat("decreasing $", string(amtB), " by ", string(pcB), "%");
opts : [[1, is(equal(tachoice,1)), lblA], [2, is(equal(tachoice,2)), lblB]];""",
    text=r"""<p>Which results in the larger sum of money: increasing \( \${@amtA@} \)
by \( {@pcA@}\% \), or decreasing \( \${@amtB@} \) by \( {@pcB@}\% \)?</p>
<div><p>The larger sum comes from: [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<div><p>That larger sum is $ [[input:ans2]] [[validation:ans2]] [[feedback:prt2]]</p></div>""",
    gf=r"""<p>Work out both results and compare them.</p>
\[ {@amtA@} \text{ increased by } {@pcA@}\% = \frac{ {@100+pcA@} }{100}\times{@amtA@} = {@resA@} \]
\[ {@amtB@} \text{ decreased by } {@pcB@}\% = \frac{ {@100-pcB@} }{100}\times{@amtB@} = {@resB@} \]
<p>The larger sum is \(\${@talarger@}\).</p>
<p>A percentage on its own tells you nothing until you know what it is a percentage
<em>of</em> &mdash; a large percentage of a small amount can be less than a small
percentage of a large amount.</p>""",
    note=r"\( A={@resA@}, B={@resB@} \)",
    inputs=[mcq("ans1", "opts", type="radio"), num("ans2", "talarger")],
    prts=[
        chain("prt1", "AlgEquiv", "", ta="tachoice", sans="ans1",
              generic="<p>Not correct. Calculate both amounts before comparing "
                      "&mdash; the bigger percentage does not always win.</p>"),
        chain("prt2", "NumAbsolute", TOL, ta="talarger", sans="ans2",
              generic="<p>Not correct. Work out both results and give the larger "
                      "of the two.</p>"),
    ],
    tests=[
        ("Both correct", {"ans1": "tachoice", "ans2": "talarger"},
         [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct")]),
        ("Wrong comparison", {"ans1": "ev(3-tachoice,simp)", "ans2": "talarger"},
         [("prt1", 0, "prt1-wrong"), ("prt2", 1, "prt2-correct")]),
        ("Wrong value", {"ans1": "tachoice", "ans2": "ev(talarger+13,simp)"},
         [("prt1", 1, "prt1-correct"), ("prt2", 0, "prt2-wrong")]),
    ],
))

A(nq(
    "ex1b-16-percentage-taller",
    "Exercise 1B Q16 - What percentage taller is one person than another",
    design="Heights are close together, so an answer near 3-5% is expected; the "
           "classic error of using the taller person as the base is diagnosed.",
    vars="""h1 : (150+rand(40))/100;             /* shorter */
h2 : float(h1 + (2+rand(15))/100);    /* taller  */
diff : float(h2-h1);
ta1 : float(round(10000*diff/h1)/100);
w_ontall : float(round(10000*diff/h2)/100);
w_ratio : float(round(10000*h2/h1)/100);""",
    text=r"""<p>William is \( {@h1@} \) m tall and Jonathon is \( {@h2@} \) m tall.
What percentage taller is Jonathon than William? Give your answer
<strong>to two decimal places</strong>.</p>""",
    gf=r"""\[ \text{Difference} = {@h2@} - {@h1@} = {@diff@} \]
\[ \frac{ {@diff@} }{ {@h1@} } \times 100 = {@ta1@} \]
<p>&quot;Taller <em>than</em> William&quot; makes William's height the base, so his
height goes on the bottom.</p>""",
    note=r"\( {@h1@}\to{@h2@} = +{@ta1@}\% \)",
    unit_suffix=" %",
    misc=[("w_ontall", "<p>You used Jonathon's height as the base. &quot;Taller than "
                       "William&quot; means the comparison is against "
                       "<em>William's</em> height.</p>", "wrongbase"),
          ("w_ratio", "<p>That is Jonathon's height as a percentage of William's. "
                      "Subtract \\(100\\%\\) to get how much <em>taller</em> he "
                      "is.</p>", "wholeratio")],
))
