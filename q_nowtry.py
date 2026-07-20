"""
"Now try this" tasks from Chapter 1, as STACK questions.

The book numbers these 1-16 and 18-23; there is no "Now try this 17"
(Example 17 in section 1D is presented without a follow-up task). That gap is
preserved rather than silently renumbered.

Each question keeps the original task's mathematics and its printed Hints, which
become PRT feedback and general feedback. Numbers are randomised design-backwards
(choose the answer, then build the prompt) so every variant stays as clean as the
printed instance.
"""

from stackgen import Q, num, alg, chain, PRT, Node

NT = []

# --------------------------------------------------------------------- 1A ---

NT.append(Q(
    label="nt01-fraction-to-percentage",
    name="Now try this 1 - Converting a fraction to a percentage",
    design="Design-backwards: pick a nice target percentage, reduce it to a "
           "fraction, then scale numerator and denominator by m so the student "
           "must actually convert rather than read the answer off.",
    vars="""pclist : [5,10,15,20,25,30,40,50,60,70,75,80,90];
pc : pclist[rand(length(pclist))+1];
frac : pc/100;
m  : 2+rand(11);
dd : denom(frac)*m;      /* denominator shown to the student */
nn : num(frac)*m;        /* numerator shown to the student   */
ta1 : pc;                /* model answer: the percentage      */
w_dec : float(pc/100);   /* forgot to multiply by 100         */
w_inv : float(100*dd/nn);/* inverted the fraction             */""",
    text=r"""<p>Express \( \displaystyle\frac{ {@nn@} }{ {@dd@} } \) as a percentage.</p>
<div><p>Answer: [[input:ans1]] % [[validation:ans1]] [[feedback:prt1]]</p></div>
<p><em>Enter the number only &mdash; for example type <code>40</code> to mean 40%.</em></p>""",
    gf=r"""<p><strong>Hint 1.</strong> Multiply the fraction by 100.</p>
\[ \frac{ {@nn@} }{ {@dd@} } \times 100 = {@ta1@} \]
<p>So \( \frac{ {@nn@} }{ {@dd@} } \) is \( {@ta1@}\% \).</p>
<p>A percentage is a rate out of one hundred, so converting <em>to</em> a
percentage always means multiplying by 100.</p>""",
    note=r"\( {@nn@}/{@dd@} = {@ta1@}\% \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_dec", "<p>That is the fraction written as a <em>decimal</em>. "
                  "You still need to multiply by 100 to turn it into a percentage.</p>",
         "asdecimal"),
        ("w_inv", "<p>You appear to have divided the wrong way round. The "
                  "denominator is the whole; divide the numerator by it, then "
                  "multiply by 100.</p>", "inverted"),
    ], generic="<p>Not correct. Multiply the fraction by 100 and evaluate.</p>")],
    tests=[
        ("Correct percentage", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Gave the decimal", {"ans1": "w_dec"}, [("prt1", 0, "prt1-asdecimal")]),
        ("Inverted the fraction", {"ans1": "w_inv"}, [("prt1", 0, "prt1-inverted")]),
        ("Generic wrong", {"ans1": "ev(ta1+7,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt02-decimal-to-percentage",
    name="Now try this 2 - Converting a decimal to a percentage",
    design="Two-decimal-place values only, so the answer is a whole or one-dp "
           "percentage. Prohibit values that make the conversion trivial.",
    vars="""k  : 5+rand(90);          /* 5..94 */
dec : k/100;
ta1 : float(k);            /* the percentage */
w_div : float(k/10000);    /* divided by 100 instead of multiplying */
w_same : float(dec);       /* left it unchanged */""",
    text=r"""<p>Express \( {@dec@} \) as a percentage.</p>
<div><p>Answer: [[input:ans1]] % [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Multiply the decimal by 100.</p>
\[ {@dec@} \times 100 = {@ta1@} \]
<p>So \( {@dec@} = {@ta1@}\% \).</p>""",
    note=r"\( {@dec@} = {@ta1@}\% \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_same", "<p>That is the decimal you started with. To express it as a "
                   "percentage, multiply by 100.</p>", "unchanged"),
        ("w_div", "<p>You divided by 100. Converting <em>to</em> a percentage "
                  "means multiplying by 100.</p>", "divided"),
    ], generic="<p>Not correct. Multiply the decimal by 100.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Left unchanged", {"ans1": "w_same"}, [("prt1", 0, "prt1-unchanged")]),
        ("Divided by 100", {"ans1": "w_div"}, [("prt1", 0, "prt1-divided")]),
        ("Generic wrong", {"ans1": "ev(ta1+7,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt03-percentage-to-fraction",
    name="Now try this 3 - Converting a percentage to a fraction",
    design="Answer must be a fraction in lowest terms, so the input uses "
           "requirelowestterms and floats are forbidden. Percentages chosen to "
           "have a non-trivial common factor with 100.",
    vars="""pclist : [4,6,8,12,14,16,18,22,24,26,28,32,34,36,38,42,44,46,48,52,
          54,56,58,62,64,66,68,72,74,76,78,82,84,86,88,92,94,96,98];
pc : pclist[rand(length(pclist))+1];
ta1 : pc/100;                 /* auto-simplifies to lowest terms */
w_unsimp : 'pc/100;           /* correct value, not simplified   */
w_flip : 100/pc;              /* wrote the reciprocal            */""",
    text=r"""<p>Express \( {@pc@}\% \) as a fraction in its lowest terms.</p>
<div><p>Answer: [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<p><em>Type a fraction such as <code>3/4</code>. Do not give a decimal.</em></p>""",
    gf=r"""<p><strong>Hint 1.</strong> Remember that % means &quot;out of 100&quot;.</p>
<p><strong>Hint 2.</strong> Then divide numerator and denominator by their highest
common factor.</p>
\[ {@pc@}\% = \frac{ {@pc@} }{100} = {@ta1@} \]""",
    note=r"\( {@pc@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1", forbidfloat=1, lowestterms=1, checktype=1)],
    prts=[chain("prt1", "AlgEquiv", "", misconceptions=[
        ("w_flip", "<p>You have written the reciprocal. A percentage is a number "
                   "<em>out of</em> 100, so 100 belongs in the denominator.</p>",
         "reciprocal"),
    ], generic="<p>Not correct. Write the percentage over 100, then cancel the "
               "highest common factor.</p>")],
    tests=[
        ("Correct fraction", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Reciprocal", {"ans1": "w_flip"}, [("prt1", 0, "prt1-reciprocal")]),
        ("Generic wrong", {"ans1": "ev(ta1/3,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt04-percentage-to-decimal",
    name="Now try this 4 - Converting a percentage to a decimal",
    vars="""pc : 5+rand(90);
ta1 : float(pc/100);
w_mult : float(pc*100);   /* multiplied instead of divided */
w_same : float(pc);       /* left it unchanged             */""",
    text=r"""<p>Express \( {@pc@}\% \) as a decimal.</p>
<div><p>Answer: [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Start by writing it as a fraction out of 100.</p>
\[ {@pc@}\% = \frac{ {@pc@} }{100} = {@ta1@} \]
<p>Converting <em>from</em> a percentage means dividing by 100.</p>""",
    note=r"\( {@pc@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.00005", misconceptions=[
        ("w_same", "<p>That is the percentage itself. Divide by 100 to get the "
                   "decimal.</p>", "unchanged"),
        ("w_mult", "<p>You multiplied by 100. Converting <em>from</em> a "
                   "percentage means dividing by 100.</p>", "multiplied"),
    ], generic="<p>Not correct. Divide the percentage by 100.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Unchanged", {"ans1": "w_same"}, [("prt1", 0, "prt1-unchanged")]),
        ("Multiplied", {"ans1": "w_mult"}, [("prt1", 0, "prt1-multiplied")]),
        ("Generic wrong", {"ans1": "ev(ta1+0.5,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt05-percentage-of-quantity",
    name="Now try this 5 - Finding a percentage of a quantity",
    design="Amount chosen as a multiple of 10 and percentage a multiple of 5 so "
           "the answer is exact to the cent in every variant.",
    vars="""pc  : 5*(1+rand(15));        /* 5..75 in fives */
amt : 10*(3+rand(28));       /* $30..$300      */
ta1 : float(pc/100*amt);
w_dec : float(pc/100);       /* found the decimal, forgot the quantity */
w_sub : float(amt-ta1);      /* found the remaining part instead       */""",
    text=r"""<p>Find \( {@pc@}\% \) of \( \${@amt@} \).</p>
<div><p>Answer: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Write \({@pc@}\%\) as a fraction out of 100.</p>
<p><strong>Hint 2.</strong> Remember <em>of</em> means <em>multiply</em>.</p>
\[ {@pc@}\% \text{ of } {@amt@} = \frac{ {@pc@} }{100} \times {@amt@} = {@ta1@} \]
<p>So \({@pc@}\%\) of \(\${@amt@}\) is \(\${@ta1@}\).</p>""",
    note=r"\( {@pc@}\% \text{ of } {@amt@} = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_sub", "<p>That is the part <em>left over</em>. You were asked for "
                  "\\({@pc@}\\%\\) itself, not the remaining \\({@100-pc@}\\%\\).</p>",
         "complement"),
        ("w_dec", "<p>You converted the percentage to a decimal but did not "
                  "multiply by the quantity.</p>", "nomultiply"),
    ], generic="<p>Not correct. Write the percentage as a fraction out of 100 and "
               "multiply by the amount.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Complement", {"ans1": "w_sub"}, [("prt1", 0, "prt1-complement")]),
        ("Did not multiply", {"ans1": "w_dec"}, [("prt1", 0, "prt1-nomultiply")]),
        ("Generic wrong", {"ans1": "ev(ta1+11,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt06-quantity-as-percentage",
    name="Now try this 6 - Expressing a quantity as a percentage of another",
    design="Total chosen from divisors of 100-friendly values so the percentage "
           "is exact; part strictly between 1 and total-1.",
    vars="""tot : [20,25,40,50,80][rand(5)+1];
part : 1+rand(tot-1);
ta1 : float(100*part/tot);
w_inv : float(100*tot/part);   /* divided the wrong way round */
w_comp : float(100-ta1);       /* percentage of the other group */""",
    text=r"""<p>There are \( {@part@} \) faulty batteries in a box of \( {@tot@} \)
batteries. What percentage of the batteries are faulty?</p>
<div><p>Answer: [[input:ans1]] % [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Work out the fraction of faulty batteries in the box.</p>
<p><strong>Hint 2.</strong> Convert to a percentage by multiplying by 100.</p>
\[ \frac{ {@part@} }{ {@tot@} } \times 100 = {@ta1@} \]
<p>So \({@ta1@}\%\) of the batteries are faulty.</p>
<p>When comparing two quantities, divide the quantity you are describing by the
total you are comparing it with.</p>""",
    note=r"\( {@part@}/{@tot@} = {@ta1@}\% \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_comp", "<p>That is the percentage of batteries that are <em>not</em> "
                   "faulty. Re-read which group the question asks about.</p>",
         "complement"),
        ("w_inv", "<p>You divided the wrong way round. The box of \\({@tot@}\\) is "
                  "the whole, so it goes on the bottom of the fraction.</p>",
         "inverted"),
    ], generic="<p>Not correct. Write the faulty batteries as a fraction of the "
               "whole box, then multiply by 100.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Complement", {"ans1": "w_comp"}, [("prt1", 0, "prt1-complement")]),
        ("Inverted", {"ans1": "w_inv"}, [("prt1", 0, "prt1-inverted")]),
        ("Generic wrong", {"ans1": "ev(ta1+13,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt07-percentage-different-units",
    name="Now try this 7 - Expressing a quantity as a percentage, different units",
    design="The whole is given in centimetres and the part in millimetres, so the "
           "unit conversion is the assessed step. Values chosen so the answer is "
           "a whole percentage.",
    vars="""cm : 5*(4+rand(17));       /* 20..100 cm  */
mmtot : 10*cm;
pc : [2,3,4,5,6,8,10,12,15,20][rand(10)+1];
mm : pc/100*mmtot;
ta1 : float(pc);
w_nounits : float(100*mm/cm);   /* never converted cm to mm */""",
    text=r"""<p>Express \( {@mm@} \) mm as a percentage of \( {@cm@} \) cm.</p>
<div><p>Answer: [[input:ans1]] % [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Convert the \({@cm@}\) cm to mm by multiplying by 10.</p>
<p><strong>Hint 2.</strong> Write \({@mm@}\) mm as a fraction of \({@mmtot@}\) mm and
multiply by 100.</p>
\[ {@cm@}\text{ cm} = {@cm@} \times 10 = {@mmtot@}\text{ mm} \]
\[ \frac{ {@mm@} }{ {@mmtot@} } \times 100 = {@ta1@} \]
<p>Both quantities must be in the <em>same units</em> before you compare them.</p>""",
    note=r"\( {@mm@}\text{mm of }{@cm@}\text{cm} = {@ta1@}\% \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_nounits", "<p>You compared millimetres directly with centimetres. "
                      "Convert the \\({@cm@}\\) cm to millimetres first &mdash; "
                      "there are 10 mm in 1 cm.</p>", "nounitconv"),
    ], generic="<p>Not correct. Put both quantities in the same units, then divide "
               "and multiply by 100.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("No unit conversion", {"ans1": "w_nounits"}, [("prt1", 0, "prt1-nounitconv")]),
        ("Generic wrong", {"ans1": "ev(ta1+17,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

# --------------------------------------------------------------------- 1B ---

NT.append(Q(
    label="nt08-percentage-increase-newvalue",
    name="Now try this 8 - New value after a percentage increase",
    vars="""pc  : 5*(1+rand(5));          /* 5..25 % */
amt : 50*(4+rand(37));         /* $200..$2000 */
inc : float(pc/100*amt);
ta1 : float(amt+inc);
w_justinc : inc;               /* gave the increase, not the new wage */
w_dec : float(amt-inc);        /* decreased instead of increased      */""",
    text=r"""<p>Tom's weekly wage of \( \${@amt@} \) has increased by \( {@pc@}\% \).
Calculate his new weekly wage.</p>
<div><p>New weekly wage: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Find \({@pc@}\%\) of \(\${@amt@}\).</p>
<p><strong>Hint 2.</strong> Add this amount to \(\${@amt@}\).</p>
<p><strong>Hint 3.</strong> Alternatively, an increase of \({@pc@}\%\) means the new
wage is \((100+{@pc@})\% = {@100+pc@}\%\) of the original wage.</p>
\[ {@pc@}\% \text{ of } {@amt@} = \frac{ {@pc@} }{100}\times {@amt@} = {@inc@} \]
\[ {@amt@} + {@inc@} = {@ta1@} \]
<p>Tom's new weekly wage is \(\${@ta1@}\).</p>""",
    note=r"\( {@amt@} + {@pc@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_justinc", "<p>That is the <em>increase</em> itself. The question asks "
                      "for the new wage, so add it to the original \\(\\${@amt@}\\).</p>",
         "increaseonly"),
        ("w_dec", "<p>You subtracted. The wage <em>increased</em>, so the new "
                  "value must be larger than \\(\\${@amt@}\\).</p>", "decreased"),
    ], generic="<p>Not correct. Find the increase, then add it to the original "
               "wage &mdash; or find \\({@100+pc@}\\%\\) of the original directly.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Increase only", {"ans1": "w_justinc"}, [("prt1", 0, "prt1-increaseonly")]),
        ("Decreased", {"ans1": "w_dec"}, [("prt1", 0, "prt1-decreased")]),
        ("Generic wrong", {"ans1": "ev(ta1+37,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt09-percentage-decrease-newvalue",
    name="Now try this 9 - New value after a percentage decrease",
    vars="""pc : [4,5,6,8,10,12,15,20,25][rand(9)+1];
dist : 2+rand(29);            /* 2..30 km */
dec : float(pc/100*dist);
ta1 : float(dist-dec);
w_justdec : dec;              /* gave the reduction itself */
w_inc : float(dist+dec);      /* increased instead         */""",
    text=r"""<p>The local council's fun run of \( {@dist@} \) km is decreased by
\( {@pc@}\% \). Find the new distance.</p>
<div><p>New distance: [[input:ans1]] km [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Find \({@pc@}\%\) of \({@dist@}\) km.</p>
<p><strong>Hint 2.</strong> Subtract this amount from \({@dist@}\) km.</p>
<p><strong>Hint 3.</strong> Alternatively, a decrease of \({@pc@}\%\) means the new
distance is \((100-{@pc@})\% = {@100-pc@}\%\) of the original distance.</p>
\[ {@pc@}\% \text{ of } {@dist@} = {@dec@} \qquad {@dist@} - {@dec@} = {@ta1@} \]
<p>The new distance is \({@ta1@}\) km.</p>""",
    note=r"\( {@dist@} - {@pc@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.0005", misconceptions=[
        ("w_justdec", "<p>That is the <em>reduction</em> itself. The question asks "
                      "for the new distance, so subtract it from \\({@dist@}\\) km.</p>",
         "decreaseonly"),
        ("w_inc", "<p>You added. The distance <em>decreased</em>, so the new value "
                  "must be smaller than \\({@dist@}\\) km.</p>", "increased"),
    ], generic="<p>Not correct. Find the decrease and subtract it &mdash; or find "
               "\\({@100-pc@}\\%\\) of the original distance directly.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Decrease only", {"ans1": "w_justdec"}, [("prt1", 0, "prt1-decreaseonly")]),
        ("Increased", {"ans1": "w_inc"}, [("prt1", 0, "prt1-increased")]),
        ("Generic wrong", {"ans1": "ev(ta1+7,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt10-discount-sale-price",
    name="Now try this 10 - Sale price after a percentage discount",
    vars="""pc : 5*(2+rand(7));          /* 10..40 % */
price : 10*(5+rand(46));      /* $50..$500 */
disc : float(pc/100*price);
ta1 : float(price-disc);
w_disc : disc;                /* gave the discount amount */
w_add : float(price+disc);    /* added the discount       */""",
    text=r"""<p>A shoe shop offers a discount of \( {@pc@}\% \). What would be the sale
price of a pair of shoes originally priced at \( \${@price@} \)?</p>
<div><p>Sale price: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Find \({@pc@}\%\) of \(\${@price@}\).</p>
<p><strong>Hint 2.</strong> Subtract this amount from \(\${@price@}\) to obtain the new price.</p>
<p><strong>Hint 3.</strong> Alternatively, a \({@pc@}\%\) discount means the new price is
\((100-{@pc@})\% = {@100-pc@}\%\) of the original price.</p>
\[ {@pc@}\% \text{ of } {@price@} = {@disc@} \qquad {@price@} - {@disc@} = {@ta1@} \]
<p>The sale price would be \(\${@ta1@}\).</p>""",
    note=r"\( {@price@} - {@pc@}\% = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_disc", "<p>That is the <em>saving</em>. The question asks what you "
                   "actually pay, so subtract it from \\(\\${@price@}\\).</p>",
         "discountonly"),
        ("w_add", "<p>A discount makes the price <em>lower</em>. Subtract rather "
                  "than add.</p>", "added"),
    ], generic="<p>Not correct. A \\({@pc@}\\%\\) discount leaves you paying "
               "\\({@100-pc@}\\%\\) of the original price.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Discount only", {"ans1": "w_disc"}, [("prt1", 0, "prt1-discountonly")]),
        ("Added discount", {"ans1": "w_add"}, [("prt1", 0, "prt1-added")]),
        ("Generic wrong", {"ans1": "ev(ta1+23,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt11-percentage-increase-calc",
    name="Now try this 11 - Calculating a percentage increase",
    design="Answer is deliberately a non-terminating decimal, matching the book's "
           "'to two decimal places' instruction; an unrounded response is "
           "diagnosed separately from a wrong method.",
    vars="""orig : 100+5*rand(100);      /* 100..595 */
incr : 10+5*rand(30);        /* 10..155  */
exact : float(100*incr/orig);
ta1 : float(round(exact*100)/100);
w_ofnew : float(100*incr/(orig+incr));  /* divided by the new total */
w_ratio : float(100*(orig+incr)/orig);  /* gave the new value as a % of the old */""",
    text=r"""<p>The number of students studying VCE at Hambrook High School increased by
\( {@incr@} \) students in one year. If the previous number of students studying VCE
was \( {@orig@} \), by what percentage, <strong>to two decimal places</strong>, did the
VCE student population increase?</p>
<div><p>Percentage increase: [[input:ans1]] % [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Use the formula for percentage increase and substitute
in the relevant values.</p>
<p><strong>Hint 2.</strong> \( \text{Percentage increase} = \dfrac{\text{increase}}{\text{original}} \times 100 \)</p>
\[ \frac{ {@incr@} }{ {@orig@} } \times 100 = {@exact@}\ldots = {@ta1@} \]
<p>The student population increased by \({@ta1@}\%\).</p>
<p>Percentage change is always measured against the <em>original</em> quantity.</p>""",
    note=r"\( {@incr@}/{@orig@} = {@ta1@}\% \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_ofnew", "<p>You divided by the <em>new</em> total. Percentage change is "
                    "always calculated as a percentage of the <em>original</em> "
                    "quantity.</p>", "newbase"),
        ("w_ratio", "<p>That is the new population as a percentage of the old one. "
                    "The question asks for the percentage <em>increase</em>, so use "
                    "the increase on top of the fraction.</p>", "wholeratio"),
    ], generic="<p>Not correct. Divide the increase by the original number, then "
               "multiply by 100 and round to two decimal places.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Used new total as base", {"ans1": "w_ofnew"}, [("prt1", 0, "prt1-newbase")]),
        ("Whole ratio", {"ans1": "w_ratio"}, [("prt1", 0, "prt1-wholeratio")]),
        ("Generic wrong", {"ans1": "ev(ta1+31,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt12-percentage-discount-calc",
    name="Now try this 12 - Calculating the percentage discount",
    vars="""orig : 100+rand(900);
sale : orig - (20+rand(floor(orig/2)));
disc : orig-sale;
exact : float(100*disc/orig);
ta1 : float(round(exact));            /* nearest whole per cent */
w_ofsale : float(round(100*disc/sale));  /* divided by the sale price */
w_frac : float(round(100*sale/orig));    /* gave the fraction paid    */""",
    text=r"""<p>Calculate the percentage discount obtained when an item with a normal price
of \( \${@orig@} \) is sold for \( \${@sale@} \). Give your answer
<strong>to the nearest whole per cent</strong>.</p>
<div><p>Percentage discount: [[input:ans1]] % [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Find the amount of discount in dollars.</p>
<p><strong>Hint 2.</strong> Use the formula
\( \text{Percentage discount} = \dfrac{\text{discount}}{\text{original}} \times 100 \).</p>
\[ \text{Discount} = {@orig@} - {@sale@} = {@disc@} \]
\[ \frac{ {@disc@} }{ {@orig@} } \times 100 = {@exact@}\ldots \]
<p>The percentage discount is \({@ta1@}\%\).</p>""",
    note=r"\( {@orig@}\to{@sale@} = {@ta1@}\% \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.5", misconceptions=[
        ("w_ofsale", "<p>You divided by the <em>selling</em> price. A discount is "
                     "always measured against the original price.</p>", "salebase"),
        ("w_frac", "<p>That is the percentage of the original price you still "
                   "<em>pay</em>. The discount is the part you <em>save</em>.</p>",
         "pctpaid"),
    ], generic="<p>Not correct. Subtract to find the discount in dollars, divide by "
               "the original price, then multiply by 100.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Sale price as base", {"ans1": "w_ofsale"}, [("prt1", 0, "prt1-salebase")]),
        ("Percentage paid", {"ans1": "w_frac"}, [("prt1", 0, "prt1-pctpaid")]),
        ("Generic wrong", {"ans1": "ev(ta1+41,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

# --------------------------------------------------------------------- 1C ---

NT.append(Q(
    label="nt13-gst-from-cost-without",
    name="Now try this 13 - GST when the cost without GST is known",
    vars="""cost : 50*(2+rand(60));      /* $100..$3050 */
ta1 : float(cost/10);
w_div11 : float(cost/11);    /* used the with-GST rule */
w_total : float(cost*1.1);   /* gave the total instead */""",
    text=r"""<p>The cost of installing a sliding door is \( \${@cost@} \). How much GST will
be added to this cost?</p>
<div><p>GST: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Use the rule
\( \text{amount of GST} = \dfrac{\text{cost without GST}}{10} \) and substitute the known value.</p>
\[ \text{Amount of GST} = \frac{ {@cost@} }{10} = {@ta1@} \]
<p>GST is \(\${@ta1@}\).</p>
<p>GST is a 10% tax, and finding 10% of an amount is the same as dividing it by 10.</p>""",
    note=r"\( \text{GST on }{@cost@} = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_div11", "<p>Dividing by 11 finds the GST when the price you are given "
                    "<em>already includes</em> GST. Here \\(\\${@cost@}\\) excludes "
                    "GST, so divide by 10.</p>", "divby11"),
        ("w_total", "<p>That is the total cost <em>including</em> GST. The question "
                    "asks only for the GST that is added.</p>", "gavetotal"),
    ], generic="<p>Not correct. GST is 10% of the cost without GST, so divide by 10.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Divided by 11", {"ans1": "w_div11"}, [("prt1", 0, "prt1-divby11")]),
        ("Gave total", {"ans1": "w_total"}, [("prt1", 0, "prt1-gavetotal")]),
        ("Generic wrong", {"ans1": "ev(ta1+29,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt14-price-with-gst",
    name="Now try this 14 - Calculating the new price with GST",
    vars="""cost : 100*(3+rand(28));     /* $300..$3000 */
gst : float(cost/10);
ta1 : float(cost*1.1);
w_gstonly : gst;             /* gave the GST, not the total */
w_minus : float(cost-gst);   /* subtracted the GST          */""",
    text=r"""<p>The price of a washing machine is \( \${@cost@} \). GST needs to be added.
What is the price of the washing machine with GST added?</p>
<div><p>Price including GST: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Find 10% of \(\${@cost@}\).</p>
<p><strong>Hint 2.</strong> Add this amount to \(\${@cost@}\).</p>
<p><strong>Hint 3.</strong> Alternatively, an increase of 10% means the new price is
\((100+10)\% = 110\%\) of the initial price.</p>
\[ 10\% \text{ of } {@cost@} = {@gst@} \qquad {@cost@} + {@gst@} = {@ta1@} \]
<p>Equivalently, \({@cost@} \times 1.1 = {@ta1@}\).</p>""",
    note=r"\( {@cost@} \times 1.1 = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_gstonly", "<p>That is the GST alone. The question asks for the total "
                      "price, so add it to \\(\\${@cost@}\\).</p>", "gstonly"),
        ("w_minus", "<p>GST is <em>added</em> to the price, so the total must be "
                    "larger than \\(\\${@cost@}\\).</p>", "subtracted"),
    ], generic="<p>Not correct. To find the cost with GST, multiply the original "
               "cost by 1.1.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("GST only", {"ans1": "w_gstonly"}, [("prt1", 0, "prt1-gstonly")]),
        ("Subtracted", {"ans1": "w_minus"}, [("prt1", 0, "prt1-subtracted")]),
        ("Generic wrong", {"ans1": "ev(ta1+43,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt15-cost-without-gst",
    name="Now try this 15 - Calculating the original cost (cost without GST)",
    design="Build the with-GST price from a whole-dollar pre-GST price so the "
           "answer is exact in every variant.",
    vars="""base : 10*(5+rand(296));     /* $50..$3000, whole tens */
withgst : float(base*1.1);
ta1 : float(base);
w_div10 : float(withgst/10);        /* used the GST rule, not the price rule */
w_minus10 : float(withgst*0.9);     /* took 10% off the GST-inclusive price  */""",
    text=r"""<p>A drum kit sells for \( \${@withgst@} \) including GST. What is the price
without GST?</p>
<div><p>Price without GST: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Divide the original price by 1.1.</p>
\[ {@withgst@} \div 1.1 = {@ta1@} \]
<p>The price without GST is \(\${@ta1@}\).</p>
<p>Because the GST-inclusive price is \(110\%\) of the original, you recover the
original by dividing by \(1.1\) &mdash; <em>not</em> by taking 10% off.</p>""",
    note=r"\( {@withgst@} \div 1.1 = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_minus10", "<p>Taking 10% <em>off</em> the inclusive price does not undo "
                      "adding 10% <em>to</em> the original &mdash; the two "
                      "percentages are of different amounts. Divide by 1.1 instead.</p>",
         "tookoff10"),
        ("w_div10", "<p>Dividing by 10 gives the amount of GST, not the original "
                    "price. Divide the inclusive price by 1.1.</p>", "divby10"),
    ], generic="<p>Not correct. To find the cost without GST, divide the cost with "
               "GST by 1.1.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Took 10% off", {"ans1": "w_minus10"}, [("prt1", 0, "prt1-tookoff10")]),
        ("Divided by 10", {"ans1": "w_div10"}, [("prt1", 0, "prt1-divby10")]),
        ("Generic wrong", {"ans1": "ev(ta1+53,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt16-gst-from-cost-with",
    name="Now try this 16 - GST when the cost with GST is known",
    design="Inclusive price is built as 11 times a whole number so the GST is an "
           "exact whole amount, as in the printed example.",
    vars="""unit : 5*(2+rand(80));       /* GST amount, $10..$405 */
withgst : float(11*unit);
ta1 : float(unit);
w_div10 : float(withgst/10);        /* used the without-GST rule */
w_base : float(withgst/1.1);        /* gave the pre-GST price    */""",
    text=r"""<p>An iPad sells for \( \${@withgst@} \), including GST. What is the amount of
GST that has been added?</p>
<div><p>GST: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Use the rule
\( \text{amount of GST} = \dfrac{\text{cost with GST}}{11} \) and substitute the known value.</p>
\[ \text{Amount of GST} = \frac{ {@withgst@} }{11} = {@ta1@} \]
<p>GST is \(\${@ta1@}\).</p>
<p>The inclusive price is \(\tfrac{11}{10}\) of the original, so the GST is exactly
\(\tfrac{1}{11}\) of the inclusive price.</p>""",
    note=r"\( {@withgst@}/11 = {@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_div10", "<p>Dividing by 10 finds the GST when the price <em>excludes</em> "
                    "GST. Here \\(\\${@withgst@}\\) already includes it, so divide "
                    "by 11.</p>", "divby10"),
        ("w_base", "<p>That is the price <em>before</em> GST. The question asks for "
                   "the GST itself.</p>", "gavebase"),
    ], generic="<p>Not correct. When the price includes GST, the GST is that price "
               "divided by 11.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Divided by 10", {"ans1": "w_div10"}, [("prt1", 0, "prt1-divby10")]),
        ("Gave base price", {"ans1": "w_base"}, [("prt1", 0, "prt1-gavebase")]),
        ("Generic wrong", {"ans1": "ev(ta1+59,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

# --------------------------------------------------------------------- 1D ---
# Ratios use one numerical input per term. Maxima parses ':' as assignment, so a
# single "a:b" box is not viable; separate boxes also allow the PRT to tell
# "equivalent but not simplified" apart from "wrong ratio", and to check order.

_ratio3_prt = PRT(name="prt1", nodes=[
    Node(test="AlgEquiv", sans="[ans1,ans2,ans3]", tans="[t1,t2,t3]",
         desc="Exact ratio, correct order", quiet=0,
         tscore="1", tnext=-1, tnote="prt1-correct",
         fscore="0", fnext=1, fnote="prt1-0-F"),
    Node(test="AlgEquiv", sans="sorted_ok", tans="true",
         desc="Right numbers, wrong order", quiet=1,
         tscore="0", tnext=-1, tnote="prt1-order",
         tfb="<p>Those are the right three numbers, but a ratio must list them in "
             "the order named in the question. Re-read which subject comes first.</p>",
         fscore="0", fnext=-1, fnote="prt1-wrong",
         ffb="<p>Not correct. Write the three counts in the order they are named, "
             "separated as a ratio.</p>"),
])

NT.append(Q(
    label="nt18-ratio-three-quantities",
    name="Now try this 18 - Expressing more than two quantities as a ratio",
    design="The assessed idea is that order matters, so the only diagnostic worth "
           "having is 'right numbers, wrong order' -- detected by comparing sorted "
           "lists in the feedback variables.",
    vars="""tot : 20+rand(16);
a : 4+rand(9);          /* English */
b : 4+rand(9);          /* Mathematics */
c : 1+rand(3);          /* Computer Science */
t1 : a; t2 : b; t3 : c;""",
    text=r"""<p>It was found that, out of a group of students, English was the favourite
subject of \( {@a@} \) students, Mathematics was the favourite subject of \( {@b@} \)
students and Computer Science was the favourite subject of \( {@c@} \) students.</p>
<p>Express as a ratio the number of students whose favourite subject was English, to
the number whose favourite subject was Mathematics, to the number whose favourite
subject was Computer Science.</p>
<div><p>[[input:ans1]] : [[input:ans2]] : [[input:ans3]]</p></div>
<div><p>[[validation:ans1]] [[validation:ans2]] [[validation:ans3]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Express the numbers as a ratio, ensuring that the
order is correct.</p>
<p>The order of the numbers in a ratio is important. English was favoured by
\({@a@}\) students, Mathematics by \({@b@}\) and Computer Science by \({@c@}\), so the
ratio is \( {@a@} : {@b@} : {@c@} \).</p>""",
    note=r"\( {@a@}:{@b@}:{@c@} \)",
    inputs=[num("ans1", "t1", boxsize=5), num("ans2", "t2", boxsize=5),
            num("ans3", "t3", boxsize=5)],
    prts=[PRT(name="prt1",
              fbvars="sorted_ok : is(sort([ans1,ans2,ans3]) = sort([t1,t2,t3]));",
              nodes=_ratio3_prt.nodes)],
    tests=[
        ("Correct order", {"ans1": "t1", "ans2": "t2", "ans3": "t3"},
         [("prt1", 1, "prt1-correct")]),
        ("Reversed order", {"ans1": "t3", "ans2": "t2", "ans3": "t1"},
         [("prt1", 0, "prt1-order")]),
        ("Wrong numbers", {"ans1": "ev(t1+1,simp)", "ans2": "t2", "ans3": "ev(t3+5,simp)"},
         [("prt1", 0, "prt1-wrong")]),
    ],
))

_simplify_nodes = [
    Node(test="AlgEquiv", sans="[ans1,ans2]", tans="[t1,t2]",
         desc="Simplest form, correct order", quiet=0,
         tscore="1", tnext=-1, tnote="prt1-correct",
         fscore="0", fnext=1, fnote="prt1-0-F"),
    Node(test="AlgEquiv", sans="equiv_ok", tans="true",
         desc="Equivalent ratio but not in simplest form", quiet=1,
         tscore="0", tnext=-1, tnote="prt1-notsimplest",
         tfb="<p>That ratio is <em>equivalent</em>, but it is not in simplest form. "
             "Divide both terms by their highest common factor.</p>",
         fscore="0", fnext=2, fnote="prt1-1-F"),
    Node(test="AlgEquiv", sans="swapped_ok", tans="true",
         desc="Correct terms but written the wrong way round", quiet=1,
         tscore="0", tnext=-1, tnote="prt1-order",
         tfb="<p>You have the right two numbers but in the wrong order. "
             "\\(a:b\\) is not the same as \\(b:a\\).</p>",
         fscore="0", fnext=-1, fnote="prt1-wrong",
         ffb="<p>Not correct. Divide both terms by their highest common factor, "
             "keeping the order given in the question.</p>"),
]

NT.append(Q(
    label="nt19-simplify-ratio",
    name="Now try this 19 - Simplifying a ratio",
    design="Build the ratio as (simplest form) x (common factor) so a genuine "
           "cancellation is always required, and the simplest form is known.",
    vars="""t1 : 2+rand(8);
t2 : 2+rand(8);
g0 : gcd(t1,t2);
t1 : t1/g0;  t2 : t2/g0;      /* force coprime simplest form */
k : 2+rand(8);
a : t1*k;  b : t2*k;""",
    text=r"""<p>Express \( {@a@} : {@b@} \) as a ratio in simplest form.</p>
<div><p>[[input:ans1]] : [[input:ans2]]</p></div>
<div><p>[[validation:ans1]] [[validation:ans2]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Find the largest common factor of \({@a@}\) and
\({@b@}\), and divide both by this factor.</p>
\[ {@a@} : {@b@} = \frac{ {@a@} }{ {@k@} } : \frac{ {@b@} }{ {@k@} } = {@t1@} : {@t2@} \]
<p>A ratio is in simplest form when the highest common factor of its terms is 1.</p>""",
    note=r"\( {@a@}:{@b@} = {@t1@}:{@t2@} \)",
    inputs=[num("ans1", "t1", boxsize=5), num("ans2", "t2", boxsize=5)],
    prts=[PRT(name="prt1", nodes=_simplify_nodes,
              fbvars="equiv_ok : is(equal(ans1*t2, ans2*t1));\n"
                     "swapped_ok : is([ans1,ans2] = [t2,t1]);")],
    tests=[
        ("Simplest form", {"ans1": "t1", "ans2": "t2"}, [("prt1", 1, "prt1-correct")]),
        ("Unsimplified", {"ans1": "a", "ans2": "b"}, [("prt1", 0, "prt1-notsimplest")]),
        ("Reversed", {"ans1": "t2", "ans2": "t1"}, [("prt1", 0, "prt1-order")]),
        ("Wrong", {"ans1": "ev(t1+3,simp)", "ans2": "ev(t2+7,simp)"},
         [("prt1", 0, "prt1-wrong")]),
    ],
))

NT.append(Q(
    label="nt20-ratio-different-units",
    name="Now try this 20 - Simplifying a ratio with different units",
    design="Millimetres against centimetres, so the unit conversion is the "
           "assessed step; a 'forgot to convert' diagnostic is the key branch.",
    vars="""t1 : 2+rand(18);
t2 : 2+rand(18);
g0 : gcd(t1,t2);
t1 : t1/g0;  t2 : t2/g0;
k : 1+rand(6);
mm : t1*k;                 /* the mm quantity   */
mmtot : t2*k;
cm : mmtot/10;""",
    text=r"""<p>Express \( {@mm@} \) mm to \( {@cm@} \) cm as a ratio in simplest form.</p>
<div><p>[[input:ans1]] : [[input:ans2]]</p></div>
<div><p>[[validation:ans1]] [[validation:ans2]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Convert \({@cm@}\) cm to mm so that both parts of the
ratio are in the same units.</p>
<p><strong>Hint 2.</strong> Simplify the ratio.</p>
\[ {@mm@}\text{ mm} : {@cm@}\text{ cm} = {@mm@} : {@mmtot@} = {@t1@} : {@t2@} \]
<p>Both parts of a ratio must be expressed in the same unit of measurement before
you simplify.</p>""",
    note=r"\( {@mm@}\text{mm}:{@cm@}\text{cm} = {@t1@}:{@t2@} \)",
    inputs=[num("ans1", "t1", boxsize=5), num("ans2", "t2", boxsize=5)],
    prts=[PRT(name="prt1", fbvars=(
        "equiv_ok : is(equal(ans1*t2, ans2*t1));\n"
        "swapped_ok : is([ans1,ans2] = [t2,t1]);\n"
        "nounit_ok : is(equal(ans1*cm, ans2*mm));"), nodes=[
            Node(test="AlgEquiv", sans="[ans1,ans2]", tans="[t1,t2]",
                 desc="Simplest form after unit conversion", quiet=0,
                 tscore="1", tnext=-1, tnote="prt1-correct",
                 fscore="0", fnext=1, fnote="prt1-0-F"),
            Node(test="AlgEquiv", sans="nounit_ok", tans="true",
                 desc="Compared mm directly with cm", quiet=1,
                 tscore="0", tnext=-1, tnote="prt1-nounitconv",
                 tfb="<p>You compared millimetres directly with centimetres. Convert "
                     "\\({@cm@}\\) cm into millimetres first &mdash; there are 10 mm "
                     "in 1 cm.</p>",
                 fscore="0", fnext=2, fnote="prt1-1-F"),
            Node(test="AlgEquiv", sans="equiv_ok", tans="true",
                 desc="Equivalent but not simplest", quiet=1,
                 tscore="0", tnext=-1, tnote="prt1-notsimplest",
                 tfb="<p>Equivalent, but not yet in simplest form. Divide both terms "
                     "by their highest common factor.</p>",
                 fscore="0", fnext=3, fnote="prt1-2-F"),
            Node(test="AlgEquiv", sans="swapped_ok", tans="true",
                 desc="Wrong order", quiet=1,
                 tscore="0", tnext=-1, tnote="prt1-order",
                 tfb="<p>Right numbers, wrong order &mdash; the millimetre quantity "
                     "is named first.</p>",
                 fscore="0", fnext=-1, fnote="prt1-wrong",
                 ffb="<p>Not correct. Convert to a common unit, then divide both "
                     "terms by their highest common factor.</p>"),
        ])],
    tests=[
        ("Correct", {"ans1": "t1", "ans2": "t2"}, [("prt1", 1, "prt1-correct")]),
        ("No unit conversion", {"ans1": "mm", "ans2": "cm"},
         [("prt1", 0, "prt1-nounitconv")]),
        ("Unsimplified", {"ans1": "mm", "ans2": "mmtot"},
         [("prt1", 0, "prt1-notsimplest")]),
        ("Reversed", {"ans1": "t2", "ans2": "t1"}, [("prt1", 0, "prt1-order")]),
    ],
))

NT.append(Q(
    label="nt21-missing-value-ratio",
    name="Now try this 21 - Finding a missing value in equivalent ratios",
    design="Scale factor k is a whole number so the missing term is an integer, "
           "matching the printed example.",
    vars="""a : 2+rand(11);
b : 2+rand(11);
k : 3+rand(10);
d : b*k;                  /* the given fourth term */
ta1 : a*k;                /* the missing term      */
w_add : a+(d-b);          /* used an additive, not multiplicative, relationship */
w_swap : float(b*b*k/a);  /* set up the proportion the wrong way round */""",
    text=r"""<p>Find the missing value for the equivalent ratios
\( {@a@} : {@b@} \;=\; \boxed{\phantom{xx}} : {@d@} \).</p>
<div><p>Missing value: [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Let the unknown value be \(x\) and write the ratios as
fractions.</p>
<p><strong>Hint 2.</strong> Solve for \(x\).</p>
\[ \frac{ {@a@} }{ {@b@} } = \frac{x}{ {@d@} } \]
\[ \frac{ {@a@} }{ {@b@} } \times {@d@} = x \qquad x = {@ta1@} \]
<p>So \( {@a@} : {@b@} = {@ta1@} : {@d@} \). Equivalent ratios are related by
<em>multiplying</em> both terms by the same number &mdash; here by \({@k@}\).</p>""",
    note=r"\( {@a@}:{@b@} = {@ta1@}:{@d@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "AlgEquiv", "", misconceptions=[
        ("w_add", "<p>You added the same amount to both terms. Equivalent ratios are "
                  "obtained by <em>multiplying</em> both terms by the same factor, "
                  "not by adding.</p>", "additive"),
        ("w_swap", "<p>Check which term pairs with which. \\({@a@}\\) corresponds to "
                   "\\({@b@}\\), so the missing term corresponds to \\({@d@}\\).</p>",
         "crossed"),
    ], generic="<p>Not correct. Write the ratios as equal fractions and solve for the "
               "unknown.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Additive error", {"ans1": "w_add"}, [("prt1", 0, "prt1-additive")]),
        ("Generic wrong", {"ans1": "ev(ta1+101,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))

# --------------------------------------------------------------------- 1E ---

NT.append(Q(
    label="nt22-divide-in-ratio",
    name="Now try this 22 - Dividing a quantity in a given ratio",
    design="Total is built as (sum of parts) x (value of one part), so every share "
           "is a whole number of dollars in all variants.",
    vars="""p1 : 1+rand(4);
p2 : 1+rand(4);
p3 : 1+rand(4);
parts : p1+p2+p3;
unit : 2*(1+rand(15));       /* value of one part */
tot : parts*unit;
t1 : p1*unit;  t2 : p2*unit;  t3 : p3*unit;
w1 : float(tot/3);           /* split equally, ignoring the ratio */""",
    text=r"""<p>Divide \( \${@tot@} \) in the ratio \( {@p1@} : {@p2@} : {@p3@} \).</p>
<div><p>Shares: $ [[input:ans1]] , $ [[input:ans2]] , $ [[input:ans3]]</p></div>
<div><p>[[validation:ans1]] [[validation:ans2]] [[validation:ans3]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Add up the total number of parts.</p>
<p><strong>Hint 2.</strong> Divide \(\${@tot@}\) by this total to give the amount of one part.</p>
<p><strong>Hint 3.</strong> Multiply this amount by each quantity in the ratio.</p>
\[ \text{Total parts} = {@p1@}+{@p2@}+{@p3@} = {@parts@} \]
\[ {@tot@} \div {@parts@} = {@unit@} \text{ (one part)} \]
\[ {@p1@}\times{@unit@} = {@t1@}, \quad {@p2@}\times{@unit@} = {@t2@}, \quad
   {@p3@}\times{@unit@} = {@t3@} \]
<p>Check: \({@t1@}+{@t2@}+{@t3@} = {@tot@}\).</p>""",
    note=r"\( {@tot@} \div {@p1@}:{@p2@}:{@p3@} = {@t1@},{@t2@},{@t3@} \)",
    inputs=[num("ans1", "t1", boxsize=8), num("ans2", "t2", boxsize=8),
            num("ans3", "t3", boxsize=8)],
    prts=[PRT(name="prt1", fbvars=(
        "sum_ok : is(equal(ans1+ans2+ans3, tot));\n"
        "equal_split : is(equal(ans1,ans2) and equal(ans2,ans3));"), nodes=[
            Node(test="AlgEquiv", sans="[ans1,ans2,ans3]", tans="[t1,t2,t3]",
                 desc="All three shares correct and in order", quiet=0,
                 tscore="1", tnext=-1, tnote="prt1-correct",
                 fscore="0", fnext=1, fnote="prt1-0-F"),
            Node(test="AlgEquiv", sans="equal_split", tans="true",
                 desc="Split equally, ignoring the ratio", quiet=1,
                 tscore="0", tnext=-1, tnote="prt1-equalsplit",
                 tfb="<p>You divided the money into three equal shares. The ratio "
                     "\\({@p1@}:{@p2@}:{@p3@}\\) means the shares are <em>not</em> "
                     "equal &mdash; work out the value of one part first.</p>",
                 fscore="0", fnext=2, fnote="prt1-1-F"),
            Node(test="AlgEquiv", sans="sum_ok", tans="true",
                 desc="Shares total correctly but are wrongly allocated", quiet=1,
                 tscore="0", tnext=-1, tnote="prt1-badsplit",
                 tfb="<p>Your three shares do add up to \\(\\${@tot@}\\), so the "
                     "total is right &mdash; but they are not in the ratio "
                     "\\({@p1@}:{@p2@}:{@p3@}\\). Find the value of one part, then "
                     "multiply by each number in the ratio.</p>",
                 fscore="0", fnext=-1, fnote="prt1-wrong",
                 ffb="<p>Not correct. Your shares should add back up to "
                     "\\(\\${@tot@}\\). Divide by the total number of parts, then "
                     "multiply by each term in the ratio.</p>"),
        ])],
    tests=[
        ("Correct", {"ans1": "t1", "ans2": "t2", "ans3": "t3"},
         [("prt1", 1, "prt1-correct")]),
        ("Equal split", {"ans1": "w1", "ans2": "w1", "ans3": "w1"},
         [("prt1", 0, "prt1-equalsplit")]),
        ("Wrong allocation", {"ans1": "ev(t1+unit,simp)", "ans2": "ev(t2-unit,simp)",
                              "ans3": "t3"}, [("prt1", 0, "prt1-badsplit")]),
        ("Wrong total", {"ans1": "ev(t1+1,simp)", "ans2": "t2", "ans3": "t3"},
         [("prt1", 0, "prt1-wrong")]),
    ],
))

# --------------------------------------------------------------------- 1F ---

NT.append(Q(
    label="nt23-unitary-method",
    name="Now try this 23 - Using the unitary method",
    design="Unit cost is a whole number of dollars so both the intermediate step "
           "and the answer stay clean.",
    vars="""n1 : 4+rand(9);            /* number bought  */
unit : 2+rand(14);          /* cost of one    */
cost1 : n1*unit;
n2 : n1+2+rand(12);         /* strictly larger, so scaling up */
ta1 : float(n2*unit);
w_ratio : float(cost1*n1/n2);   /* inverted the scale factor */
w_unit : float(unit);           /* stopped at the unit cost  */""",
    text=r"""<p>If \( {@n1@} \) pens cost \( \${@cost1@} \), how much do \( {@n2@} \) pens cost?</p>
<div><p>Cost: $ [[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
    gf=r"""<p><strong>Hint 1.</strong> Divide \(\${@cost1@}\) by \({@n1@}\) to find the cost of one pen.</p>
<p><strong>Hint 2.</strong> Multiply this cost by \({@n2@}\).</p>
\[ \${@cost1@} \div {@n1@} = \${@unit@} \text{ (one pen)} \]
\[ \${@unit@} \times {@n2@} = \${@ta1@} \]
<p>The unitary method finds the value of <em>one</em> item first, then scales up to
the number you need.</p>""",
    note=r"\( {@n1@}\to\${@cost1@},\ {@n2@}\to\${@ta1@} \)",
    inputs=[num("ans1", "ta1")],
    prts=[chain("prt1", "NumAbsolute", "0.005", misconceptions=[
        ("w_unit", "<p>That is the cost of a <em>single</em> pen. Now multiply it by "
                   "\\({@n2@}\\).</p>", "unitonly"),
        ("w_ratio", "<p>You have scaled the wrong way. \\({@n2@}\\) pens cost "
                    "<em>more</em> than \\({@n1@}\\) pens, so multiply the unit cost "
                    "by \\({@n2@}\\).</p>", "inverted"),
    ], generic="<p>Not correct. Find the cost of one pen by dividing, then multiply "
               "by the number of pens required.</p>")],
    tests=[
        ("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
        ("Unit cost only", {"ans1": "w_unit"}, [("prt1", 0, "prt1-unitonly")]),
        ("Inverted scaling", {"ans1": "w_ratio"}, [("prt1", 0, "prt1-inverted")]),
        ("Generic wrong", {"ans1": "ev(ta1+67,simp)"}, [("prt1", 0, "prt1-wrong")]),
    ],
))
