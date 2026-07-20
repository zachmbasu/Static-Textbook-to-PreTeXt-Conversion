"""Chapter 2, sections 2D (dot plots, stem plots, shape) and 2E (centre).

Display-construction tasks ("draw a dot plot / stem plot") become the numbers
that fix the display -- counts at a value, the stem/leaf split, the median read
from the finished plot -- since a STACK input cannot accept a drawing. Shape
judgements become choice questions. All summary statistics are computed from the
data lists by Maxima via q2help.stats_block, never transcribed by hand.
"""

from stackgen import Q, num, mcq, chain, PRT, Node
from qhelp import nq
from q2_c import counts_q
from q2help import stats_block, mixed_q, r1, r2
from q_review import mc

EX2_DE = []
A = EX2_DE.append

SHAPE_OPTS = ('opts : [[1, is(equal(ta1,1)), "approximately symmetric"], '
              '[2, is(equal(ta1,2)), "positively skewed"], '
              '[3, is(equal(ta1,3)), "negatively skewed"]];')

# ================================================================== 2D ======

A(counts_q(
    "nt2-14-pages-dotplot",
    "Now try this 14 - Reading off a dot plot you have constructed",
    design="The task is to construct a dot plot; the marking checks the numbers "
           "that fix it: the count of dots at a value, the tallest stack, and "
           "the span of the number line.",
    vars_=stats_block([2, 3, 2, 5, 5, 6, 7, 3, 4, 4, 5, 9]) + """
n5 : length(sublist(lst, lambda([v], is(v=5))));""",
    stem=r"""<p>The number of pages written for an assignment by each of 12 students
was: 2, 3, 2, 5, 5, 6, 7, 3, 4, 4, 5, 9. Construct a dot plot of these data, then
answer the following about your plot.</p>""",
    gf=r"""<p>The number line must span the smallest value ({@srt[1]@}) to the
largest ({@srt[n]@}), and each repeated value stacks its dots vertically with even
spacing. The tallest stack sits at 5, which occurs {@n5@} times.</p>""",
    note=r"dotplot pages, mode 5",
    boxes=[
        dict(prompt="At what value does the number line need to start?",
             ta="srt[1]", generic="<p>The smallest data value.</p>"),
        dict(prompt="How many dots are stacked above 5?", ta="n5",
             generic="<p>Count the 5s in the data.</p>"),
        dict(prompt="What is the largest value your plot must reach?", ta="srt[n]",
             generic="<p>The largest data value.</p>"),
    ],
))

A(counts_q(
    "nt2-15-pumpkins-stemplot",
    "Now try this 15 - The stem-and-leaf split",
    design="Weights with one decimal place, so the stem is the units digit and "
           "the leaf the tenths digit -- the split students most often get wrong. "
           "The median is then read from the ordered plot.",
    vars_=stats_block([1.9, 4.2, 2.4, 3.0, 2.9, 3.4, 4.4, 3.3, 4.1, 6.0, 5.5,
                       2.5, 2.8, 3.8, 3.7, 2.8, 4.5, 2.0, 6.8, 7.0, 4.3, 4.5]),
    stem=r"""<p>The weights (kg) of 22 pumpkins were recorded to one decimal place,
ranging from 1.9 kg to 7.0 kg. You are constructing an ordered stem plot with a key
of 1 | 9 = 1.9 kg.</p>""",
    gf=r"""<p>With the key 1 | 9 = 1.9 kg, the stem is the whole-number part and the
leaf is the tenths digit. So 4.5 kg is written as stem 4, leaf 5. The stems must run
from 1 to 7 without gaps. Reading the ordered plot, the median of the {@n@} weights
is the average of the {@n/2@}th and {@n/2+1@}th values, {@med@} kg.</p>""",
    note=r"stem plot pumpkins, med {@med@}",
    boxes=[
        dict(prompt="For the weight 4.5 kg, what is the stem?", ta="4",
             generic="<p>The key 1|9 = 1.9 shows the stem is the units digit.</p>"),
        dict(prompt="and what is the leaf?", ta="5",
             generic="<p>The leaf is the final (tenths) digit.</p>"),
        dict(prompt="What is the median weight, in kg?", ta="med", tol="0.05",
             generic="<p>With the leaves ordered, count in to the middle pair.</p>"),
    ],
))

A(mc(
    "ex2d-01-histogram-shape",
    "Exercise 2D Q1 - Describing the shape of a histogram",
    design="One of three column-height patterns is drawn at random; each is a "
           "clean instance of one shape. The distractor feedback names the tail "
           "direction, the standard confusion.",
    vars="""shape : rand(3)+1;
ta1 : shape;
h1 : [1,4,9,7,5,4,3,2,2,1];      /* positively skewed  */
h2 : [1,2,2,3,4,5,7,9,4,1];      /* negatively skewed  */
h3 : [1,2,4,7,9,7,4,2,1,0];      /* symmetric          */
shown : if is(equal(shape,2)) then h1 elseif is(equal(shape,3)) then h2 else h3;
""" + SHAPE_OPTS,
    text=r"""<p>A histogram has columns of heights {#shown#} reading from left to
right along the scale. Which best describes the shape of this distribution?</p>""",
    gf=r"""<p>Sketch or imagine the columns. A distribution is positively skewed when
the long tail points toward the <em>larger</em> values (right), negatively skewed
when the long tail points toward the <em>smaller</em> values (left), and
approximately symmetric when it is close to a mirror image about its middle.</p>""",
    note=r"shape {@ta1@}",
    feedback=[],
))

A(mc(
    "ex2d-02-centre-spread",
    "Exercise 2D Q2 - Do two distributions differ in centre or spread?",
    design="Randomly presents one of the three printed cases: same shape shifted "
           "(centre), same centre wider (spread), or both.",
    vars="""case : rand(3)+1;
ta1 : case;
descr : if is(equal(case,1))
  then "Histogram Q has the same shape and width as histogram P but sits several units further right along the scale."
  elseif is(equal(case,2))
  then "Histogram Q is centred at the same place as histogram P but its columns extend over a much wider stretch of the scale."
  else "Histogram Q sits further right than histogram P and its columns also extend over a wider stretch of the scale.";
opts : [[1, is(equal(ta1,1)), "they differ in centre only"],
        [2, is(equal(ta1,2)), "they differ in spread only"],
        [3, is(equal(ta1,3)), "they differ in both centre and spread"],
        [4, false, "they differ in neither"]];""",
    text=r"""<p>Two histograms, P and Q, are drawn on the same scale.
{#descr#} Which statement is correct?</p>""",
    gf=r"""<p>Centre asks <em>where</em> the bulk of the data sits along the scale;
spread asks how widely the data extends. A sideways shift with no change of width is
a difference in centre; a widening with no shift is a difference in spread.</p>""",
    note=r"case {@ta1@}",
    feedback=[],
))

A(counts_q(
    "ex2d-03-children-dotplot",
    "Exercise 2D Q3 - Dot plot of children per family",
    vars_=stats_block([0, 7, 2, 2, 2, 4, 1, 3, 3, 2, 2, 2, 0, 0, 1]) + """
mode1 : 2;
nmode : length(sublist(lst, lambda([v], is(v=2))));""",
    stem=r"""<p>The number of children in each of 15 families is: 0, 7, 2, 2, 2, 4,
1, 3, 3, 2, 2, 2, 0, 0, 1. Construct a dot plot of these data.</p>""",
    gf=r"""<p>The tallest stack of dots is at 2, which occurs {@nmode@} times, so the
mode of this distribution is 2 children.</p>""",
    note=r"mode {@mode1@}",
    boxes=[
        dict(prompt="What is the mode of this distribution?", ta="mode1",
             generic="<p>The mode is the value with the tallest stack of dots.</p>"),
        dict(prompt="How many dots does its stack contain?", ta="nmode",
             generic="<p>Count the 2s in the data.</p>"),
    ],
))

A(counts_q(
    "ex2d-04-supermarket-dotplot",
    "Exercise 2D Q4 - Dot plot of supermarket visits",
    vars_=stats_block([0, 1, 1, 0, 0, 6, 0, 1, 2, 2, 3, 4, 0, 0, 1, 1, 2, 3, 2, 0]) + """
nzero : length(sublist(lst, lambda([v], is(v=0))));""",
    stem=r"""<p>Twenty people reported how many times they shopped at a particular
supermarket last week: 0, 1, 1, 0, 0, 6, 0, 1, 2, 2, 3, 4, 0, 0, 1, 1, 2, 3, 2, 0.
Construct a dot plot of this data.</p>""",
    gf=r"""<p>People who did not shop there at all are the zeros: there are
{@nzero@} of them, the tallest stack on the plot.</p>""",
    note=r"zeros {@nzero@}",
    boxes=[
        dict(prompt="How many people did not shop at the supermarket last week?",
             ta="nzero", generic="<p>Count the stack of dots above 0.</p>"),
    ],
))

A(mc(
    "ex2d-05-dotplot-shape",
    "Exercise 2D Q5 - Describing the shape of a dot plot",
    vars="""shape : rand(3)+1;
ta1 : shape;
descr : if is(equal(shape,2))
  then "most dots pile up at the low end of the line, with a few trailing away toward the high end"
  elseif is(equal(shape,3))
  then "most dots pile up at the high end of the line, with a few trailing away toward the low end"
  else "the dots form a roughly mirror-image mound about the middle of the line";
""" + SHAPE_OPTS,
    text=r"""<p>On a dot plot, {#descr#}. Which best describes the shape of this
distribution?</p>""",
    gf=r"""<p>Shape reads the same way on a dot plot as on a histogram: the
direction of the long, thin tail names the skew, and skew is toward the
<em>large</em> values when the tail points right.</p>""",
    note=r"shape {@ta1@}",
    feedback=[],
))

A(counts_q(
    "ex2d-06-football-ages",
    "Exercise 2D Q6 - Dot plot of a football team's ages",
    vars_=stats_block([22, 20, 20, 21, 21, 22, 24, 25, 25, 24, 26,
                       22, 19, 28, 24, 25, 30, 21, 27, 24, 25, 26]) + """
under25 : length(sublist(lst, lambda([v], v < 25)));
punder : float(round(1000*under25/n)/10);""",
    stem=r"""<p>The ages of the members of a football team are: 22, 20, 20, 21, 21,
22, 24, 25, 25, 24, 26, 22, 19, 28, 24, 25, 30, 21, 27, 24, 25, 26. Construct a dot
plot of the ages.</p>""",
    gf=r"""<p>Counting the stacks below 25: there are {@under25@} players younger
than 25 out of {@n@}, which is</p>
\[ \frac{ {@under25@} }{ {@n@} } \times 100 = {@punder@}\% \]""",
    note=r"under25 {@under25@}",
    boxes=[
        dict(prompt="How many players are in the team?", ta="n",
             generic="<p>Count every dot.</p>"),
        dict(prompt="How many players are younger than 25?", ta="under25",
             generic="<p>Add the stacks at 19 up to 24.</p>"),
        dict(prompt="What percentage of players are younger than 25? "
                    "(one decimal place)", ta="punder", suffix=" %", tol="0.05",
             generic="<p>Divide by the team size and multiply by 100.</p>"),
    ],
))

A(counts_q(
    "ex2d-07-cafe-queue",
    "Exercise 2D Q7 - Queue length through the lunch hour",
    design="The data is a time series read as counts; the assessed reading is the "
           "time of peak demand and the total span of observations.",
    vars_="""counts : [0,2,4,4,7,8,6,5,0,1,2,1,1];
peak : 8;
npts : length(counts);""",
    stem=r"""<p>Amanda counted the people waiting in the queue at her cafe every
5 minutes from 12:00 noon to 1:00 p.m. The counts, in time order, were
0, 2, 4, 4, 7, 8, 6, 5, 0, 1, 2, 1, 1. Construct a dot plot of the queue
lengths.</p>""",
    gf=r"""<p>The counts rise to a maximum of {@peak@} people at the sixth
observation &mdash; 12:25 p.m. &mdash; and fall away afterwards, so peak demand is
around 12:25.</p>""",
    note=r"peak {@peak@}",
    boxes=[
        dict(prompt="What is the largest number of people observed in the queue?",
             ta="peak", generic="<p>The largest count in the list.</p>"),
        dict(prompt="How many minutes after noon was that count taken?", ta="25",
             generic="<p>The counts are 5 minutes apart, starting at 0.</p>"),
    ],
))

A(counts_q(
    "ex2d-08-english-marks-stem",
    "Exercise 2D Q8 - Stem plot of English examination marks",
    vars_=stats_block([92, 65, 35, 89, 79, 32, 38, 46, 26, 43, 83, 79,
                       50, 28, 84, 97, 69, 39, 93, 75, 58, 49, 44, 59,
                       78, 64, 23, 17, 35, 94, 83, 23, 66, 46, 61, 52]) + """
ge50 : length(sublist(lst, lambda([v], v >= 50)));
pge50 : float(round(1000*ge50/n)/10);""",
    stem=r"""<p>The marks obtained by {@n@} students on an English examination are to
be displayed in an ordered stem plot (stems 1 to 9).</p>""",
    gf=r"""<p>{@ge50@} of the {@n@} marks are 50 or more:</p>
\[ \frac{ {@ge50@} }{ {@n@} } \times 100 = {@pge50@}\% \]
<p>The lowest mark is the first leaf on the smallest stem, {@srt[1]@}.</p>""",
    note=r"ge50 {@ge50@}, min {@srt[1]@}",
    boxes=[
        dict(prompt="What percentage of students obtained a mark of 50 or more? "
                    "(one decimal place)", ta="pge50", suffix=" %", tol="0.05",
             generic="<p>Count the leaves on stems 5 and above, then divide by "
                     "{@n@}.</p>"),
        dict(prompt="What was the lowest mark?", ta="srt[1]",
             generic="<p>The first leaf on the smallest stem.</p>"),
    ],
))

A(mc(
    "ex2d-09-stem-shape",
    "Exercise 2D Q9 - Describing the shape of a stem plot",
    vars="""shape : rand(3)+1;
ta1 : shape;
descr : if is(equal(shape,2))
  then "the rows of leaves are longest on the small stems and dwindle steadily toward the large stems"
  elseif is(equal(shape,3))
  then "the rows of leaves are longest on the large stems and dwindle steadily toward the small stems"
  else "the rows of leaves build to a maximum on the middle stems and fall away evenly on both sides";
""" + SHAPE_OPTS,
    text=r"""<p>In an ordered stem plot, {#descr#}. Turned on its side, which shape
does this distribution show?</p>""",
    gf=r"""<p>Rotate a stem plot 90&deg; anticlockwise and it becomes a histogram:
long rows of leaves are tall columns. The tail direction then names the skew exactly
as for a histogram.</p>""",
    note=r"shape {@ta1@}",
    feedback=[],
))

A(counts_q(
    "ex2d-10-meeting-ages-stem",
    "Exercise 2D Q10 - Reading a stem plot of ages",
    vars_=stats_block([2, 7, 21, 24, 25, 25, 27, 28, 29, 30, 33, 34, 34, 35, 37,
                       38, 39, 40, 41, 42, 42, 43, 43, 44, 45, 47, 48, 48, 48,
                       52, 54, 55, 56, 57, 59, 63, 63, 63, 68, 70]) + """
under43 : length(sublist(lst, lambda([v], v < 43)));""",
    stem=r"""<p>A stem plot shows the ages, in years, of all the people attending a
meeting (key: 1 | 2 means 12 years). The stems run from 0 to 7 and the leaves, in
order, record the ages listed in the data set of this question.</p>""",
    gf=r"""<p>Counting every leaf gives {@n@} people. Counting the leaves for ages
below 43 &mdash; all of stems 0 to 3, plus the 40, 41, 42, 42 on stem 4 &mdash;
gives {@under43@}.</p>""",
    note=r"n {@n@}, under43 {@under43@}",
    boxes=[
        dict(prompt="How many people attended the meeting?", ta="n",
             generic="<p>Count every leaf in the plot.</p>"),
        dict(prompt="How many of these people were less than 43 years old?",
             ta="under43",
             generic="<p>Count leaves up to and including 42.</p>"),
    ],
))

A(counts_q(
    "ex2d-11-battery-stem",
    "Exercise 2D Q11 - Stem plot of battery lifetimes",
    vars_=stats_block([26, 40, 30, 24, 27, 31, 21, 27, 20, 30, 33, 22,
                       4, 26, 17, 19, 46, 34, 37, 28, 25, 31, 41, 33]) + """
over30 : length(sublist(lst, lambda([v], v > 30)));""",
    stem=r"""<p>An investigator recorded how long each of {@n@} similar batteries
lasted in a toy. Her results, in hours, were: 26, 40, 30, 24, 27, 31, 21, 27, 20,
30, 33, 22, 4, 26, 17, 19, 46, 34, 37, 28, 25, 31, 41, 33. Make a stem plot of
these times.</p>""",
    gf=r"""<p>Batteries lasting <em>more than</em> 30 hours are the leaves above 30:
31, 31, 33, 33, 34, 37, 40, 41, 46 &mdash; {@over30@} of them. The values equal to
30 do not count.</p>""",
    note=r"over30 {@over30@}",
    boxes=[
        dict(prompt="How many of the batteries lasted for more than 30 hours?",
             ta="over30",
             misc=[("ev(over30+2,simp)",
                    "<p>You have included the batteries that lasted exactly 30 "
                    "hours. <em>More than</em> 30 excludes them.</p>", "inclusive")],
             generic="<p>Count values strictly greater than 30.</p>"),
    ],
))

A(counts_q(
    "ex2d-12-homework-stem",
    "Exercise 2D Q12 - Stem plot of homework times",
    vars_=stats_block([10, 27, 46, 63, 20, 33, 15, 21, 16, 14, 15,
                       39, 70, 19, 37, 56, 20, 28, 23, 0, 29, 10]) + """
over60 : length(sublist(lst, lambda([v], v > 60)));
le20 : length(sublist(lst, lambda([v], v <= 20)));""",
    stem=r"""<p>The time (in minutes) that a class of {@n@} students spent on
homework one night was: 10, 27, 46, 63, 20, 33, 15, 21, 16, 14, 15, 39, 70, 19, 37,
56, 20, 28, 23, 0, 29, 10. Make a stem plot of these times. The long tail toward
the large values makes the distribution positively skewed.</p>""",
    gf=r"""<p>More than 60 minutes: the leaves 63 and 70, so {@over60@} students.
At most 20 minutes: {@le20@} students.</p>""",
    note=r"over60 {@over60@}",
    boxes=[
        dict(prompt="How many students spent more than 60 minutes on homework?",
             ta="over60", generic="<p>Count values above 60.</p>"),
        dict(prompt="How many spent 20 minutes or less?", ta="le20",
             generic="<p>Count values up to and including 20.</p>"),
    ],
))

A(mc(
    "ex2d-13-shoe-prices-shape",
    "Exercise 2D Q13 - Shape of a price distribution",
    vars="""ta1 : 2;
""" + SHAPE_OPTS,
    text=r"""<p>The prices of 19 pairs of shoes at a discount outlet cluster between
\$25 and \$95, with a single much higher price of \$149. A stem plot of the data has
its leaves bunched on the low stems and a lone leaf far up the scale. Which best
describes the shape?</p>""",
    gf=r"""<p>The bulk of the prices sit at the low end and the tail &mdash; here a
single expensive pair &mdash; stretches toward the large values, so the distribution
is positively skewed. Price data very often looks like this: most items moderate, a
few expensive ones pulling the tail right.</p>""",
    note=r"pos skew",
    feedback=[],
))

A(mc(
    "ex2d-14-temps-compare",
    "Exercise 2D Q14 - Comparing minimum and maximum temperature distributions",
    vars="""ta1 : 1;
opts : [[1, true, "the centres differ but the spreads are similar"],
        [2, false, "the spreads differ but the centres are similar"],
        [3, false, "both centre and spread are very different"],
        [4, false, "neither centre nor spread differs"]];""",
    text=r"""<p>Over the same two weeks, a town's minimum daily temperatures ranged
from 1&deg;C to 7&deg;C, mostly sitting around 2&ndash;4&deg;C, while its maximum
daily temperatures ranged from 12&deg;C to 17&deg;C, mostly sitting around
13&ndash;15&deg;C. Dot plots of the two data sets on the same scale would show
that:</p>""",
    gf=r"""<p>Both distributions span about 5&ndash;6 degrees, so their spreads are
similar; but the maxima sit roughly 11 degrees higher on the scale than the minima,
so the centres are very different. Comparing distributions always means commenting
on <em>both</em> centre and spread.</p>""",
    note=r"centres differ",
    feedback=[],
))

A(mc(
    "ex2d-15-body-fat-shift",
    "Exercise 2D Q15 - The effect of subtracting a constant from every value",
    vars="""ta1 : 1;
opts : [[1, true, "the centre moves down by 2 but the spread is unchanged"],
        [2, false, "both the centre and the spread decrease by 2"],
        [3, false, "the spread decreases by 2 but the centre is unchanged"],
        [4, false, "nothing changes"]];""",
    text=r"""<p>A researcher measured percentage body fat for 30 adult males, then
discovered a calibration error which is fixed by subtracting 2 from every data
value. Compared with the original stem plot, the corrected distribution has:</p>""",
    gf=r"""<p>Subtracting the same amount from every value slides the whole
distribution 2 units down the scale: the centre falls by exactly 2. But the
<em>gaps between</em> values are untouched, so every measure of spread (range, IQR,
standard deviation) is unchanged. Shifting moves a distribution; it does not
stretch it.</p>""",
    note=r"shift not stretch",
    feedback=[],
))

A(mc(
    "ex2d-16-predict-shape",
    "Exercise 2D Q16 - Predicting the shape of a distribution",
    design="One of the three printed variables is drawn at random; each has a "
           "defensible expected shape for the stated reason.",
    vars="""var0 : rand(3)+1;
ta1 : if is(equal(var0,1)) then 1 elseif is(equal(var0,2)) then 2 else 3;
descr : if is(equal(var0,1))
  then "the height, in cm, of 16-year-old boys"
  elseif is(equal(var0,2))
  then "the purchase price, in dollars, of houses in a large city"
  else "the gestation period, in weeks, of human babies";
""" + SHAPE_OPTS,
    text=r"""<p>Predict the shape of the data distribution of the following
variable: {#descr#}.</p>""",
    gf=r"""<p>Heights of a single age group bunch around a typical value with equal
tails, so approximately symmetric. House prices have no ceiling: most are moderate
but a small number of very expensive houses stretch the tail to the right, so
positively skewed. Gestation periods bunch near full term with the exceptions
being <em>early</em> births, so the tail points left: negatively skewed.</p>""",
    note=r"variable {@ta1@}",
    feedback=[],
))

# ================================================================== 2E ======

A(counts_q(
    "nt2-18-median-dotplots",
    "Now try this 18 - Medians from dot plots",
    design="Two dot plots, one with an odd and one with an even count, so both "
           "median rules are exercised. Frequencies are randomised lightly; the "
           "answers are computed from the expanded lists.",
    vars_="""f1 : [2, 3, 5, 4, 2, 1, 2];       /* values 3..9  */
f2 : [3, 3, 5, 5, 4, 3, 1];       /* values 1..7  */
mk(fr, st) := apply(append, makelist(makelist(st+i-1, j, 1, fr[i]), i, 1, length(fr)));
""" + stats_block("mk(f1, 3)", "a_") + "\n" + stats_block("mk(f2, 1)", "b_"),
    stem=r"""<p><strong>1</strong>&nbsp; A dot plot over the values 3 to 9 has stacks
of {#f1#} dots respectively ({@a_n@} dots in all).</p>
<p><strong>2</strong>&nbsp; A second dot plot over the values 1 to 7 has stacks of
{#f2#} dots respectively ({@b_n@} dots in all).</p>""",
    gf=r"""<p>Count the dots first. Plot 1 has {@a_n@} values, an odd number, so the
median is the \(({@a_n@}+1)/2\)th value in order: {@a_med@}. Plot 2 has {@b_n@}
values, an even number, so the median is the average of the \({@b_n@}/2\)th and the
next value: {@b_med@}.</p>""",
    note=r"med1 {@a_med@}, med2 {@b_med@}",
    boxes=[
        dict(prompt="Median of the first dot plot:", ta="a_med", tol="0.05",
             generic="<p>Count in from the left, dot by dot, to the middle "
                     "position.</p>"),
        dict(prompt="Median of the second dot plot:", ta="b_med", tol="0.05",
             generic="<p>With an even count, average the two middle values.</p>"),
    ],
))

A(counts_q(
    "ex2e-01-sum-mean",
    "Exercise 2E Q1 - Sum and mean of a data set",
    vars_=stats_block([1, 2, 1, 0, 2, 3, 1, 2, 6, 7]) + """
tot : apply("+", lst);""",
    stem=r"""<p>For the data set 1, 2, 1, 0, 2, 3, 1, 2, 6, 7:</p>""",
    gf=r"""\[ \sum x = {@tot@}, \qquad \bar{x} = \frac{ {@tot@} }{ {@n@} } = {@mn@} \]""",
    note=r"sum {@tot@}, mean {@mn@}",
    boxes=[
        dict(prompt="Find the sum of the data values.", ta="tot",
             generic="<p>Add all ten values.</p>"),
        dict(prompt="Hence find the mean of the data set.", ta="mn", tol="0.05",
             generic="<p>Divide the sum by the number of values.</p>"),
    ],
))

A(counts_q(
    "ex2e-02-order-median",
    "Exercise 2E Q2 - Ordering data and finding the median",
    vars_=stats_block([21, 12, 35, 53, 32, 63, 11, 19, 62, 17, 24, 34, 95]),
    stem=r"""<p>For the data set 21, 12, 35, 53, 32, 63, 11, 19, 62, 17, 24, 34,
95: order the data from smallest to largest, and hence find the median.</p>""",
    gf=r"""<p>With {@n@} values (odd), the median is the
\(\frac{ {@n@}+1 }{2}\)th value of the ordered list, which is {@med@}.</p>""",
    note=r"median {@med@}",
    boxes=[
        dict(prompt="In the ordered list, at which position does the median sit?",
             ta="ev((n+1)/2,simp)",
             generic="<p>For odd \\(n\\), the median is the \\((n+1)/2\\)th "
                     "value.</p>"),
        dict(prompt="What is the median?", ta="med", tol="0.05",
             generic="<p>Order the values first, then count in.</p>"),
    ],
))

A(nq(
    "ex2e-03-mean-mental",
    "Exercise 2E Q3 - Finding a mean without a calculator",
    design="Randomised: five values built from a nice mean, so the arithmetic "
           "stays mental as the printed exercise intends.",
    vars="""m0 : 2+rand(18);
d1 : 1+rand(4); d2 : 1+rand(4);
lst : [m0-d1, m0-d2, m0, m0+d2, m0+d1];
tot : apply("+", lst);
ta1 : float(m0);
w_med : float(m0);""",
    text=r"""<p>Find, without using a calculator, the mean of the data set
{#lst#}.</p>""",
    gf=r"""\[ \bar{x} = \frac{ {@tot@} }{ 5 } = {@ta1@} \]
<p>Balanced deviations either side of a central value cancel, which is why this
mean can be seen at a glance.</p>""",
    note=r"mean {@ta1@}",
    tol="0.05",
    misc=[],
    generic="<p>Add the five values and divide by 5.</p>",
))

A(nq(
    "ex2e-04-median-ordered",
    "Exercise 2E Q4 - Finding the median of an ordered data set",
    design="Randomised length (odd or even) so both median rules appear across "
           "variants; values are generated already ordered.",
    vars="""n0 : 8+rand(5);                  /* 8..12 values */
step : 1+rand(3);
lst : makelist(3+step*i+rand(2), i, 1, n0);
lst : sort(lst);
n : length(lst);
med : (lst[ceiling(n/2)]+lst[floor(n/2)+1])/2;
ta1 : float(med);""",
    text=r"""<p>Find, without using a calculator, the median of the ordered data set
{#lst#}.</p>""",
    gf=r"""<p>There are {@n@} values. For odd \(n\) the median is the middle value;
for even \(n\) it is the average of the two middle values. Here the median is
{@ta1@}.</p>""",
    note=r"median {@ta1@}",
    tol="0.05",
    misc=[],
    generic="<p>Count in to the middle of the ordered list; average the middle "
            "pair if the count is even.</p>",
))

A(counts_q(
    "ex2e-05-median-stems",
    "Exercise 2E Q5 - Medians from stem plots",
    vars_=stats_block([48, 49, 49, 50, 52, 57, 57, 58, 59, 59, 60, 67], "a_")
          + "\n" + stats_block([4, 17, 19, 20, 21, 22, 24, 25, 26, 26, 27, 27,
                                28, 30, 30, 31, 31, 33, 33, 34, 37, 40, 41, 46],
                               "b_"),
    stem=r"""<p>Two ordered stem plots are given: monthly rainfall (mm), with
{@a_n@} leaves, and battery time (hours), with {@b_n@} leaves. Without using a
calculator, find the median of each.</p>""",
    gf=r"""<p>Rainfall: {@a_n@} values, so the median is the average of the middle
pair, {@a_med@} mm. Battery time: {@b_n@} values, median {@b_med@} hours. On an
ordered stem plot you can find the middle by counting leaves in from either
end.</p>""",
    note=r"med {@a_med@}, {@b_med@}",
    boxes=[
        dict(prompt="Median monthly rainfall (mm):", ta="a_med", tol="0.05",
             generic="<p>Count the leaves in to the middle pair.</p>"),
        dict(prompt="Median battery time (hours):", ta="b_med", tol="0.05",
             generic="<p>Count the leaves in to the middle pair.</p>"),
    ],
))

A(mixed_q(
    "ex2e-06-suburb-areas",
    "Exercise 2E Q6 - Mean or median for suburb areas?",
    vars_=stats_block([3.6, 2.1, 4.2, 2.3, 3.4, 40.3, 11.3, 19.4, 28.4,
                       27.6, 7.4, 3.2, 9.0]) + """
mn1 : float(round(100*mn)/100);
tachoice : 2;
opts : [[1, false, "the mean"], [2, true, "the median"]];""",
    stem=r"""<p>The areas, in hectares, of the {@n@} suburbs of a city are: 3.6,
2.1, 4.2, 2.3, 3.4, 40.3, 11.3, 19.4, 28.4, 27.6, 7.4, 3.2, 9.0.</p>""",
    gf=r"""\[ \bar{x} = {@mn1@} \text{ ha}, \qquad M = {@med@} \text{ ha} \]
<p>The mean is dragged well above the median by the few very large suburbs
&mdash; the distribution is positively skewed &mdash; so the median is the better
description of a typical suburb.</p>""",
    note=r"mean {@mn1@}, med {@med@}",
    boxes=[
        dict(prompt="Find the mean area (two decimal places).", ta="mn1",
             suffix=" ha", tol="0.02",
             generic="<p>Add the areas and divide by {@n@}.</p>"),
        dict(prompt="Find the median area.", ta="med", suffix=" ha", tol="0.05",
             generic="<p>Order the values and take the middle one.</p>"),
        dict(prompt="Which is the better measure of centre for this data set?",
             kind="mc", ta="tachoice", opts="opts", wrong="1",
             generic="<p>Look at how the few very large values act on each "
                     "measure.</p>"),
    ],
))

A(counts_q(
    "ex2e-07-mean-stems",
    "Exercise 2E Q7 - Means of the stem-plot data sets",
    vars_=stats_block([48, 49, 49, 50, 52, 57, 57, 58, 59, 59, 60, 67], "a_")
          + "\n" + stats_block([4, 17, 19, 20, 21, 22, 24, 25, 26, 26, 27, 27,
                                28, 30, 30, 31, 31, 33, 33, 34, 37, 40, 41, 46],
                               "b_") + """
a_m1 : float(round(10*a_mn)/10);
b_m1 : float(round(10*b_mn)/10);""",
    stem=r"""<p>Find the mean of each of the two data sets displayed in the stem
plots of the previous question (rainfall, and battery time), correct to
<strong>one decimal place</strong>.</p>""",
    gf=r"""\[ \bar{x}_{\text{rain}} = {@a_m1@} \text{ mm}, \qquad
   \bar{x}_{\text{battery}} = {@b_m1@} \text{ hours} \]""",
    note=r"means {@a_m1@}, {@b_m1@}",
    boxes=[
        dict(prompt="Mean monthly rainfall (mm):", ta="a_m1", tol="0.05",
             generic="<p>Total the values, divide by {@a_n@}.</p>"),
        dict(prompt="Mean battery time (hours):", ta="b_m1", tol="0.05",
             generic="<p>Total the values, divide by {@b_n@}.</p>"),
    ],
))

A(mixed_q(
    "ex2e-08-apartment-prices",
    "Exercise 2E Q8 - Mean or median for apartment prices?",
    vars_=stats_block([387500, 329500, 293400, 600000, 318000, 368000, 750000,
                       333500, 335500, 340000, 386000, 340000, 404000, 322000]) + """
mn1 : float(round(mn));
tachoice : 2;
opts : [[1, false, "the mean"], [2, true, "the median"]];""",
    stem=r"""<p>The prices, in dollars, of the {@n@} apartments sold in a suburb in
one month are listed in this question's data set (from \$293&#8201;400 up to
\$750&#8201;000).</p>""",
    gf=r"""\[ \bar{x} = \${@mn1@}, \qquad M = \${@med@} \]
<p>The two very expensive sales pull the mean above the median, so the median is
the better summary of a typical price &mdash; which is why house-price reporting
quotes medians.</p>""",
    note=r"mean {@mn1@}",
    boxes=[
        dict(prompt="Find the mean price (nearest dollar).", ta="mn1",
             prefix="$ ", tol="1",
             generic="<p>Total the prices and divide by {@n@}.</p>"),
        dict(prompt="Find the median price.", ta="med", prefix="$ ", tol="1",
             generic="<p>Order the prices and average the middle pair.</p>"),
        dict(prompt="Which is the better measure of centre here?",
             kind="mc", ta="tachoice", opts="opts", wrong="1",
             generic="<p>Consider the effect of the two most expensive "
                     "apartments.</p>"),
    ],
))

A(counts_q(
    "ex2e-09-dotplot-mean-median",
    "Exercise 2E Q9 - Mean and median from a dot plot",
    vars_="""f0 : [1, 1, 0, 2, 3, 5, 4, 2, 1, 1];   /* values 12..21 */
mk(fr, st) := apply(append, makelist(makelist(st+i-1, j, 1, fr[i]), i, 1, length(fr)));
""" + stats_block("mk(f0, 12)") + """
mn1 : float(round(10*mn)/10);""",
    stem=r"""<p>A dot plot over the values 12 to 21 has stacks of {#f0#} dots
respectively ({@n@} data values in all). Find the mean and the median of the data
set displayed.</p>""",
    gf=r"""\[ \bar{x} = {@mn1@}, \qquad M = {@med@} \]""",
    note=r"mean {@mn1@}, med {@med@}",
    boxes=[
        dict(prompt="Mean (one decimal place):", ta="mn1", tol="0.05",
             generic="<p>Each stack contributes its value times its count.</p>"),
        dict(prompt="Median:", ta="med", tol="0.05",
             generic="<p>Count dots in from the left to the middle position.</p>"),
    ],
))

A(nq(
    "ex2e-10-added-value",
    "Exercise 2E Q10 - Finding the value added to a data set",
    design="Randomised: old mean, new mean and n are chosen so the added value is "
           "a clean one-decimal number. The classic error -- averaging the two "
           "means -- is diagnosed.",
    vars="""n0 : 6+rand(7);
oldm : (150+rand(200))/10;
addv : (150+rand(350))/10;
newm : float(round(10*(n0*oldm+addv)/(n0+1))/10);
addv : float((n0+1)*newm - n0*oldm);       /* re-derive so it is exact */
ta1 : addv;
w_avg : float((oldm+newm)/2);""",
    text=r"""<p>The mean of a data set with {@n0@} values is {@oldm@}. When another
data value is added, the mean becomes {@newm@}. What data value was added?</p>""",
    gf=r"""<p>Means hide totals. Before: the {@n0@} values total
\({@n0@}\times{@oldm@} = {@n0*oldm@}\). After: the {@n0+1@} values total
\({@n0+1@}\times{@newm@} = {@(n0+1)*newm@}\). The added value is the
difference:</p>
\[ {@(n0+1)*newm@} - {@n0*oldm@} = {@ta1@} \]""",
    note=r"added {@ta1@}",
    tol="0.05",
    misc=[("w_avg", "<p>That is the average of the two means. Work with the "
                    "<em>totals</em>: multiply each mean by its count first.</p>",
           "avgmeans")],
    generic="<p>Convert both means to totals, then subtract.</p>",
))

A(nq(
    "ex2e-11-combined-mean",
    "Exercise 2E Q11 - The mean across two classes",
    design="Randomised class sizes and means; the plain average of the two means "
           "is diagnosed, since it is only correct when the classes are equal.",
    vars="""na : 18+rand(10);
nb : 18+rand(10);
ma : 60+rand(15);
mb : 60+rand(15);
ta1 : float(round(10*(na*ma+nb*mb)/(na+nb))/10);
w_avg : float((ma+mb)/2);""",
    text=r"""<p>The mean test score for a class of {@na@} students was {@ma@}. The
mean score for a second class of {@nb@} students was {@mb@}. What was the mean
score across both classes, <strong>to one decimal place</strong>?</p>""",
    gf=r"""\[ \frac{ {@na@}\times{@ma@} + {@nb@}\times{@mb@} }{ {@na@}+{@nb@} }
   = {@ta1@} \]
<p>The overall mean weights each class by its size; averaging the two means
ignores that the classes are different sizes.</p>""",
    note=r"combined {@ta1@}",
    tol="0.05",
    misc=[("w_avg", "<p>That is the unweighted average of the two class means, "
                    "which is only right when both classes are the same size. "
                    "Total the marks in each class first.</p>", "unweighted")],
    generic="<p>Turn each mean back into a class total, add, and divide by the "
            "combined number of students.</p>",
))

A(counts_q(
    "ex2e-12-typo-effect",
    "Exercise 2E Q12 - The effect of a transcription error",
    design="Randomised: the typo changes only the smallest value, so the mean "
           "shifts by a computable amount while the median does not move at all "
           "-- the point of the exercise.",
    vars_="""n0 : 20;
oldmean : 156/10;
oldmed : 15.0;
truv : 106/10;
typo : 16/10;
newmean : float(round(100*(n0*oldmean - truv + typo)/n0)/100);
newmed : oldmed;""",
    stem=r"""<p>Jessie has {@n0@} data values with mean {@oldmean@} and median
{@oldmed@}. Typing up her results she enters the smallest value as {@typo@}
instead of {@truv@}.</p>""",
    gf=r"""<p>The total falls by \({@truv@}-{@typo@} = {@truv-typo@}\), so the mean
falls by \({@truv-typo@}/{@n0@}\) to {@newmean@}. The median is the middle of the
ordered list; making the smallest value even smaller does not change which value
sits in the middle, so the median stays {@newmed@}. The median's insensitivity to
extreme values is exactly why it is preferred for skewed data.</p>""",
    note=r"newmean {@newmean@}",
    boxes=[
        dict(prompt="What is the new mean?", ta="newmean", tol="0.005",
             generic="<p>Adjust the total by the size of the typo, then divide by "
                     "{@n0@}.</p>"),
        dict(prompt="What is the new median?", ta="newmed", tol="0.005",
             misc=[("ev(newmed-(truv-typo)/n0,simp)",
                    "<p>The median is not computed from the total. Changing the "
                    "smallest value leaves the middle of the ordered list where "
                    "it was.</p>", "shifted")],
             generic="<p>Think about which value sits in the middle of the "
                     "ordered list.</p>"),
    ],
))

A(counts_q(
    "ex2e-13-histogram-centre",
    "Exercise 2E Q13 - Mean and median from a histogram",
    vars_="""f0 : [0, 4, 10, 5, 4, 0, 2, 1, 0, 2];   /* children 0..9 */
mk(fr, st) := apply(append, makelist(makelist(st+i-1, j, 1, fr[i]), i, 1, length(fr)));
""" + stats_block("mk(f0, 0)") + """
mn1 : float(round(100*mn)/100);""",
    stem=r"""<p>A histogram of the number of children in the family for each of
{@n@} students has column heights {#f0#} over the values 0 to 9.</p>""",
    gf=r"""<p>Median: with {@n@} values, average the two middle values read off the
cumulative counts: {@med@}. Mean: total the value&#215;count products and divide by
{@n@}: {@mn1@}. The long right tail pulls the mean above the median.</p>""",
    note=r"med {@med@}, mean {@mn1@}",
    boxes=[
        dict(prompt="What is the median number of children in the family?",
             ta="med", tol="0.05",
             generic="<p>Accumulate the column heights until you pass the middle "
                     "position.</p>"),
        dict(prompt="What is the mean number of children (two decimal places)?",
             ta="mn1", tol="0.005",
             generic="<p>Each column contributes its value times its height.</p>"),
    ],
))

A(mixed_q(
    "ex2e-14-histogram-median-interval",
    "Exercise 2E Q14 - What a grouped histogram can and cannot tell you",
    vars_="""f0 : [2, 0, 3, 3, 7, 9, 10, 8, 4, 2];
tot : apply("+", f0);
cum5 : f0[1]+f0[2]+f0[3]+f0[4]+f0[5]+f0[6];
ta_lo : 50;
tachoice : 2;
opts : [[1, false, "yes, exactly"], [2, true, "no - only an estimate is possible"]];""",
    stem=r"""<p>A histogram of quiz marks for {@tot@} students has column heights
{#f0#} over the intervals 0&ndash;9, 10&ndash;19, &#8230;, 90&ndash;99.</p>""",
    gf=r"""<p>The middle positions are the {@tot/2@}th and {@tot/2+1@}th values.
Accumulating the heights: the count reaches {@cum5@} at the top of the
50&ndash;59 interval, so the {@tot/2@}th value lies in 50&ndash;59 &mdash; the
median sits at the boundary region of that interval.</p>
<p>The exact mean cannot be recovered from a grouped histogram: the individual
values inside each interval are lost, so the mean can only be estimated (for
example by using interval midpoints).</p>""",
    note=r"median interval 50s",
    boxes=[
        dict(prompt="In which interval does the median mark lie? Give the "
                    "interval's lower boundary.", ta="ta_lo",
             generic="<p>Accumulate column heights until you reach half of "
                     "{@tot@}.</p>"),
        dict(prompt="Can the exact value of the mean be determined from this "
                    "histogram?", kind="mc", ta="tachoice", opts="opts", wrong="1",
             generic="<p>Think about what information grouping throws away.</p>"),
    ],
))

A(mixed_q(
    "ex2e-15-pct-table-median",
    "Exercise 2E Q15 - Centre from a percentage frequency table",
    vars_="""p0 : [5, 22, 35, 26, 10, 2];
ta_lo : 180;
tachoice : 2;
opts : [[1, false, "yes, exactly"], [2, true, "no - only an estimate is possible"]];""",
    stem=r"""<p>A percentage frequency table of the heights of a sporting team reads:
170&ndash;174.9: 5%, 175&ndash;179.9: 22%, 180&ndash;184.9: 35%, 185&ndash;189.9:
26%, 190&ndash;194.9: 10%, 195&ndash;199.9: 2%.</p>""",
    gf=r"""<p>Accumulating percentages: 5, 27, 62, &#8230; The 50% point is passed
inside the 180&ndash;184.9 interval, so the median height lies in that interval.
As with any grouped display, the exact mean cannot be recovered &mdash; the
individual heights are gone.</p>""",
    note=r"median interval 180s",
    boxes=[
        dict(prompt="The median height lies in which interval? Give the interval's "
                    "lower boundary.", ta="ta_lo",
             generic="<p>Accumulate the percentages until they pass 50%.</p>"),
        dict(prompt="Can the exact mean height be determined from this table?",
             kind="mc", ta="tachoice", opts="opts", wrong="1",
             generic="<p>Grouping discards the individual values.</p>"),
    ],
))
