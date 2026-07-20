"""Chapter 2, sections 2A and 2B: Now-try-this tasks and Exercises 2A/2B.

Most of 2A is classification (categorical/numerical, nominal/ordinal,
discrete/continuous). Those are authored as randomised multiple-choice drawn
from a bank of contexts, so a re-attempt meets a different variable rather than
the same one -- and each wrong option carries feedback naming *why* that
classification fails, which is the part a paper multiple-choice cannot do.

Frequency-table questions ask for the counts and percentages as separate
numerical inputs, so a student who counts correctly but converts wrongly still
earns the counting marks.
"""

from stackgen import Q, num, mcq, chain, PRT, Node
from qhelp import nq, nq2, TOL, TOL_TIGHT, TOL_WHOLE

EX2_AB = []
A = EX2_AB.append


def classify(label, name, stem, bank, options, design="", grade="1"):
    """Randomised classification MCQ.

    `bank` is a Maxima list of [description, correct_option_index, why] triples;
    `options` is the list of option display strings. Feedback explains the
    classification rather than merely marking it.
    """
    opts = ", ".join(
        f'[{i+1}, is(equal(ta1,{i+1})), "{o}"]' for i, o in enumerate(options))
    vars_ = f"""bank : [
{bank}
];
i : rand(length(bank))+1;
ctx : bank[i][1];
ta1 : bank[i][2];
why : bank[i][3];
opts : [{opts}];"""
    return Q(
        label=label, name=name, design=design, vars=vars_, grade=grade,
        text=stem.rstrip() + """
<blockquote><p>{@ctx@}</p></blockquote>
<div><p>[[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>""",
        gf="<p>{@why@}</p>",
        note=r"case {@i@}: {@ta1@}",
        inputs=[mcq("ans1", "opts", type="radio")],
        prts=[PRT(name="prt1", nodes=[
            Node(test="AlgEquiv", sans="ans1", tans="ta1",
                 desc="Correct classification", quiet=0,
                 tscore="1", tnext=-1, tnote="prt1-correct",
                 fscore="0", fnext=-1, fnote="prt1-wrong",
                 ffb="<p>Not correct. {@why@}</p>")])],
        tests=[("Correct", {"ans1": "ta1"}, [("prt1", 1, "prt1-correct")]),
               ("Wrong", {"ans1": "ev(if ta1=1 then 2 else 1,simp)"},
                [("prt1", 0, "prt1-wrong")])],
    )


# ------------------------------------------------------------------ 2A ------

A(classify(
    "ex2a-01-categorical-or-numerical",
    "Exercise 2A Q1 - Categorical or numerical?",
    design="Contexts are drawn from the printed parts a-e plus a few of the same "
           "kind, so a re-attempt is a genuinely different variable.",
    stem="<p>Classify the data generated in the following situation as "
         "<strong>categorical</strong> or <strong>numerical</strong>.</p>",
    bank='''["Kindergarten pupils bring along their favourite toys, and they are grouped under the headings 'dolls', 'soft toys', 'games', 'cars' and 'other'.", 1,
  "Categorical: the values place each toy into one of several named groups. Counting how many fall in each group does not make the values themselves numbers."],
 ["The number of students on each of 20 school buses is counted.", 2,
  "Numerical: the values are counts, and arithmetic such as adding and averaging them makes sense."],
 ["A group of people each write down their favourite colour.", 1,
  "Categorical: the values are names of colours."],
 ["Each student in a class is weighed in kilograms.", 2,
  "Numerical: the values are measurements, on which arithmetic makes sense."],
 ["People rate their enthusiasm for a certain rock group as 'low', 'medium' or 'high'.", 1,
  "Categorical: the values are named levels. Even though they can be ordered, they are still categories, not quantities."],
 ["The time, in seconds, taken to solve a puzzle is recorded.", 2,
  "Numerical: the values represent an amount of time."]''',
    options=["Categorical", "Numerical"],
))

A(classify(
    "ex2a-02-nominal-or-ordinal",
    "Exercise 2A Q2 - Nominal or ordinal?",
    design="The discriminating question is whether the categories have an inherent "
           "order, so every feedback line answers exactly that.",
    stem="<p>The following categorical data arises from people answering a "
         "question. Classify it as <strong>nominal</strong> or "
         "<strong>ordinal</strong>.</p>",
    bank='''["What is your favourite football team?", 1,
  "Nominal: team names have no inherent order -- no team is 'more' than another simply by being named."],
 ["How often do you exercise? Choose one of 'never', 'once a month', 'once a week', 'every day'.", 2,
  "Ordinal: the four responses have a natural order from least to most frequent."],
 ["Indicate how strongly you agree with 'alcohol is the major cause of accidents' by selecting one of 'strongly agree', 'agree', 'disagree', 'strongly disagree'.", 2,
  "Ordinal: the responses run in order from strongest agreement to strongest disagreement."],
 ["What language will you study next year, 'French', 'Chinese', 'Spanish' or 'none'?", 1,
  "Nominal: the languages are simply names, with no inherent order."],
 ["A group of people record their level of happiness as 'very happy', 'happy', 'not too happy' or 'very unhappy'.", 2,
  "Ordinal: the categories are ordered by level of happiness."]''',
    options=["Nominal", "Ordinal"],
))

A(classify(
    "ex2a-03-discrete-or-continuous",
    "Exercise 2A Q3 - Discrete or continuous?",
    design="The test is counting versus measuring, so the feedback names which one "
           "the context involves.",
    stem="<p>Classify the following numerical variable (in italics) as "
         "<strong>discrete</strong> or <strong>continuous</strong>.</p>",
    bank='''["The <em>number of pages</em> in a book.", 1,
  "Discrete: pages are counted, so the variable takes only whole-number values."],
 ["The <em>price</em> paid to fill the tank of a car with petrol.", 2,
  "Continuous: price here comes from a measured volume, so it can take any value in a range, limited only by rounding to the nearest cent."],
 ["The <em>volume</em> of petrol (in litres) used to fill the tank of a car.", 2,
  "Continuous: volume is measured, so it can take any value within a range."],
 ["The <em>time</em> between the arrival of successive customers at an ATM.", 2,
  "Continuous: time is measured and can take any value, limited only by the accuracy of the clock."],
 ["The <em>number of people</em> at a football match.", 1,
  "Discrete: people are counted, so the variable takes only whole-number values."],
 ["The <em>number of children</em> in a family.", 1,
  "Discrete: children are counted."]''',
    options=["Discrete", "Continuous"],
))

A(classify(
    "ex2a-04-classify-four-ways",
    "Exercise 2A Q4 - Nominal, ordinal, discrete or continuous?",
    design="The four-way version, including the two traps from the printed "
           "exercise: numbers used as labels (nominal) and numbers used as "
           "ordered ratings (ordinal).",
    stem="<p>Classify the data generated in the following situation as "
         "<strong>nominal</strong>, <strong>ordinal</strong>, "
         "<strong>discrete</strong> or <strong>continuous</strong>.</p>",
    bank='''["The different brand names of instant soup sold by a supermarket are recorded.", 1,
  "Nominal: brand names are simply names, with no inherent order."],
 ["A group of people indicate their attitude to capital punishment by selecting a number from 1 to 5, where 1 = strongly disagree and 5 = strongly agree.", 2,
  "Ordinal: although numbers are used, they do not represent quantities -- they represent ordered levels of agreement. You cannot meaningfully average them."],
 ["The number of computers per household was recorded during a census.", 3,
  "Discrete: computers are counted, so only whole-number values occur."],
 ["The annual salaries of employees were recorded as 'less than $60 000', '$60 000 - $90 000', 'more than $90 000'.", 2,
  "Ordinal: salary itself is continuous, but recording it into three ordered bands makes the data ordinal."],
 ["Students choose a colour from a list: 1 = Blue, 2 = Green, 3 = Red, 4 = Yellow.", 1,
  "Nominal: the numbers are labels for colours, not quantities, and the colours have no natural order."],
 ["The time taken for 20 mice to each complete a maze is recorded in seconds.", 4,
  "Continuous: time is measured and can take any value in a range."],
 ["The number of students in each of 10 classes is counted.", 3,
  "Discrete: students are counted."]''',
    options=["Nominal", "Ordinal", "Discrete", "Continuous"],
))


def freq_table_q(label, name, vars_, stem, gf, note, cats, design="", grade="4"):
    """Frequency + percentage frequency for a small categorical data set.

    Counts and percentages are separate inputs with separate PRTs, so miscounting
    one category does not cost the marks for the others or for the conversions.
    """
    rows, inputs, prts, correct = [], [], [], {}
    for i, c in enumerate(cats, start=1):
        cn, pn = f"ans{i}", f"ans{i+len(cats)}"
        rows.append(
            f'<tr><td>{c["label"]}</td>'
            f'<td>[[input:{cn}]] [[validation:{cn}]]</td>'
            f'<td>[[input:{pn}]] [[validation:{pn}]]</td></tr>')
        inputs += [num(cn, c["count"], boxsize=5), num(pn, c["pct"], boxsize=6)]
        prts.append(chain(f"prt{i}", "NumAbsolute", "0.5", ta=c["count"], sans=cn,
                          generic=f'<p>Recount the {c["label"]} values.</p>'))
        prts.append(chain(f"prt{i+len(cats)}", "NumAbsolute", "0.05",
                          ta=c["pct"], sans=pn,
                          generic="<p>Percentage frequency is "
                                  "\\(\\frac{\\text{count}}{\\text{total}}"
                                  "\\times 100\\), to one decimal place.</p>"))
        correct[cn] = c["count"]; correct[pn] = c["pct"]
    body = (stem.rstrip() +
            '\n<div><table border="1" cellpadding="4">'
            '<tr><th>Value</th><th>Frequency</th><th>Percentage</th></tr>'
            + "".join(rows) + "</table></div>\n<div><p>"
            + " ".join(f"[[feedback:prt{k}]]" for k in range(1, 2 * len(cats) + 1))
            + "</p></div>")
    tests = [("All correct", correct,
              [(f"prt{k}", 1, f"prt{k}-correct") for k in range(1, 2 * len(cats) + 1)])]
    return Q(label=label, name=name, vars=vars_, text=body, gf=gf, note=note,
             design=design, grade=grade, inputs=inputs, prts=prts, tests=tests)


A(freq_table_q(
    "ex2a-05-gender-frequency-table",
    "Exercise 2A Q5 - Frequency table for gender",
    design="Counts are randomised but the total is fixed at 15 as in the printed "
           "data, so the percentages stay one-decimal-place clean.",
    vars_="""nF : 4+rand(8);
tot : 15;
nM : tot-nF;
pF : float(round(1000*nF/tot)/10);
pM : float(round(1000*nM/tot)/10);""",
    stem=r"""<p>A group of {@tot@} people were asked to identify their gender as
F = female or M = male. There were {@nF@} responses of F and {@nM@} responses of M.</p>
<p>Complete the frequency table, giving percentages to <strong>one decimal
place</strong>.</p>""",
    gf=r"""<p>The variable <em>gender</em> is <strong>nominal</strong>: the values
are simply names, with no inherent order.</p>
\[ \text{F: } \frac{ {@nF@} }{ {@tot@} }\times 100 = {@pF@}\%, \qquad
   \text{M: } \frac{ {@nM@} }{ {@tot@} }\times 100 = {@pM@}\% \]""",
    note=r"F={@nF@}, M={@nM@}",
    cats=[{"label": "F", "count": "nF", "pct": "pF"},
          {"label": "M", "count": "nM", "pct": "pM"}],
))

A(nq2(
    "ex2a-06-shoe-size-frequency-table",
    "Exercise 2A Q6 - Frequency table for shoe size",
    design="Shoe size is the printed example of a variable that looks numerical "
           "but is being treated as an ordered category; the first part asks "
           "students to count one value and the second to convert it.",
    vars="""tot : 20;
k : 6+rand(6);              /* the size being asked about */
cnt : 2+rand(5);
tapct : float(round(1000*cnt/tot)/10);
w_frac : float(round(1000*cnt/tot)/1000);""",
    text=r"""<p>A group of {@tot@} 18-year-old males were asked to give their shoe
size. Exactly {@cnt@} of them reported a shoe size of {@k@}.</p>""",
    gf=r"""<p>The frequency for size {@k@} is the count itself, {@cnt@}.</p>
\[ \text{percentage frequency} = \frac{ {@cnt@} }{ {@tot@} } \times 100 = {@tapct@}\% \]
<p>Note that <em>shoe size</em> here is being used as an ordered category rather
than a measurement: sizes can be ranked, but the gaps between them are not
uniform lengths.</p>""",
    note=r"size {@k@}: {@cnt@}/{@tot@}",
    parts=[
        dict(prompt=r"What is the <em>frequency</em> for shoe size \( {@k@} \)?",
             ta="cnt", tol="0.5",
             generic="<p>The frequency is simply how many people reported that "
                     "size.</p>"),
        dict(prompt=r"What is the <em>percentage frequency</em> for shoe size "
                    r"\( {@k@} \), to one decimal place?", ta="tapct",
             suffix=" %", tol="0.05",
             misc=[("w_frac", "<p>That is the <em>proportion</em>. Multiply by 100 "
                              "to turn it into a percentage.</p>", "asproportion")],
             generic="<p>Divide the count by the total and multiply by 100.</p>"),
    ],
))

A(nq2(
    "ex2a-07-fast-food-table",
    "Exercise 2A Q7 - Completing a fast-food frequency table",
    design="Reproduces the printed table's missing cells: one percentage and the "
           "total. The modal category is asked separately because reading the "
           "mode off a table is the skill 2A closes on.",
    vars="""nHam : 20+rand(8);
nChi : 5+rand(5);
nFish : 4+rand(5);
nChin : 5+rand(5);
nPizza : 14+rand(8);
nOther : 6+rand(5);
tot : nHam+nChi+nFish+nChin+nPizza+nOther;
tapizza : float(round(1000*nPizza/tot)/10);
taother : float(round(1000*nOther/tot)/10);""",
    text=r"""<p>The table shows the frequency distribution of the favourite type of
fast food of a group of students: hamburgers {@nHam@}, chicken {@nChi@},
fish and chips {@nFish@}, Chinese {@nChin@}, pizza {@nPizza@}, other {@nOther@}.</p>""",
    gf=r"""\[ \text{Total} = {@nHam@}+{@nChi@}+{@nFish@}+{@nChin@}+{@nPizza@}+{@nOther@} = {@tot@} \]
\[ \text{pizza: } \frac{ {@nPizza@} }{ {@tot@} }\times 100 = {@tapizza@}\% \]
<p>The variable <em>Food type</em> is <strong>nominal</strong> — the categories are
just names, with no inherent order.</p>""",
    note=r"tot={@tot@}, pizza={@tapizza@}%",
    grade="3",
    parts=[
        dict(prompt="What is the total number of students?", ta="tot", tol="0.5",
             generic="<p>Add the six frequencies.</p>"),
        dict(prompt="What percentage chose pizza? (one decimal place)",
             ta="tapizza", suffix=" %", tol="0.05",
             generic="<p>Divide the pizza count by the total and multiply by 100.</p>"),
        dict(prompt="How many students preferred Chinese food?", ta="nChin",
             tol="0.5",
             generic="<p>Read the frequency straight from the table.</p>"),
    ],
))

A(nq2(
    "ex2a-08-capital-punishment-table",
    "Exercise 2A Q8 - Completing a capital punishment frequency table",
    design="The missing cell is a *count* recovered from the total, which is the "
           "reverse of the usual direction and the point of the printed question.",
    vars="""tot : 256;
nSA : 21; nA : 11; nDK : 42; nSD : 129;
nD : tot-nSA-nA-nDK-nSD;
paD : float(round(1000*nD/tot)/10);
paSD : float(round(1000*nSD/tot)/10);""",
    text=r"""<p>{@tot@} people were asked whether they agreed that there should be a
return to capital punishment. The responses were: strongly agree {@nSA@},
agree {@nA@}, don't know {@nDK@}, disagree (missing), strongly disagree {@nSD@}.</p>""",
    gf=r"""<p>The missing count is recovered from the total:</p>
\[ {@tot@} - ({@nSA@}+{@nA@}+{@nDK@}+{@nSD@}) = {@nD@} \]
\[ \text{disagree: } \frac{ {@nD@} }{ {@tot@} }\times 100 = {@paD@}\% \]
<p>The most frequent response was <em>strongly disagree</em>, at {@paSD@}%.</p>""",
    note=r"disagree={@nD@}",
    parts=[
        dict(prompt="How many people said 'Disagree'?", ta="nD", tol="0.5",
             generic="<p>Subtract the four known frequencies from the total.</p>"),
        dict(prompt="What percentage said 'Strongly disagree'? (one decimal place)",
             ta="paSD", suffix=" %", tol="0.05",
             generic="<p>Divide by the total of {@tot@} and multiply by 100.</p>"),
    ],
))

A(nq2(
    "ex2a-09-book-types-table",
    "Exercise 2A Q9 - Completing a book-type frequency table",
    vars="""nChild : 45+rand(20);
nFic : 80+rand(20);
nCook : 35+rand(15);
nTrav : 10+rand(12);
nOther : 28+rand(12);
tot : nChild+nFic+nCook+nTrav+nOther;
pFic : float(round(1000*nFic/tot)/10);
pChild : float(round(1000*nChild/tot)/10);""",
    text=r"""<p>A bookseller noted the types of books purchased during a particular
day: children {@nChild@}, fiction {@nFic@}, cooking {@nCook@}, travel {@nTrav@},
other {@nOther@}.</p>""",
    gf=r"""\[ \text{Total} = {@tot@} \]
\[ \text{fiction: } \frac{ {@nFic@} }{ {@tot@} }\times 100 = {@pFic@}\%, \qquad
   \text{children: } \frac{ {@nChild@} }{ {@tot@} }\times 100 = {@pChild@}\% \]""",
    note=r"tot={@tot@}",
    grade="3",
    parts=[
        dict(prompt="How many books were purchased in total?", ta="tot", tol="0.5",
             generic="<p>Add the five frequencies.</p>"),
        dict(prompt="What percentage were classified as 'Fiction'? (one decimal place)",
             ta="pFic", suffix=" %", tol="0.05",
             generic="<p>Divide the fiction count by the total and multiply by 100.</p>"),
        dict(prompt="How many books were classified as 'Fiction'?", ta="nFic",
             tol="0.5", generic="<p>Read the frequency from the data.</p>"),
    ],
))

A(nq2(
    "ex2a-10-age-groups-table",
    "Exercise 2A Q10 - Reading an age-group frequency table",
    design="Age group is the printed example of an ordinal variable built by "
           "banding a continuous one; the modal category is asked because that is "
           "what a bar chart of this table would show at a glance.",
    vars="""tot : 200;
nU18 : 84; n1824 : 26; n2534 : 46; n3544 : 24; n4554 : 8; n55 : 12;
p3544 : float(round(1000*n3544/tot)/10);
pU18 : float(round(1000*nU18/tot)/10);""",
    text=r"""<p>The members of a club were classified by age group, out of {@tot@}
members: under 18 &rarr; {@nU18@}, 18-24 &rarr; {@n1824@}, 25-34 &rarr; {@n2534@},
35-44 &rarr; {@n3544@}, 45-54 &rarr; {@n4554@}, 55 or over &rarr; {@n55@}.</p>""",
    gf=r"""\[ \text{35-44: } \frac{ {@n3544@} }{ {@tot@} }\times 100 = {@p3544@}\% \]
<p>The modal age category is <em>under 18</em>, with {@nU18@} members
({@pU18@}%).</p>
<p><em>Age group</em> here is <strong>ordinal</strong>: age itself is continuous,
but recording it into ordered bands makes the recorded data ordinal.</p>""",
    note=r"mode = under 18",
    parts=[
        dict(prompt="How many people are in the club?", ta="tot", tol="0.5",
             generic="<p>Add the six frequencies.</p>"),
        dict(prompt="What percentage of people in the club were aged 35-44 years? "
                    "(one decimal place)", ta="p3544", suffix=" %", tol="0.05",
             generic="<p>Divide the 35-44 count by the total and multiply by 100.</p>"),
    ],
))

A(nq2(
    "ex2a-11-activity-bar-chart",
    "Exercise 2A Q11 - Reading a bar chart of activity levels",
    design="Values are read off a bar chart rather than a table, so the totals must "
           "be reconstructed by adding the bar heights -- the step students skip.",
    vars="""nSlight : 5+rand(4);
nMod : 50+rand(12);
nLot : 15+rand(8);
tot : nSlight+nMod+nLot;
pMod : float(round(1000*nMod/tot)/10);""",
    text=r"""<p>In a survey, people were asked to select their level of activity as
'slight', 'moderate' or 'a lot'. A bar chart of their responses shows frequencies
of {@nSlight@} for 'slight', {@nMod@} for 'moderate' and {@nLot@} for 'a lot'.</p>""",
    gf=r"""<p>The variable is <em>Level of activity</em>, and it is
<strong>ordinal</strong> — the three categories have a natural order.</p>
\[ \text{Total} = {@nSlight@}+{@nMod@}+{@nLot@} = {@tot@} \]
<p>The modal category is 'moderate', chosen by {@nMod@} people
(\({@pMod@}\%\)).</p>""",
    note=r"tot={@tot@}, mode=moderate",
    grade="3",
    parts=[
        dict(prompt="How many people responded to this question in the survey?",
             ta="tot", tol="0.5",
             generic="<p>Add the heights of all three bars.</p>"),
        dict(prompt="How many people responded that they exercise 'a lot'?",
             ta="nLot", tol="0.5",
             generic="<p>Read the height of the 'a lot' bar.</p>"),
        dict(prompt="What percentage chose the modal category? (one decimal place)",
             ta="pMod", suffix=" %", tol="0.05",
             generic="<p>The modal category is the tallest bar. Divide its "
                     "frequency by the total and multiply by 100.</p>"),
    ],
))

A(nq2(
    "ex2a-12-income-bar-chart",
    "Exercise 2A Q12 - Reading a percentage bar chart of incomes",
    design="A percentage bar chart with a known group size, so the assessed step is "
           "converting a percentage back into a count -- the reverse of 2A's usual "
           "direction.",
    vars="""tot : 200;
pMode : 40;
pLow : 6.5;
taMode : float(round(pMode/100*tot));
taLow : float(round(pLow/100*tot));""",
    text=r"""<p>A percentage bar chart shows the incomes of people in a company with
{@tot@} employees. The modal income category, \$60,000-\$79,999, accounts for
{@pMode@}% of employees, and {@pLow@}% earn less than \$20,000.</p>""",
    gf=r"""<p><em>Income category</em> is <strong>ordinal</strong>: the bands have a
natural order.</p>
\[ {@pMode@}\% \text{ of } {@tot@} = \frac{ {@pMode@} }{100}\times{@tot@} = {@taMode@} \]
<p>A percentage bar chart tells you the <em>proportion</em> in each band; to get a
count you must know the group size and convert back.</p>""",
    note=r"{@pMode@}% of {@tot@}",
    parts=[
        dict(prompt="How many employees earned salaries in the modal income category?",
             ta="taMode", tol="0.5",
             generic="<p>Find {@pMode@}% of {@tot@} employees.</p>"),
        dict(prompt="How many earned less than $20,000?", ta="taLow", tol="0.5",
             generic="<p>Find {@pLow@}% of {@tot@} employees.</p>"),
    ],
))

# ------------------------------------------------------------------ 2B ------
# 2B is about writing reports, which is not auto-markable prose. Each question
# therefore asks for the specific quantities a good report must quote, plus a
# choice of the correct summarising sentence -- which is markable, and targets
# the same judgement the written report is testing.


def report_q(label, name, vars_, stem, gf, note, claims, quantity, design="",
             grade="2"):
    """Report-writing item: pick the accurate summary, and quote the key figure."""
    opts = ", ".join(
        f'[{i+1}, is(equal(tachoice,{i+1})), claims[{i+1}]]'
        for i in range(len(claims)))
    v = vars_ + f"""
claims : [{", ".join(claims)}];
opts : [{opts}];"""
    return Q(
        label=label, name=name, vars=v, design=design, grade=grade,
        text=stem.rstrip() + """
<div><p>Which sentence reports this distribution accurately?</p>
<p>[[input:ans1]] [[validation:ans1]] [[feedback:prt1]]</p></div>
<div><p>""" + quantity["prompt"] + """ [[input:ans2]] [[validation:ans2]]
[[feedback:prt2]]</p></div>""",
        gf=gf, note=note,
        inputs=[mcq("ans1", "opts", type="radio"), num("ans2", quantity["ta"])],
        prts=[
            chain("prt1", "AlgEquiv", "", ta="tachoice", sans="ans1",
                  generic="<p>Not correct. A good report names the modal category, "
                          "quotes figures that actually match the data, and states "
                          "the group size.</p>"),
            chain("prt2", "NumAbsolute", quantity.get("tol", "0.05"),
                  ta=quantity["ta"], sans="ans2",
                  generic=quantity.get("generic",
                                       "<p>Re-read the relevant figure.</p>")),
        ],
        tests=[
            ("Both correct", {"ans1": "tachoice", "ans2": quantity["ta"]},
             [("prt1", 1, "prt1-correct"), ("prt2", 1, "prt2-correct")]),
            ("Wrong claim", {"ans1": "ev(if tachoice=1 then 2 else 1,simp)",
                             "ans2": quantity["ta"]},
             [("prt1", 0, "prt1-wrong"), ("prt2", 1, "prt2-correct")]),
        ],
    )


A(report_q(
    "ex2b-01-fast-food-report",
    "Exercise 2B Q1 - Reporting on preferred fast food",
    design="The printed exercise is a fill-in-the-blanks report. Here the student "
           "picks the accurate summary from three, one of which swaps the modal "
           "category and one of which misquotes the group size -- the two errors "
           "the blanks were guarding against.",
    vars_="""tot : 69;
pHam : 33.3; pPizza : 26.1; pOther : 11.6;
tachoice : 2;""",
    stem=r"""<p>A group of {@tot@} students were asked to nominate their preferred
type of fast food. The percentage frequencies were: hamburgers {@pHam@}%,
chicken 10.1%, fish and chips 8.7%, Chinese 10.1%, pizza {@pPizza@}%,
other {@pOther@}%.</p>""",
    gf=r"""<p>A correct report names the <em>modal</em> category (hamburgers, at
{@pHam@}%), then the next most popular (pizza, {@pPizza@}%), and states the group
size ({@tot@} students). The remaining categories sit at around 10% each and do not
each need naming.</p>""",
    note=r"mode=hamburgers",
    claims=[
        '"A group of 69 students were asked their favourite fast food. The most popular response was pizza (33.3%), followed by hamburgers (26.1%)."',
        '"A group of 69 students were asked their favourite fast food. The most popular response was hamburgers (33.3%), followed by pizza (26.1%). The rest were almost evenly split between chicken, fish and chips, Chinese and other, all around 10%."',
        '"A group of 100 students were asked their favourite fast food. Hamburgers and pizza were equally popular."',
    ],
    quantity=dict(prompt="What percentage chose the modal category?", ta="pHam",
                  generic="<p>The modal category is the one with the highest "
                          "percentage frequency.</p>"),
))

A(report_q(
    "ex2b-02-capital-punishment-report",
    "Exercise 2B Q2 - Reporting on attitudes to capital punishment",
    vars_="""tot : 256;
pSD : 50.4; pD : 20.7; pDK : 16.4; pA : 4.3; pSA : 8.2;
tachoice : 1;""",
    stem=r"""<p>{@tot@} people were asked whether they agreed that there should be a
return to capital punishment. The percentages were: strongly agree {@pSA@}%,
agree {@pA@}%, don't know {@pDK@}%, disagree {@pD@}%, strongly disagree {@pSD@}%.</p>""",
    gf=r"""<p>The majority — {@pSD@}% — strongly disagreed, followed by {@pD@}% who
disagreed. Support was low: only {@pA@}% agreed and {@pSA@}% strongly agreed, with
the remaining {@pDK@}% saying they didn't know.</p>
<p>Because the variable is ordinal, a good report follows the categories in order
rather than jumping about.</p>""",
    note=r"mode=strongly disagree",
    claims=[
        '"A group of 256 people were asked about a return to capital punishment. The majority strongly disagreed (50.4%), followed by those who disagreed (20.7%). Support was quite low, with only 4.3% agreeing and 8.2% strongly agreeing. The remaining 16.4% said they didn\'t know."',
        '"A group of 256 people were asked about a return to capital punishment. The majority strongly agreed (50.4%), followed by those who agreed (20.7%)."',
        '"Opinion was evenly divided, with about a fifth of respondents choosing each of the five options."',
    ],
    quantity=dict(prompt="What percentage disagreed (not strongly)?", ta="pD",
                  generic="<p>Read the 'disagree' row.</p>"),
))

A(report_q(
    "ex2b-03-leisure-activity-report",
    "Exercise 2B Q3 - Reporting on preferred leisure activity",
    design="Six categories, so the report should not name every one -- one "
           "distractor does exactly that and buries the finding.",
    vars_="""tot : 200;
pNet : 42; pMusic : 23; pRead : 13; pTV : 12; pOther : 6; pPhone : 4;
tachoice : 1;""",
    stem=r"""<p>A group of {@tot@} students were asked how they prefer to spend their
leisure time: internet and digital games {@pNet@}%, read {@pRead@}%,
listen to music {@pMusic@}%, watch TV or go to movies {@pTV@}%,
phone friends {@pPhone@}%, other {@pOther@}%.</p>""",
    gf=r"""<p>The most popular activity was the internet and digital games
({@pNet@}%), followed by listening to music ({@pMusic@}%). Reading and watching TV
each attracted a little over 10%, while phoning friends was least popular at
{@pPhone@}%.</p>
<p>With six categories, a report should pick out the mode and the broad pattern
rather than listing every category.</p>""",
    note=r"mode=internet",
    claims=[
        '"Of 200 students, the most popular leisure activity was the internet and digital games (42%), followed by listening to music (23%). Reading and watching TV each attracted a little over 10%, while phoning friends was least popular at 4%."',
        '"Of 200 students, 42% chose internet and digital games, 13% read, 23% listen to music, 12% watch TV, 4% phone friends and 6% chose other."',
        '"Of 200 students, reading was the most popular leisure activity."',
    ],
    quantity=dict(prompt="What percentage chose the modal activity?", ta="pNet",
                  generic="<p>The mode is the activity with the highest "
                          "percentage.</p>"),
))

A(report_q(
    "ex2b-04-salary-importance-report",
    "Exercise 2B Q4 - Reporting on the importance of salary",
    vars_="""tot : 600;
pVery : 30; pImp : 55; pSome : 10; pNot : 5;
nImp : float(round(pImp/100*tot));
tachoice : 2;""",
    stem=r"""<p>A group of {@tot@} employees rated the importance of salary in
determining how they felt about their job. A percentage bar chart shows: very
important {@pVery@}%, important {@pImp@}%, somewhat important {@pSome@}%,
not at all important {@pNot@}%.</p>""",
    gf=r"""<p>The great majority rated salary as at least important: {@pImp@}% said
'important' and a further {@pVery@}% said 'very important', so {@pVery@}+{@pImp@} =
85% in total. Only {@pNot@}% said salary was not at all important.</p>
\[ {@pImp@}\% \text{ of } {@tot@} = {@nImp@} \text{ employees} \]""",
    note=r"mode=important",
    claims=[
        '"Of 600 employees, salary was rated as not at all important by the majority."',
        '"Of 600 employees, the most common rating of salary was \'important\' (55%), with a further 30% rating it \'very important\' — so 85% regarded salary as at least important. Only 5% said it was not at all important."',
        '"Employees were evenly split across the four ratings of the importance of salary."',
    ],
    quantity=dict(prompt="How many employees rated salary as 'important'?",
                  ta="nImp", tol="0.5",
                  generic="<p>Find {@pImp@}% of {@tot@} employees.</p>"),
))

A(classify(
    "ex2b-05-climate-survey",
    "Exercise 2B Q5 - Designing a survey question",
    design="The printed exercise asks students to run their own class survey, "
           "which cannot be auto-marked. It is converted into the judgement that "
           "the survey design actually rests on: what kind of variable a given "
           "response scale produces, and hence which display is appropriate.",
    grade="1",
    stem="<p>You are designing a survey question, <q>How concerned are you about "
         "climate change?</q>, and choosing a response scale. For the scale below, "
         "what kind of variable does it produce?</p>",
    bank='''["Respondents choose one of 'not at all concerned', 'slightly concerned', 'moderately concerned', 'very concerned', 'extremely concerned'.", 2,
  "Ordinal: the five responses name levels of concern and have a clear order from least to most concerned. A bar chart is the appropriate display, with the categories left in their natural order."],
 ["Respondents write down the number of climate-related news articles they read last week.", 3,
  "Discrete numerical: the responses are counts, so a histogram or dot plot is appropriate, not a bar chart."],
 ["Respondents name the single environmental issue they care most about.", 1,
  "Nominal: the responses are names of issues with no inherent order, so a bar chart with categories sorted by frequency is appropriate."],
 ["Respondents record how many hours they spent on environmental volunteering last month.", 4,
  "Continuous numerical: hours are measured and can take any value in a range, so a histogram is the appropriate display."]''',
    options=["Nominal", "Ordinal", "Discrete numerical", "Continuous numerical"],
))
