"""Chapter 2, section 2C: frequency tables and histograms for numerical data.

Two conversion notes.

The exercises that say "use a CAS calculator to construct a histogram with a
column width of w and a starting point of s" are now paired with the interactive
histogram explorer in the chapter. The question therefore asks what the student
should *read off* that display -- the range and frequency of a given interval,
the modal interval, and how those change when the settings change. That last
part is new: it is the thing the calculator exercise could not ask, because on a
calculator you only ever see one setting at a time.

Histogram-drawing tasks become the numbers that determine the histogram (interval
boundaries and column heights), which is what a marker would check anyway.
"""

from stackgen import Q, num, mcq, chain, PRT, Node
from qhelp import nq, nq2, TOL, TOL_TIGHT, TOL_WHOLE
from q2_ab import freq_table_q

EX2_C = []
A = EX2_C.append


def counts_q(label, name, vars_, stem, gf, note, boxes, design="", grade=None):
    """Several counts read from data or a display, one PRT per count."""
    inputs, prts, correct, rows = [], [], {}, []
    for i, b in enumerate(boxes, start=1):
        an, pn = f"ans{i}", f"prt{i}"
        rows.append(f'<div><p>{b["prompt"]} [[input:{an}]]{b.get("suffix","")} '
                    f'[[validation:{an}]] [[feedback:{pn}]]</p></div>')
        inputs.append(num(an, b["ta"]))
        prts.append(chain(pn, "NumAbsolute", b.get("tol", "0.5"), ta=b["ta"],
                          sans=an, misconceptions=list(b.get("misc", ())),
                          generic=b.get("generic", "<p>Re-read the display.</p>")))
        correct[an] = b["ta"]
    tests = [("All correct", correct,
              [(f"prt{i}", 1, f"prt{i}-correct") for i in range(1, len(boxes) + 1)])]
    for i, b in enumerate(boxes, start=1):
        for val, _fb, sfx in b.get("misc", ()):
            ins = dict(correct); ins[f"ans{i}"] = val
            tests.append((f"Part {i} diagnostic: {sfx}", ins,
                          [(f"prt{j}", 1 if j != i else 0,
                            f"prt{j}-correct" if j != i else f"prt{i}-{sfx}")
                           for j in range(1, len(boxes) + 1)]))
    return Q(label=label, name=name, vars=vars_, design=design,
             grade=grade or str(len(boxes)),
             text=stem.rstrip() + "\n" + "\n".join(rows),
             gf=gf, note=note, inputs=inputs, prts=prts, tests=tests)


# ------------------------------------------------- Now try this 9, 10 -------

A(freq_table_q(
    "nt2-09-discrete-frequency-table",
    "Now try this 9 - Frequency table for discrete numerical data",
    design="Total fixed at 24 as in the printed task (faulty widgets over a "
           "24-hour period), so the percentages stay clean. Counts are randomised "
           "but always sum to 24.",
    vars_="""tot : 24;
n0 : 7+rand(4);
n1 : 7+rand(4);
n2 : 3+rand(2);
n3 : 1+rand(2);
rest : tot-n0-n1-n2-n3;
n4 : max(0, rest-1);
n5 : rest-n4;
p0 : float(round(1000*n0/tot)/10);
p1 : float(round(1000*n1/tot)/10);
p2 : float(round(1000*n2/tot)/10);
p3 : float(round(1000*n3/tot)/10);""",
    stem=r"""<p>The number of faulty widgets produced each hour over a {@tot@}-hour
period by a certain machine gave these counts: {@n0@} hours with 0 faulty widgets,
{@n1@} hours with 1, {@n2@} hours with 2, {@n3@} hours with 3, and the remaining
{@n4+n5@} hours with 4 or more.</p>
<p>Complete the frequency table for the values 0 to 3, giving percentages to
<strong>one decimal place</strong>.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> Determine the minimum and maximum values the
variable <em>faulty widgets</em> can take from the data set.</p>
<p><strong>Hint 2.</strong> When you have counted the frequencies for each value,
check that they add to {@tot@}.</p>
<p><strong>Hint 3.</strong> Check that the percentage frequencies add to 100%.</p>
\[ \text{value } 0: \frac{ {@n0@} }{ {@tot@} }\times 100 = {@p0@}\% \]
<p>A discrete variable taking only a few values is tabulated value by value, with
every value between the minimum and the maximum listed &mdash; including any that
happen to have a frequency of zero.</p>""",
    note=r"0:{@n0@}, 1:{@n1@}, 2:{@n2@}, 3:{@n3@}",
    cats=[{"label": "0", "count": "n0", "pct": "p0"},
          {"label": "1", "count": "n1", "pct": "p1"},
          {"label": "2", "count": "n2", "pct": "p2"},
          {"label": "3", "count": "n3", "pct": "p3"}],
))

A(counts_q(
    "nt2-10-grouped-frequency-table",
    "Now try this 10 - Grouped frequency table for a discrete numerical variable",
    design="The printed task fixes the interval width at 10 and the data at 30 "
           "values. The assessed decisions are how many intervals are needed and "
           "which interval a boundary value falls into -- the classic slip.",
    vars_="""w : 10;
lo : 0;
hi : 60+rand(5);
nint : ceiling((hi+1)/w);
b : rand(nint);
blo : lo+b*w;
bhi : blo+w-1;
cnt : 2+rand(6);
tot : 30;
pcnt : float(round(1000*cnt/tot)/10);""",
    stem=r"""<p>A group of {@tot@} people were each asked the number of times they
dined in a restaurant in the last 3 months. The values range from {@lo@} to
{@hi@}, and are to be grouped in intervals of width {@w@}, starting at {@lo@}.</p>
<p>Suppose {@cnt@} people fall in the interval {@blo@}&ndash;{@bhi@}.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> Group the data in intervals of width {@w@}.</p>
<p><strong>Hint 2.</strong> When you have counted the frequencies for each group,
check that they add to {@tot@}.</p>
<p><strong>Hint 3.</strong> Check that the percentage frequencies add to 100%.</p>
<p>The largest value is {@hi@}, so intervals of width {@w@} starting at {@lo@} need
to run up to at least {@hi@}. That takes \({@nint@}\) intervals.</p>
\[ \frac{ {@cnt@} }{ {@tot@} }\times 100 = {@pcnt@}\% \]
<p>Note that the interval {@blo@}&ndash;{@bhi@} contains {@w@} whole-number values,
not {@w@}+1: the next interval begins at \({@bhi+1@}\).</p>""",
    note=r"{@nint@} intervals, {@blo@}-{@bhi@}: {@cnt@}",
    boxes=[
        dict(prompt="How many intervals of width {@w@} are needed, starting at {@lo@}?",
             ta="nint",
             generic="<p>Divide the largest value by the interval width and round "
                     "up, remembering that the first interval starts at {@lo@}.</p>"),
        dict(prompt="What is the percentage frequency for the interval "
                    "{@blo@}&ndash;{@bhi@}? (one decimal place)",
             ta="pcnt", suffix=" %", tol="0.05",
             generic="<p>Divide the interval's count by {@tot@} and multiply by 100.</p>"),
        dict(prompt="What is the smallest value that falls in the <em>next</em> "
                    "interval?", ta="ev(bhi+1,simp)",
             misc=[("bhi", "<p>That value is the top of the interval you were "
                           "given, so it belongs to <em>that</em> interval. The "
                           "next one starts one unit higher.</p>", "boundary")],
             generic="<p>Intervals must not overlap and must not leave gaps, so "
                     "the next one starts immediately after {@bhi@}.</p>"),
    ],
))

# ------------------------------------------------ Now try this 12, 13 -------

A(counts_q(
    "nt2-12-discrete-histogram",
    "Now try this 12 - Histogram for ungrouped discrete data",
    design="A histogram cannot be drawn into a STACK input, so the task becomes "
           "the numbers that fix the columns: where a given column starts and "
           "ends, and how tall it is. For ungrouped discrete data the column is "
           "centred on the value, which is the point students miss.",
    vars_="""tot : 24;
v : 1+rand(4);
h : 3+rand(6);
lo : float(v-0.5);
hi : float(v+0.5);""",
    stem=r"""<p>You are drawing a histogram of the <em>Number of faulty widgets</em>
data from Now try this 9. The value {@v@} occurs {@h@} times.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> The horizontal axis is labelled
<em>Number of faulty widgets</em>.</p>
<p><strong>Hint 2.</strong> The vertical axis is labelled Frequency. The scale
should start at 0 and extend slightly beyond the maximum frequency.</p>
<p>The data is discrete and ungrouped, so each column has width 1 and is
<em>centred</em> on its data value. The column for {@v@} therefore runs from
\({@lo@}\) to \({@hi@}\), and its height is the frequency, {@h@}.</p>""",
    note=r"value {@v@}, freq {@h@}",
    boxes=[
        dict(prompt=r"At what value does the column for \( {@v@} \) start?",
             ta="lo", tol="0.05",
             misc=[("v", "<p>That is the data value itself. For ungrouped discrete "
                         "data the column is <em>centred</em> on the value, so it "
                         "starts half a unit below it.</p>", "atvalue")],
             generic="<p>The column has width 1 and is centred on {@v@}.</p>"),
        dict(prompt=r"At what value does it end?", ta="hi", tol="0.05",
             generic="<p>Half a unit above {@v@}.</p>"),
        dict(prompt="How tall is it?", ta="h",
             generic="<p>The height of a histogram column is the frequency.</p>"),
    ],
))

A(counts_q(
    "nt2-13-continuous-histogram",
    "Now try this 13 - Histogram for grouped continuous data",
    design="Contrasts deliberately with Now try this 12: grouped continuous "
           "columns touch and start at the interval boundary, rather than being "
           "centred on a value. An 'centred it anyway' diagnostic catches the "
           "carry-over.",
    vars_="""w : 5;
k : rand(8);
lo : k*w;
hi : lo+w;
h : [47,52,21,9,7,5,5,2][min(k,7)+1];
tot : 150;""",
    stem=r"""<p>The number of hours per week spent on email by a group of {@tot@}
people is grouped into intervals of width {@w@}, starting at 0. The interval
beginning at {@lo@} has a frequency of {@h@}.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> Mark the horizontal scale using the beginning
of each interval as the scale points; that is, 0, 5, 10, <m>\ldots</m></p>
<p><strong>Hint 2.</strong> The vertical axis is labelled Frequency, starting at 0
and extending slightly beyond the maximum frequency.</p>
<p><strong>Hint 3.</strong> There should be no gaps between the columns.</p>
<p>The data is continuous and grouped, so each column starts at the beginning of
its interval and finishes at the beginning of the next. This column runs from
\({@lo@}\) to \({@hi@}\), with height {@h@}.</p>""",
    note=r"interval {@lo@}-{@hi@}, freq {@h@}",
    boxes=[
        dict(prompt="At what value does this column start?", ta="lo",
             misc=[("ev(lo-w/2,simp)",
                    "<p>That would be right for <em>ungrouped discrete</em> data, "
                    "where columns are centred on the value. Grouped continuous "
                    "columns start at the interval boundary.</p>", "centred")],
             generic="<p>A grouped column starts at the beginning of its interval.</p>"),
        dict(prompt="At what value does it end?", ta="hi",
             generic="<p>It finishes where the next interval begins.</p>"),
        dict(prompt="How tall is it?", ta="h",
             generic="<p>The height of the column is the frequency for the interval.</p>"),
    ],
))

# ------------------------------------------------------- Exercise 2C --------

A(counts_q(
    "ex2c-01-homework-days-table",
    "Exercise 2C Q1 - Frequency table and histogram for homework days",
    vars_="""tot : 20;
n1 : 7; n2 : 4; n3 : 3; n4 : 3; n5 : tot-n1-n2-n3-n4;
tall : float(max(n1,n2,n3,n4,n5));""",
    stem=r"""<p>A group of {@tot@} students were surveyed about the number of days
they completed homework over a one-week period. The counts were: 1 day &rarr;
{@n1@}, 2 days &rarr; {@n2@}, 3 days &rarr; {@n3@}, 4 days &rarr; {@n4@},
5 days &rarr; {@n5@}.</p>""",
    gf=r"""<p>The frequencies must add to the number of students:</p>
\[ {@n1@}+{@n2@}+{@n3@}+{@n4@}+{@n5@} = {@tot@} \]
<p>On the histogram the tallest column has height {@tall@}, at 1 day. Because the
data is discrete and ungrouped, each column is centred on its value.</p>""",
    note=r"tot={@tot@}, tallest={@tall@}",
    boxes=[
        dict(prompt="How many students completed homework on 5 days?", ta="n5",
             generic="<p>The five frequencies must add to {@tot@}.</p>"),
        dict(prompt="On the histogram, how tall is the tallest column?", ta="tall",
             generic="<p>The tallest column has the largest frequency.</p>"),
    ],
))

A(counts_q(
    "ex2c-02-womens-heights-grouped",
    "Exercise 2C Q2 - Grouped frequency table for players' heights",
    design="Uses the printed intervals of width 5 starting at 160, so the assessed "
           "step is assigning boundary values to the right interval.",
    vars_="""w : 5;
lo0 : 160;
k : rand(5);
blo : lo0+k*w;
bhi : blo+w-1;
freqs : [5,7,5,4,3,1];
h : freqs[k+1];
tot : 25;""",
    stem=r"""<p>The heights, in centimetres, of {@tot@} players in a women's football
team are grouped in intervals of width {@w@} starting at {@lo0@}. The interval
{@blo@}&ndash;{@bhi@} has a frequency of {@h@}.</p>""",
    gf=r"""<p>The interval {@blo@}&ndash;{@bhi@} contains all heights from {@blo@} up
to but not including \({@bhi+1@}\), so a player of exactly \({@bhi+1@}\) cm belongs
to the <em>next</em> interval.</p>
<p>On the histogram this column runs from {@blo@} to \({@bhi+1@}\), with height
{@h@}. Grouped columns touch: there are no gaps.</p>""",
    note=r"{@blo@}-{@bhi@}: {@h@}",
    boxes=[
        dict(prompt="A player is exactly {@bhi+1@} cm tall. What is the lower "
                    "boundary of the interval she belongs to?", ta="ev(bhi+1,simp)",
             misc=[("blo", "<p>She is taller than the top of that interval. "
                           "Intervals must not overlap, so she falls in the next "
                           "one up.</p>", "wronginterval")],
             generic="<p>Intervals run from their stated start up to, but not "
                     "including, the start of the next.</p>"),
        dict(prompt="On the histogram, how tall is the column for "
                    "{@blo@}&ndash;{@bhi@}?", ta="h",
             generic="<p>The height of a histogram column is the interval's "
                     "frequency.</p>"),
    ],
))

A(freq_table_q(
    "ex2c-03-magazines-table",
    "Exercise 2C Q3 - Frequency table for magazines purchased",
    design="Small discrete data set with a zero-frequency value possible, which is "
           "the reason the printed instruction says to list every value between "
           "the minimum and the maximum.",
    vars_="""tot : 15;
n0 : 3+rand(2);
n1 : 4+rand(2);
n2 : 3+rand(2);
n3 : tot-n0-n1-n2;
p0 : float(round(1000*n0/tot)/10);
p1 : float(round(1000*n1/tot)/10);
p2 : float(round(1000*n2/tot)/10);
p3 : float(round(1000*n3/tot)/10);""",
    stem=r"""<p>The number of magazines purchased in a month by {@tot@} different
people gave these counts: 0 &rarr; {@n0@}, 1 &rarr; {@n1@}, 2 &rarr; {@n2@},
3 or more &rarr; {@n3@}.</p>
<p>Complete the frequency table, giving percentages to <strong>one decimal
place</strong>.</p>""",
    gf=r"""\[ \text{value } 0: \frac{ {@n0@} }{ {@tot@} }\times 100 = {@p0@}\% \]
<p>and similarly for the other values. The frequencies must add to {@tot@} and the
percentages to 100%.</p>""",
    note=r"0:{@n0@} 1:{@n1@} 2:{@n2@}",
    cats=[{"label": "0", "count": "n0", "pct": "p0"},
          {"label": "1", "count": "n1", "pct": "p1"},
          {"label": "2", "count": "n2", "pct": "p2"},
          {"label": "3 or more", "count": "n3", "pct": "p3"}],
))

A(counts_q(
    "ex2c-04-money-carried-grouped",
    "Exercise 2C Q4 - Grouped frequency table for money carried",
    design="Intervals of $5 starting at $0, as printed. The trap is $5.00 exactly, "
           "which belongs to the second interval, not the first.",
    vars_="""w : 5;
tot : 20;
k : rand(5);
blo : k*w;
bhi : blo+w;
freqs : [8,4,3,2,3];
h : freqs[k+1];
pct : float(round(1000*h/tot)/10);""",
    stem=r"""<p>The amount of money carried by {@tot@} students is grouped into
intervals of \${@w@}, starting at \$0. The interval from \${@blo@} to under
\${@bhi@} contains {@h@} students.</p>""",
    gf=r"""<p>Money is continuous, so the interval runs from \${@blo@} up to but not
including \${@bhi@}. A student carrying exactly \${@bhi@} belongs to the next
interval.</p>
\[ \frac{ {@h@} }{ {@tot@} }\times 100 = {@pct@}\% \]""",
    note=r"{@blo@}-{@bhi@}: {@h@}",
    boxes=[
        dict(prompt="What percentage of students are in this interval? "
                    "(one decimal place)", ta="pct", suffix=" %", tol="0.05",
             generic="<p>Divide the count by {@tot@} and multiply by 100.</p>"),
        dict(prompt="A student carries exactly \\${@bhi@}. What is the lower "
                    "boundary of their interval?", ta="bhi",
             misc=[("blo", "<p>Exactly \\${@bhi@} is not below \\${@bhi@}, so it "
                           "falls in the next interval up.</p>", "boundary")],
             generic="<p>Intervals include their lower endpoint but not their "
                     "upper one.</p>"),
    ],
))

A(counts_q(
    "ex2c-05-line-length-table",
    "Exercise 2C Q5 - Reading a grouped frequency table of line lengths",
    design="Requires adding several intervals together, which is what 'less than' "
           "and 'or more' questions really test.",
    vars_="""tot : 28;
f1 : 1; f2 : 2; f3 : 8; f4 : 9; f5 : 7; f6 : 1;
under30 : f1+f2;
atleast32 : f5+f6;
under31 : f1+f2+f3;
pUnder31 : float(round(1000*under31/tot)/10);""",
    stem=r"""<p>{@tot@} students drew a line they estimated to be 30 cm long. The
grouped frequencies were: 28.0&ndash;28.9 &rarr; {@f1@}, 29.0&ndash;29.9 &rarr;
{@f2@}, 30.0&ndash;30.9 &rarr; {@f3@}, 31.0&ndash;31.9 &rarr; {@f4@},
32.0&ndash;32.9 &rarr; {@f5@}, 33.0&ndash;33.9 &rarr; {@f6@}.</p>""",
    gf=r"""<p>Lengths of less than 30 cm are the first two intervals:</p>
\[ {@f1@}+{@f2@} = {@under30@} \]
<p>Lengths of 32 cm or more are the last two:</p>
\[ {@f5@}+{@f6@} = {@atleast32@} \]
<p>Lengths of less than 31 cm are the first three:</p>
\[ {@f1@}+{@f2@}+{@f3@} = {@under31@}, \qquad
   \frac{ {@under31@} }{ {@tot@} }\times 100 = {@pUnder31@}\% \]""",
    note=r"<30: {@under30@}, >=32: {@atleast32@}",
    boxes=[
        dict(prompt="How many drew a line of less than 30 cm?", ta="under30",
             generic="<p>Add the intervals that lie entirely below 30.</p>"),
        dict(prompt="How many drew a line of 32 cm or more?", ta="atleast32",
             generic="<p>Add the intervals from 32.0 upwards.</p>"),
        dict(prompt="What percentage drew a line of less than 31 cm? "
                    "(one decimal place)", ta="pUnder31", suffix=" %", tol="0.05",
             generic="<p>Add the first three intervals, then divide by {@tot@} and "
                     "multiply by 100.</p>"),
    ],
))

A(counts_q(
    "ex2c-06-children-in-family-histogram",
    "Exercise 2C Q6 - Reading a histogram of children in the family",
    design="Reads counts straight off a histogram, including an 'or more' question "
           "that requires adding the tail -- and the total, which requires adding "
           "every column.",
    vars_="""f1 : 4; f2 : 10; f3 : 5; f4 : 4; f6 : 2; f7 : 1; f9 : 2;
tot : f1+f2+f3+f4+f6+f7+f9;
sixplus : f6+f7+f9;""",
    stem=r"""<p>The number of children in the family for each student in a class is
shown in a histogram with column heights: 1 &rarr; {@f1@}, 2 &rarr; {@f2@},
3 &rarr; {@f3@}, 4 &rarr; {@f4@}, 6 &rarr; {@f6@}, 7 &rarr; {@f7@},
9 &rarr; {@f9@} (the columns for 5 and 8 have height 0).</p>""",
    gf=r"""<p>Only children come from families of 1 child, so that column, {@f1@}.
The most common number of children is 2, with {@f2@} students &mdash; that is the
mode.</p>
\[ \text{6 or more: } {@f6@}+{@f7@}+{@f9@} = {@sixplus@} \]
\[ \text{class size} = {@tot@} \]
<p>Reading a total off a histogram means adding every column height, including the
ones that are zero.</p>""",
    note=r"tot={@tot@}, mode=2",
    boxes=[
        dict(prompt="How many students are the only child in a family?", ta="f1",
             generic="<p>Read the height of the column at 1.</p>"),
        dict(prompt="What is the most common number of children in a family?",
             ta="2",
             generic="<p>The mode is the value with the tallest column.</p>"),
        dict(prompt="How many students come from families with 6 or more children?",
             ta="sixplus",
             generic="<p>Add the heights of the columns at 6 and above.</p>"),
        dict(prompt="How many students are there in the class?", ta="tot",
             generic="<p>Add every column height.</p>"),
    ],
))

A(counts_q(
    "ex2c-07-quiz-marks-histogram",
    "Exercise 2C Q7 - Reading a histogram of quiz marks",
    design="Includes the pass/fail split, which needs several intervals added and "
           "then converted to a percentage -- the two-step the printed part e asks "
           "for.",
    vars_="""f0 : 2; f10 : 0; f20 : 3; f30 : 3; f40 : 7; f50 : 9;
f60 : 10; f70 : 8; f80 : 4; f90 : 2;
tot : f0+f10+f20+f30+f40+f50+f60+f70+f80+f90;
passed : f50+f60+f70+f80+f90;
failed : tot-passed;
pFail : float(round(100*failed/tot));""",
    stem=r"""<p>A histogram of quiz marks for a class of Year 11 students has column
heights: 0&ndash;9 &rarr; {@f0@}, 10&ndash;19 &rarr; {@f10@}, 20&ndash;29 &rarr;
{@f20@}, 30&ndash;39 &rarr; {@f30@}, 40&ndash;49 &rarr; {@f40@}, 50&ndash;59 &rarr;
{@f50@}, 60&ndash;69 &rarr; {@f60@}, 70&ndash;79 &rarr; {@f70@}, 80&ndash;89 &rarr;
{@f80@}, 90&ndash;99 &rarr; {@f90@}.</p>
<p>A mark of 50 or more is a pass.</p>""",
    gf=r"""<p>The interval 10&ndash;19 has height {@f10@}, so no students scored
there. The class size is the sum of all ten columns, {@tot@}.</p>
<p>The modal interval is 60&ndash;69, with {@f60@} students.</p>
\[ \text{passed} = {@f50@}+{@f60@}+{@f70@}+{@f80@}+{@f90@} = {@passed@},
   \qquad \text{failed} = {@tot@}-{@passed@} = {@failed@} \]
\[ \frac{ {@failed@} }{ {@tot@} }\times 100 \approx {@pFail@}\% \]""",
    note=r"tot={@tot@}, passed={@passed@}",
    boxes=[
        dict(prompt="How many students scored from 10 to 19 marks?", ta="f10",
             generic="<p>Read the height of that column &mdash; it may be zero.</p>"),
        dict(prompt="How many students attempted the quiz?", ta="tot",
             generic="<p>Add every column height.</p>"),
        dict(prompt="How many students passed?", ta="passed",
             generic="<p>Add the columns from 50 upwards.</p>"),
        dict(prompt="What percentage did <em>not</em> pass? (nearest whole number)",
             ta="pFail", suffix=" %", tol="0.5",
             misc=[("ev(float(round(100*passed/tot)),simp)",
                    "<p>That is the percentage who <em>passed</em>. The question "
                    "asks for those who did not.</p>", "complement")],
             generic="<p>Divide the number who failed by the class size and "
                     "multiply by 100.</p>"),
    ],
))

A(counts_q(
    "ex2c-08-textbook-prices",
    "Exercise 2C Q8 - Textbook prices, using the histogram explorer",
    design="Replaces the printed 'use a CAS calculator with column width 10 and "
           "starting point 10'. Parts a-c are read off the explorer at those "
           "settings; part d is new and only possible interactively -- it asks "
           "what happens to the modal interval when the width changes, which a "
           "calculator showing one setting at a time cannot pose.",
    vars_="""w : 10;
s : 10;
third_lo : s+2*w;
third_hi : third_lo+w-0.01;
third_f : 4;
modal_lo : 10;
modal_f : 6;
wide_modal_lo : 0;""",
    stem=r"""<p>Use the histogram explorer above, which starts at a column width of
{@w@} and a starting point of {@s@}.</p>""",
    gf=r"""<p>With a column width of {@w@} starting at {@s@}, the intervals are
10&ndash;19.99, 20&ndash;29.99, 30&ndash;39.99, and so on. The third interval is
therefore \${@third_lo@} to just under \${@third_lo+w@}, and it contains
{@third_f@} prices.</p>
<p>The modal interval is {@modal_lo@} to just under \({@modal_lo+w@}\), with
{@modal_f@} prices.</p>
<p>Now widen the columns to 20. The modal interval becomes \({@wide_modal_lo@}\) to
just under 20 &mdash; the <em>same data</em>, a different mode. That is the point:
a modal interval belongs to the display, not to the data, so any report of one has
to state the width and starting point that produced it.</p>""",
    note=r"w={@w@}, s={@s@}, modal={@modal_lo@}",
    boxes=[
        dict(prompt="What is the lower boundary of the third interval?",
             ta="third_lo",
             generic="<p>Intervals start at {@s@} and step up by {@w@}.</p>"),
        dict(prompt="What is the frequency of the third interval?", ta="third_f",
             generic="<p>Read the height of the third column.</p>"),
        dict(prompt="What is the lower boundary of the modal interval?",
             ta="modal_lo",
             generic="<p>The modal interval is the tallest column. The explorer "
                     "names it for you below the chart.</p>"),
        dict(prompt="Now drag the column width to 20. What is the lower boundary "
                    "of the modal interval then?", ta="wide_modal_lo",
             misc=[("modal_lo", "<p>That was the modal interval at width 10. "
                                "Widening the columns merges intervals, and here "
                                "it moves the mode &mdash; which is exactly what "
                                "this part is asking you to notice.</p>",
                    "unchanged")],
             generic="<p>Drag the width slider to 20 and read the modal interval "
                     "from the readout.</p>"),
    ],
))

A(counts_q(
    "ex2c-09-max-temperatures",
    "Exercise 2C Q9 - Maximum temperatures, using the histogram explorer",
    design="Replaces the printed 'construct with width 2, then redraw with width "
           "5'. Redrawing is now a drag, so the question can ask students to "
           "compare the two directly rather than build each in turn.",
    vars_="""w1 : 2;
second_lo : 2;
second_f : 1;
w2 : 5;
band20_f : 5;""",
    stem=r"""<p>Use the histogram explorer above for the maximum temperatures of 24
capital cities.</p>""",
    gf=r"""<p>At a column width of {@w1@} starting at 0, the intervals are
0&ndash;1.99, 2&ndash;3.99, and so on, so the second column starts at
{@second_lo@} and has a frequency of {@second_f@}.</p>
<p>At a column width of {@w2@}, the interval from 20 to just under 25 contains
{@band20_f@} cities.</p>
<p>Compare the two settings. At width 2 the display is ragged, with many columns of
height 0 or 1; at width 5 the shape is much clearer. Neither is wrong &mdash; the
narrow one shows detail and the wide one shows shape, and choosing between them is
a judgement about what you want the reader to see.</p>""",
    note=r"w1={@w1@}, w2={@w2@}",
    boxes=[
        dict(prompt="With a column width of {@w1@} starting at 0, at what value "
                    "does the second column start?", ta="second_lo",
             generic="<p>The first column starts at 0 and each is {@w1@} wide.</p>"),
        dict(prompt="What is the frequency of that second column?", ta="second_f",
             generic="<p>Read the height of the second column.</p>"),
        dict(prompt="Now drag the column width to {@w2@}. How many cities had "
                    "maximum temperatures from 20&deg;C to under 25&deg;C?",
             ta="band20_f",
             generic="<p>Set the width to {@w2@} and read the height of the column "
                     "starting at 20.</p>"),
    ],
))

A(counts_q(
    "ex2c-10-mistakes-table",
    "Exercise 2C Q10 - Frequency table and histogram for mistakes on a test",
    vars_="""tot : 30;
f1 : 5; f2 : 4; f3 : 5; f4 : 2; f5 : 3; f6 : 3; f8 : 3; f9 : 5;
resit : f5+f6+f8+f9;
pResit : float(round(1000*resit/tot)/10);
mode1 : 1;""",
    stem=r"""<p>The number of mistakes made on a test by each of {@tot@} students
gave these frequencies: 1 &rarr; {@f1@}, 2 &rarr; {@f2@}, 3 &rarr; {@f3@},
4 &rarr; {@f4@}, 5 &rarr; {@f5@}, 6 &rarr; {@f6@}, 8 &rarr; {@f8@},
9 &rarr; {@f9@}.</p>
<p>A student who makes five or more errors must re-sit the test.</p>""",
    gf=r"""<p>The frequencies add to {@tot@}. Two values tie for the highest
frequency here, so the distribution has more than one mode.</p>
\[ \text{re-sit} = {@f5@}+{@f6@}+{@f8@}+{@f9@} = {@resit@} \]
\[ \frac{ {@resit@} }{ {@tot@} }\times 100 = {@pResit@}\% \]""",
    note=r"resit={@resit@}",
    boxes=[
        dict(prompt="How many students would be required to re-sit?", ta="resit",
             generic="<p>Add the frequencies for 5 mistakes and above.</p>"),
        dict(prompt="What percentage of students would be required to re-sit? "
                    "(one decimal place)", ta="pResit", suffix=" %", tol="0.05",
             generic="<p>Divide by {@tot@} and multiply by 100.</p>"),
    ],
))

A(counts_q(
    "ex2c-11-waiting-times",
    "Exercise 2C Q11 - Grouping hospital waiting times",
    design="The data spans 2 to 125 minutes, so the choice of interval width is "
           "the real work: too narrow and there are dozens of intervals, too wide "
           "and there are three. The question makes that judgement explicit.",
    vars_="""tot : 30;
dmin : 2; dmax : 125;
w : 20;
nint : ceiling((dmax-0)/w);
first_f : 12;""",
    stem=r"""<p>The waiting times, in minutes, for {@tot@} people at a hospital
emergency department range from {@dmin@} to {@dmax@} minutes. You are choosing
grouping intervals starting at 0.</p>""",
    gf=r"""<p>The guideline is 5 to 15 intervals. With a width of {@w@} minutes
starting at 0, covering up to {@dmax@} takes</p>
\[ \left\lceil \frac{ {@dmax@} }{ {@w@} } \right\rceil = {@nint@} \text{ intervals} \]
<p>which sits comfortably inside the guideline. A width of 5 would need 25
intervals &mdash; too many to read &mdash; and a width of 50 only 3, which would
hide the shape entirely.</p>""",
    note=r"w={@w@}, {@nint@} intervals",
    boxes=[
        dict(prompt="Using intervals of width {@w@} minutes starting at 0, how "
                    "many intervals are needed?", ta="nint",
             generic="<p>Divide the largest value by the interval width and round "
                     "up.</p>"),
        dict(prompt="How many intervals would a width of 5 minutes need?",
             ta="ev(ceiling(dmax/5),simp)",
             generic="<p>Divide {@dmax@} by 5 and round up. Compare that with the "
                     "guideline of 5 to 15 intervals.</p>"),
    ],
))
