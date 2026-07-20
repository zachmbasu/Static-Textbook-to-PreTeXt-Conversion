"""Chapter 2, sections 2H (boxplots and outliers) and 2I (comparing groups).

Boxplot-construction tasks become the numbers that fix the plot: the five-number
summary, the fences, which values are plotted separately, and where the whiskers
stop. The printed "use a CAS calculator" items are paired with the interactive
boxplot explorer in the chapter. The 2I comparison reports become mixed
questions: compute both groups' medians and IQRs, then choose the correct
comparative statements -- the numerical spine of the written report.
"""

from stackgen import Q, num, mcq, chain
from qhelp import nq
from q2_c import counts_q
from q2help import stats_block, mixed_q
from q_review import mc

EX2_HI = []
A = EX2_HI.append

HIGHER_OPTS = ('cmp_opts : [[1, is(equal(tacmp,1)), "the first group"], '
               '[2, is(equal(tacmp,2)), "the second group"]];')

# ================================================================== 2H ======

A(counts_q(
    "nt2-24-boxplot-from-summary",
    "Now try this 24 - A boxplot from a five-number summary",
    design="The summary is randomised (built in increasing order by "
           "construction). Marking checks the five positions that fix the plot, "
           "which is what a marker would check on a drawn one.",
    vars_="""mn0 : 2+rand(10);
q1v : mn0+3+rand(8);
mv  : q1v+2+rand(6);
q3v : mv+2+rand(6);
mx0 : q3v+4+rand(10);""",
    stem=r"""<p>Construct a boxplot to display the five-number summary:
Min = {@mn0@}, \(Q_1\) = {@q1v@}, \(M\) = {@mv@}, \(Q_3\) = {@q3v@},
Max = {@mx0@}. Then confirm the features of your plot below.</p>""",
    gf=r"""<p>The box runs from \(Q_1 = {@q1v@}\) to \(Q_3 = {@q3v@}\), with the
median line inside it at {@mv@}. The whiskers extend from the ends of the box out
to the minimum ({@mn0@}) and the maximum ({@mx0@}).</p>""",
    note=r"summary {@mn0@},{@q1v@},{@mv@},{@q3v@},{@mx0@}",
    boxes=[
        dict(prompt="The box starts at:", ta="q1v",
             misc=[("mn0", "<p>The box shows the middle 50%, so it starts at "
                           "\\(Q_1\\), not at the minimum.</p>", "atmin")],
             generic="<p>The left edge of the box is \\(Q_1\\).</p>"),
        dict(prompt="The box ends at:", ta="q3v",
             generic="<p>The right edge of the box is \\(Q_3\\).</p>"),
        dict(prompt="The line inside the box is at:", ta="mv",
             generic="<p>The median.</p>"),
        dict(prompt="The left whisker reaches to:", ta="mn0",
             generic="<p>The minimum value.</p>"),
        dict(prompt="The right whisker reaches to:", ta="mx0",
             generic="<p>The maximum value.</p>"),
    ],
))

A(counts_q(
    "nt2-25-employment-boxplot",
    "Now try this 25 - A boxplot with outliers from raw data",
    design="The printed 22 hours-worked values. Everything -- summary, fences, "
           "outliers, whisker ends -- is computed by Maxima from the list.",
    vars_=stats_block([32, 16, 40, 20, 35, 40, 40, 43, 40, 40, 35,
                       45, 40, 72, 75, 30, 60, 60, 40, 55, 48, 40]) + """
whiskhi : lmax(sublist(lst, lambda([v], v <= upf)));""",
    stem=r"""<p>The number of hours each of a sample of {@n@} people spent in paid
employment last week is: 32, 16, 40, 20, 35, 40, 40, 43, 40, 40, 35, 45, 40, 72,
75, 30, 60, 60, 40, 55, 48, 40. Construct a boxplot with outliers for this data
set.</p>""",
    gf=r"""<p>Order the data first. \(Q_1 = {@q1@}\), \(M = {@med@}\),
\(Q_3 = {@q3@}\), so \(IQR = {@iqr@}\). The fences sit at
\(Q_1 - 1.5\times IQR = {@lof@}\) and \(Q_3 + 1.5\times IQR = {@upf@}\).
{@nout@} value(s) lie outside the fences and are plotted separately; the upper
whisker stops at {@whiskhi@}, the largest value that is not an outlier &mdash;
never at the fence itself.</p>""",
    note=r"IQR {@iqr@}, outliers {@nout@}",
    boxes=[
        dict(prompt=r"\(Q_1\):", ta="q1", tol="0.05",
             generic="<p>Median of the lower half.</p>"),
        dict(prompt="Median:", ta="med", tol="0.05",
             generic="<p>Average the middle pair.</p>"),
        dict(prompt=r"\(Q_3\):", ta="q3", tol="0.05",
             generic="<p>Median of the upper half.</p>"),
        dict(prompt="Upper fence:", ta="upf", tol="0.05",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\).</p>"),
        dict(prompt="How many outliers does the data set have?", ta="nout",
             generic="<p>Count values outside the fences.</p>"),
        dict(prompt="The upper whisker ends at:", ta="whiskhi",
             misc=[("upf", "<p>The whisker stops at the largest <em>data "
                           "value</em> inside the fence, not at the fence "
                           "itself.</p>", "atfence")],
             generic="<p>The largest value that is not an outlier.</p>"),
    ],
))

A(counts_q(
    "nt2-26-boxplot-percentages",
    "Now try this 26 - Percentages from a boxplot",
    design="Every answer is a multiple of 25 read from the quartile positions -- "
           "the entire skill is knowing that each boxplot section holds 25%.",
    vars_="""mn0 : 5; q1v : 11; mv : 17; q3v : 26; mx0 : 44;""",
    stem=r"""<p>A boxplot has Min = {@mn0@}, \(Q_1\) = {@q1v@}, \(M\) = {@mv@},
\(Q_3\) = {@q3v@}, whisker maximum {@mx0@}, and outliers at 54 and 60. Estimate
the percentage of values that are:</p>""",
    gf=r"""<p>Each of the four sections of a boxplot &mdash; whisker, half-box,
half-box, whisker &mdash; holds about 25% of the data. Less than {@q3v@} is three
sections (75%); less than {@q1v@} is one (25%); between {@q1v@} and {@q3v@} is
the box (50%); more than {@mv@} is everything right of the median (50%).</p>""",
    note=r"boxplot pct",
    boxes=[
        dict(prompt="less than {@q3v@}:", ta="75", suffix=" %",
             generic="<p>\\(Q_3\\) has 75% of the data below it.</p>"),
        dict(prompt="less than {@q1v@}:", ta="25", suffix=" %",
             generic="<p>\\(Q_1\\) has 25% below it.</p>"),
        dict(prompt="between {@q1v@} and {@q3v@}:", ta="50", suffix=" %",
             generic="<p>The box holds the middle 50%.</p>"),
        dict(prompt="more than {@mv@}:", ta="50", suffix=" %",
             generic="<p>The median splits the data in half.</p>"),
    ],
))

A(counts_q(
    "ex2h-01-simple-boxplot",
    "Exercise 2H Q1 - A simple boxplot from a five-number summary",
    vars_="""mn0 : 5; q1v : 10; mv : 20; q3v : 25; mx0 : 45;""",
    stem=r"""<p>The five-number summary for a data set is Min = {@mn0@},
\(Q_1\) = {@q1v@}, \(M\) = {@mv@}, \(Q_3\) = {@q3v@}, Max = {@mx0@}. Draw a number
line from 0 to 50 marked in tens, mark the five values, and construct a simple
boxplot. Then confirm:</p>""",
    gf=r"""<p>Box from {@q1v@} to {@q3v@}, median line at {@mv@}, whiskers to
{@mn0@} and {@mx0@}.</p>""",
    note=r"simple boxplot",
    boxes=[
        dict(prompt="The width of the box is:", ta="ev(q3v-q1v,simp)",
             generic="<p>\\(Q_3-Q_1\\), the IQR.</p>"),
        dict(prompt="The total length from whisker end to whisker end is:",
             ta="ev(mx0-mn0,simp)",
             generic="<p>Max minus min, the range.</p>"),
    ],
))

A(counts_q(
    "ex2h-02-training-summary",
    "Exercise 2H Q2 - Five-number summary for training hours",
    vars_=stats_block([24, 11, 5, 7, 4, 15, 13, 4, 12, 14, 3, 12, 4, 4,
                       3, 10, 17, 8, 6, 2, 18, 15, 5, 6, 9, 14, 4, 5,
                       14, 12, 16, 11, 6, 7, 12, 4, 16, 2, 8, 10, 1]),
    stem=r"""<p>The data records how many hours each of {@n@} players spent at
training in a particular week (the values run from {@srt[1]@} to {@srt[n]@}
hours). Find the five-number summary and use it to construct a simple
boxplot.</p>""",
    gf=r"""\[ \text{Min} = {@srt[1]@}, \quad Q_1 = {@q1@}, \quad M = {@med@},
   \quad Q_3 = {@q3@}, \quad \text{Max} = {@srt[n]@} \]""",
    note=r"training summary",
    boxes=[
        dict(prompt="Min:", ta="srt[1]", generic="<p>The smallest value.</p>"),
        dict(prompt=r"\(Q_1\):", ta="q1", tol="0.05",
             generic="<p>Median of the lower half.</p>"),
        dict(prompt="Median:", ta="med", tol="0.05",
             generic="<p>The middle of the ordered list.</p>"),
        dict(prompt=r"\(Q_3\):", ta="q3", tol="0.05",
             generic="<p>Median of the upper half.</p>"),
        dict(prompt="Max:", ta="srt[n]", generic="<p>The largest value.</p>"),
    ],
))

A(counts_q(
    "ex2h-03-fences",
    "Exercise 2H Q3 - Lower and upper fences",
    design="Randomised five-number summary; the only work is the fence formula.",
    vars_="""q1v : 10+rand(8);
iqr0 : 4+rand(8);
q3v : q1v+iqr0;
lofv : float(q1v-1.5*iqr0);
upfv : float(q3v+1.5*iqr0);""",
    stem=r"""<p>A data set has \(Q_1\) = {@q1v@} and \(Q_3\) = {@q3v@}. Determine
the values of the lower and upper fences.</p>""",
    gf=r"""\[ IQR = {@q3v@}-{@q1v@} = {@iqr0@} \]
\[ \text{lower fence} = Q_1 - 1.5\times IQR = {@lofv@}, \qquad
   \text{upper fence} = Q_3 + 1.5\times IQR = {@upfv@} \]""",
    note=r"fences {@lofv@}, {@upfv@}",
    boxes=[
        dict(prompt="Lower fence:", ta="lofv", tol="0.05",
             generic="<p>\\(Q_1 - 1.5\\times IQR\\).</p>"),
        dict(prompt="Upper fence:", ta="upfv", tol="0.05",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\).</p>"),
    ],
))

A(counts_q(
    "ex2h-04-fences-outliers",
    "Exercise 2H Q4 - Fences, then outliers",
    vars_="""q1v : 45; q3v : 65; iqr0 : q3v-q1v;
lofv : float(q1v-1.5*iqr0);
upfv : float(q3v+1.5*iqr0);
smalls : [14, 18, 34];
bigs : [90, 94, 99];
nout : length(sublist(append(smalls,bigs),
              lambda([v], v < lofv or v > upfv)));""",
    stem=r"""<p>A data set has the five-number summary Min = 14, \(Q_1\) = {@q1v@},
\(M\) = 55, \(Q_3\) = {@q3v@}, Max = 99. The three smallest values are 14, 18 and
34, and the three largest are 90, 94 and 99.</p>""",
    gf=r"""<p>The fences are {@lofv@} and {@upfv@}. Of the listed extreme values,
only 14 lies below the lower fence and only 99 lies above the upper one, so there
are {@nout@} outliers. A value <em>on</em> a fence is not an outlier.</p>""",
    note=r"fences {@lofv@},{@upfv@}",
    boxes=[
        dict(prompt="Lower fence:", ta="lofv", tol="0.05",
             generic="<p>\\(Q_1 - 1.5\\times IQR\\).</p>"),
        dict(prompt="Upper fence:", ta="upfv", tol="0.05",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\).</p>"),
        dict(prompt="How many of the six listed values are outliers?", ta="nout",
             generic="<p>Compare each against the fences.</p>"),
    ],
))

A(counts_q(
    "ex2h-05-pocket-money",
    "Exercise 2H Q5 - Outliers in pocket-money data",
    vars_="""q1v : 7.75; mv : 12; q3v : 15;
iqr0 : q3v-q1v;
lofv : float(q1v-1.5*iqr0);
upfv : float(q3v+1.5*iqr0);
outv : 26;""",
    stem=r"""<p>Weekly pocket money for a sample of Year 8 students has the
five-number summary Min = 0, \(Q_1\) = {@q1v@}, \(M\) = {@mv@}, \(Q_3\) = {@q3v@},
Max = 26 (all dollars). Without a calculator, find the fences and any
outliers, and construct a boxplot showing them.</p>""",
    gf=r"""<p>\(IQR = {@iqr0@}\), so the fences are {@lofv@} and {@upfv@}. The
minimum of 0 is inside the lower fence, but the maximum of \$26 exceeds
{@upfv@}, so \${@outv@} is an outlier and is plotted as a separate point.</p>""",
    note=r"pocket money fences",
    boxes=[
        dict(prompt="Lower fence:", ta="lofv", tol="0.005",
             generic="<p>\\(Q_1 - 1.5\\times IQR\\).</p>"),
        dict(prompt="Upper fence:", ta="upfv", tol="0.005",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\).</p>"),
        dict(prompt="The value of the outlier is:", ta="outv",
             generic="<p>Which data value lies outside the fences?</p>"),
    ],
))

A(counts_q(
    "ex2h-06-boxplot-pct",
    "Exercise 2H Q6 - Estimating percentages from a boxplot",
    vars_="""mn0 : 5; q1v : 12; mv : 18; q3v : 24; mx0 : 50;""",
    stem=r"""<p>A boxplot has Min = {@mn0@}, \(Q_1\) = {@q1v@}, \(M\) = {@mv@},
\(Q_3\) = {@q3v@} and Max = {@mx0@}. Estimate the percentage of values that
are:</p>""",
    gf=r"""<p>Boxplot sections each hold 25%: below {@mv@} is 50%, below {@q1v@}
is 25%, between {@q1v@} and {@q3v@} is 50%, above {@q3v@} is 25%.</p>""",
    note=r"pct from boxplot",
    boxes=[
        dict(prompt="less than {@mv@}:", ta="50", suffix=" %",
             generic="<p>The median halves the data.</p>"),
        dict(prompt="less than {@q1v@}:", ta="25", suffix=" %",
             generic="<p>One quarter lies below \\(Q_1\\).</p>"),
        dict(prompt="between {@q1v@} and {@q3v@}:", ta="50", suffix=" %",
             generic="<p>The box is the middle 50%.</p>"),
        dict(prompt="more than {@q3v@}:", ta="25", suffix=" %",
             generic="<p>One quarter lies above \\(Q_3\\).</p>"),
    ],
))

A(counts_q(
    "ex2h-07-exam-pct",
    "Exercise 2H Q7 - Percentages from a boxplot with outliers",
    design="Outliers below the lower whisker mean 'between min and Q3' spans "
           "whole sections plus the outliers; the printed parts include a span "
           "that evaluates to 0%.",
    vars_="""q1v : 54; mv : 56; q3v : 69; mx0 : 75;""",
    stem=r"""<p>Exam scores are summarised in a boxplot with outliers at 20 and 26,
whiskers from 36 to {@mx0@}, \(Q_1\) = {@q1v@}, \(M\) = {@mv@} and
\(Q_3\) = {@q3v@}. Estimate the percentage of students whose scores were:</p>""",
    gf=r"""<p>Below {@q3v@} is 75%; below {@q1v@} is 25%; between {@q1v@} and
{@q3v@} is 50%; above the maximum {@mx0@} is 0%; between {@mv@} and {@q3v@} is
25%.</p>""",
    note=r"exam pct",
    boxes=[
        dict(prompt="less than {@q3v@}:", ta="75", suffix=" %",
             generic="<p>Three sections lie below \\(Q_3\\).</p>"),
        dict(prompt="less than {@q1v@}:", ta="25", suffix=" %",
             generic="<p>One section lies below \\(Q_1\\).</p>"),
        dict(prompt="between {@q1v@} and {@q3v@}:", ta="50", suffix=" %",
             generic="<p>The box.</p>"),
        dict(prompt="more than {@mx0@}:", ta="0", suffix=" %",
             generic="<p>{@mx0@} is the maximum.</p>"),
        dict(prompt="between {@mv@} and {@q3v@}:", ta="25", suffix=" %",
             generic="<p>Half of the box.</p>"),
    ],
))

A(counts_q(
    "ex2h-08-employment-years",
    "Exercise 2H Q8 - Boxplot of years of employment",
    design="The printed item says 'use a CAS calculator'; here the boxplot "
           "explorer in the chapter plays that role, and the marking checks the "
           "summary the display is built from.",
    vars_=stats_block([5, 1, 20, 8, 6, 9, 13, 15, 4, 2, 15, 14, 13, 4,
                       16, 18, 26, 6, 8, 2, 6, 7, 20, 2, 1, 1, 5, 8]),
    stem=r"""<p>The length of time, in years, that {@n@} employees have worked for
a company is: 5, 1, 20, 8, 6, 9, 13, 15, 4, 2, 15, 14, 13, 4, 16, 18, 26, 6, 8,
2, 6, 7, 20, 2, 1, 1, 5, 8. Construct a boxplot (the explorer above will do the
drawing; your job is the numbers it rests on).</p>""",
    gf=r"""\[ \text{Min} = {@srt[1]@}, \quad Q_1 = {@q1@}, \quad M = {@med@},
   \quad Q_3 = {@q3@}, \quad \text{Max} = {@srt[n]@} \]
<p>The upper fence is {@upf@}; the maximum of {@srt[n]@} is inside it, so this
data set has {@nout@} outliers.</p>""",
    note=r"employment years",
    boxes=[
        dict(prompt=r"\(Q_1\):", ta="q1", tol="0.05",
             generic="<p>Median of the lower half.</p>"),
        dict(prompt="Median:", ta="med", tol="0.05",
             generic="<p>Middle of the ordered data.</p>"),
        dict(prompt=r"\(Q_3\):", ta="q3", tol="0.05",
             generic="<p>Median of the upper half.</p>"),
        dict(prompt="How many outliers?", ta="nout",
             generic="<p>Check the extremes against the fences.</p>"),
    ],
))

A(nq(
    "ex2h-09-shoelace",
    "Exercise 2H Q9 - The value below which the fastest 25% lie",
    vars=stats_block([8, 6, 18, 39, 7, 10, 5, 8, 6, 14, 11, 10,
                      8, 35, 6, 6, 14, 15, 6, 7, 6, 5, 8, 11,
                      8, 15, 8, 8, 7, 8, 8, 6, 29, 5, 7]) + """
ta1 : float(q1);""",
    text=r"""<p>The times, in seconds, that 35 children took to tie a shoelace are
recorded in this question's data set. If 25% of the children took less than
\(k\) seconds, what is the value of \(k\)?</p>""",
    gf=r"""<p>25% of the data lies below the first quartile, so
\(k = Q_1 = {@ta1@}\) seconds.</p>""",
    note=r"k {@ta1@}",
    tol="0.05",
    misc=[],
    generic="<p>The value with a quarter of the data below it is \\(Q_1\\).</p>",
))

A(counts_q(
    "ex2h-10-library-books",
    "Exercise 2H Q10 - Outliers in library borrowing",
    vars_=stats_block([7, 28, 0, 2, 38, 18, 0, 0, 4, 0, 0, 5, 13,
                       2, 13, 1, 1, 14, 1, 8, 27, 0, 52, 4, 11, 0,
                       0, 12, 28, 15, 10, 1, 0, 2, 0, 1, 11, 0]),
    stem=r"""<p>A researcher recorded the number of books each of {@n@} people had
borrowed from a library in the previous year (this question's data set, from 0 up
to 52). Construct a boxplot and use it to answer:</p>""",
    gf=r"""<p>\(Q_1 = {@q1@}\), \(M = {@med@}\), \(Q_3 = {@q3@}\), IQR = {@iqr@},
upper fence {@upf@}. Values above the fence are outliers: there are {@nout@}.
The top 25% of borrowers are those at or above \(Q_3 = {@q3@}\) books.</p>""",
    note=r"library outliers {@nout@}",
    boxes=[
        dict(prompt="Upper fence:", ta="upf", tol="0.05",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\).</p>"),
        dict(prompt="How many outliers does the data set contain?", ta="nout",
             generic="<p>Count values beyond the fences.</p>"),
        dict(prompt="The top 25% of library users borrowed at least how many "
                    "books?", ta="q3", tol="0.05",
             generic="<p>The value with a quarter of the data above it is "
                     "\\(Q_3\\).</p>"),
    ],
))

A(counts_q(
    "ex2h-11-house-prices",
    "Exercise 2H Q11 - Outliers in house prices",
    vars_=stats_block([356, 366, 375, 389, 432, 445, 450, 450, 495, 510,
                       549, 552, 579, 585, 590, 595, 625, 725, 760, 880,
                       940, 950, 1017, 1180, 1625]),
    stem=r"""<p>The prices of the {@n@} houses sold in a suburb in one month, in
thousands of dollars, are listed in this question's data set (from
\$356&#8201;000 up to \$1&#8201;625&#8201;000). Construct a boxplot of the
data.</p>""",
    gf=r"""<p>\(Q_1 = {@q1@}\), \(M = {@med@}\), \(Q_3 = {@q3@}\), so the upper
fence is {@upf@} thousand. {@nout@} price(s) exceed it. The top 50% of prices run
from the median, \${@med@} thousand, up to the maximum, \${@srt[n]@}
thousand.</p>""",
    note=r"houses outliers {@nout@}",
    boxes=[
        dict(prompt="Upper fence (thousands of dollars):", ta="upf", tol="0.05",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\).</p>"),
        dict(prompt="How many prices are outliers?", ta="nout",
             generic="<p>Count values above the fence.</p>"),
        dict(prompt="The most expensive 50% of houses start at (thousands):",
             ta="med", tol="0.05",
             generic="<p>Half the prices lie above the median.</p>"),
    ],
))

A(counts_q(
    "ex2h-12-puzzle-times",
    "Exercise 2H Q12 - Outliers in puzzle-completion times",
    vars_=stats_block([8, 6, 18, 39, 7, 10, 5, 8, 6, 14, 11, 5,
                       10, 8, 60, 6, 6, 14, 15, 6, 7, 6, 5, 7,
                       8, 11, 8, 15, 8, 8, 7, 8, 8, 6, 29]),
    stem=r"""<p>The times, in seconds, for a group of {@n@} children to complete a
puzzle are recorded in this question's data set (5 up to 60 seconds). Construct a
boxplot of the data.</p>""",
    gf=r"""<p>\(Q_1 = {@q1@}\), \(M = {@med@}\), \(Q_3 = {@q3@}\), upper fence
{@upf@}: there are {@nout@} outliers. The fastest 25% of children all finished
within \(Q_1 = {@q1@}\) seconds, so that is the slowest time among them.</p>""",
    note=r"puzzle outliers {@nout@}",
    boxes=[
        dict(prompt="Upper fence (seconds):", ta="upf", tol="0.05",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\).</p>"),
        dict(prompt="How many times are outliers?", ta="nout",
             generic="<p>Count values beyond the fences.</p>"),
        dict(prompt="What is the slowest time for the fastest 25% of children "
                    "(seconds)?", ta="q1", tol="0.05",
             generic="<p>A quarter of the children finished below \\(Q_1\\).</p>"),
    ],
))

A(counts_q(
    "ex2h-13-weekly-income",
    "Exercise 2H Q13 - Reading a boxplot of weekly incomes",
    vars_="""q1v : 500; mv : 900; q3v : 1600;
iqr0 : q3v-q1v;
upfv : float(q3v+1.5*iqr0);
mx0 : 3200;""",
    stem=r"""<p>A boxplot summarises the weekly income (in dollars) of a large
sample of people: whiskers from 100 to {@mx0@}, \(Q_1\) = {@q1v@},
\(M\) = {@mv@}, \(Q_3\) = {@q3v@}.</p>""",
    gf=r"""<p>Median \${@mv@}; \(IQR = {@q3v@}-{@q1v@} = {@iqr0@}\). The top 25%
of earners start at \(Q_3 = \${@q3v@}\). The upper fence is
\({@q3v@} + 1.5\times{@iqr0@} = {@upfv@}\); the maximum of \${@mx0@} is below
it, which confirms it is <em>not</em> an outlier.</p>""",
    note=r"income boxplot",
    boxes=[
        dict(prompt="Approximate median income:", ta="mv", prefix="$ ",
             generic="<p>The line inside the box.</p>"),
        dict(prompt="Approximate IQR of incomes:", ta="iqr0", prefix="$ ",
             generic="<p>The width of the box.</p>"),
        dict(prompt="Minimum salary of the top 25% of earners:", ta="q3v",
             prefix="$ ", generic="<p>The right edge of the box.</p>"),
        dict(prompt="Upper fence:", ta="upfv", prefix="$ ", tol="1",
             generic="<p>\\(Q_3 + 1.5\\times IQR\\); compare with \\${@mx0@}.</p>"),
    ],
))

A(counts_q(
    "ex2h-14-internet-users",
    "Exercise 2H Q14 - Outliers in internet-usage rates",
    vars_=stats_block([18.8, 78.6, 85.1, 70.2, 53.1, 59.3, 63.2, 59.9,
                       80.5, 96.5, 40.6, 92.9, 67.5, 61.6, 86.6, 88.6,
                       82.0, 72.7, 53.1, 94.7, 88.5, 61.5, 66.3]),
    stem=r"""<p>The percentage of people using the internet in {@n@} countries in
2020 is recorded in this question's data set (from 18.8% up to 96.5%).
Construct a boxplot of the data.</p>""",
    gf=r"""<p>\(Q_1 = {@q1@}\), \(M = {@med@}\), \(Q_3 = {@q3@}\), lower fence
{@lof@}. {@nout@} value(s) fall below it &mdash; the country at 18.8%. The top
75% of countries all sit at or above \(Q_1 = {@q1@}\)%.</p>""",
    note=r"internet outliers {@nout@}",
    boxes=[
        dict(prompt="Lower fence:", ta="lof", tol="0.05",
             generic="<p>\\(Q_1 - 1.5\\times IQR\\).</p>"),
        dict(prompt="How many countries are outliers?", ta="nout",
             generic="<p>Compare the smallest values against the lower fence.</p>"),
        dict(prompt="The minimum internet usage for the top 75% of countries is:",
             ta="q1", suffix=" %", tol="0.05",
             generic="<p>Three quarters of the data lies above \\(Q_1\\).</p>"),
    ],
))

# ================================================================== 2I ======

A(mixed_q(
    "nt2-27-relaxing-compare",
    "Now try this 27 - Comparing groups with a back-to-back stem plot",
    design="The medians and IQRs are supplied (as in the print edition); the "
           "marked work is the comparative reading, which is the substance of "
           "the written report.",
    vars_="""mmed : 30; fmed : 24.5; miqr : 14.5; fiqr : 19;
tacen : 1; taspr : 2;
cen_opts : [[1, true, "males - their median is higher"],
            [2, false, "females - their median is higher"]];
spr_opts : [[1, false, "males - their IQR is larger"],
            [2, true, "females - their IQR is larger"]];""",
    stem=r"""<p>A back-to-back stem plot displays the hours per week spent relaxing
by 17 males and 16 females. The summary statistics are: males
\(M = {@mmed@}\) hours, \(IQR = {@miqr@}\); females \(M = {@fmed@}\) hours,
\(IQR = {@fiqr@}\). Use them to compare the distributions.</p>""",
    gf=r"""<p>Centre: the male median ({@mmed@} hours) is higher than the female
median ({@fmed@} hours), so males in this sample typically spent longer relaxing.
Spread: the female IQR ({@fiqr@}) is larger than the male IQR ({@miqr@}), so
female relaxing hours were more variable. A comparison must <em>compare</em> --
say which is larger, not merely quote both numbers.</p>""",
    note=r"b2b compare",
    boxes=[
        dict(prompt="Which group typically spent more hours relaxing?",
             kind="mc", ta="tacen", opts="cen_opts", wrong="2",
             generic="<p>Compare the two medians.</p>"),
        dict(prompt="Which group's hours were more variable?",
             kind="mc", ta="taspr", opts="spr_opts", wrong="1",
             generic="<p>Compare the two IQRs.</p>"),
    ],
))

A(mixed_q(
    "nt2-28-exam-time-compare",
    "Now try this 28 - Comparing groups with parallel boxplots",
    vars_="""fmed : 120; mmed : 115; fiqr : 45; miqr : 40;
tacen : 1; taout : 1;
cen_opts : [[1, true, "females - their median is higher"],
            [2, false, "males - their median is higher"]];
out_opts : [[1, true, "the female group"], [2, false, "the male group"],
            [3, false, "neither group"]];""",
    stem=r"""<p>Parallel boxplots (shown above) display the time, in minutes, spent
in an exam by a group of female and a group of male students. Read off the
medians and IQRs, then compare.</p>""",
    gf=r"""<p>Female median {@fmed@} minutes against male median {@mmed@}; female
IQR {@fiqr@} against male {@miqr@}. The outlier at 40 minutes belongs to the
female plot. So females typically stayed slightly longer and their times were
slightly more variable, with one unusually early female finisher.</p>""",
    note=r"exam compare",
    boxes=[
        dict(prompt="Median time for the female group (minutes):", ta="fmed",
             generic="<p>The line inside the female box.</p>"),
        dict(prompt="Median time for the male group (minutes):", ta="mmed",
             generic="<p>The line inside the male box.</p>"),
        dict(prompt="Which group typically spent longer in the exam?",
             kind="mc", ta="tacen", opts="cen_opts", wrong="2",
             generic="<p>Compare the medians.</p>"),
        dict(prompt="Which group has an outlier?",
             kind="mc", ta="taout", opts="out_opts", wrong="2",
             generic="<p>Look for the separately plotted point.</p>"),
    ],
))

A(mixed_q(
    "ex2i-01-two-tests",
    "Exercise 2I Q1 - Comparing scores on two tests",
    vars_=stats_block([33, 36, 41, 43, 45, 48, 52, 54, 57, 57, 58, 60,
                       61, 67, 69, 74, 79], "a_")
          + "\n" + stats_block([58, 63, 64, 65, 67, 69, 69, 71, 72, 74, 74,
                                76, 78, 79, 79, 80, 80, 80], "b_") + """
tacen : 2; taspr : 1;
cen_opts : [[1, false, "higher"], [2, true, "lower"]];
spr_opts : [[1, true, "more variable"], [2, false, "less variable"]];""",
    stem=r"""<p>A back-to-back stem plot displays the class scores for Test A
({@a_n@} students) and Test B ({@b_n@} students); the two data sets are recorded
in this question. Find the medians and IQRs, then complete the comparison
sentences.</p>""",
    gf=r"""<p>Test A: \(M = {@a_med@}\), \(IQR = {@a_iqr@}\). Test B:
\(M = {@b_med@}\), \(IQR = {@b_iqr@}\). The median score on Test A was
<em>lower</em> than on Test B, and the Test A scores were <em>more</em> variable
than the Test B scores.</p>""",
    note=r"tests compare",
    boxes=[
        dict(prompt="Median score on Test A:", ta="a_med", tol="0.05",
             generic="<p>Middle of the ordered Test A scores.</p>"),
        dict(prompt="Median score on Test B:", ta="b_med", tol="0.05",
             generic="<p>Middle of the ordered Test B scores.</p>"),
        dict(prompt="The median score on Test A was ______ than on Test B.",
             kind="mc", ta="tacen", opts="cen_opts", wrong="1",
             generic="<p>Compare your two medians.</p>"),
        dict(prompt="IQR for Test A:", ta="a_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\) for Test A.</p>"),
        dict(prompt="IQR for Test B:", ta="b_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\) for Test B.</p>"),
        dict(prompt="The scores on Test A were ______ than on Test B.",
             kind="mc", ta="taspr", opts="spr_opts", wrong="2",
             generic="<p>Compare your two IQRs.</p>"),
    ],
))

A(mixed_q(
    "ex2i-02-foot-length",
    "Exercise 2I Q2 - Comparing foot lengths with parallel boxplots",
    vars_="""mmed : 27; fmed : 24; miqr : 3; fiqr : 3;
tacen : 1; taspr : 3;
cen_opts : [[1, true, "longer"], [2, false, "shorter"]];
spr_opts : [[1, false, "more variable than"], [2, false, "less variable than"],
            [3, true, "similar in variability to"]];""",
    stem=r"""<p>Parallel boxplots summarise the right-foot length (cm) of 20 male
and 20 female Year 9 students. For males the box runs from 26 to 29 with the
median at {@mmed@}; for females from 22 to 25 with the median at {@fmed@}.</p>""",
    gf=r"""<p>The foot length for males (median {@mmed@} cm) is longer than for
females (median {@fmed@} cm). Both IQRs are {@miqr@} cm, so the two groups are
similar in variability &mdash; the boxes are the same width, just in different
places.</p>""",
    note=r"foot compare",
    boxes=[
        dict(prompt="Male median (cm):", ta="mmed",
             generic="<p>The line in the male box.</p>"),
        dict(prompt="Female median (cm):", ta="fmed",
             generic="<p>The line in the female box.</p>"),
        dict(prompt="The foot length for males is ______ than for females.",
             kind="mc", ta="tacen", opts="cen_opts", wrong="2",
             generic="<p>Compare the medians.</p>"),
        dict(prompt="The male lengths are ______ the female lengths.",
             kind="mc", ta="taspr", opts="spr_opts", wrong="1",
             generic="<p>Compare the IQRs (the box widths).</p>"),
    ],
))

A(counts_q(
    "ex2i-03-hospital-ages",
    "Exercise 2I Q3 - Medians and IQRs for hospital admissions",
    vars_=stats_block([9, 10, 15, 27, 31, 37, 40, 43, 50, 79], "f_")
          + "\n" + stats_block([13, 16, 21, 24, 25, 26, 27, 34, 40, 47], "m_"),
    stem=r"""<p>A back-to-back stem plot displays the ages of ten females and ten
males admitted to a regional hospital on the same day (the two lists are recorded
in this question). Calculate the median and the IQR for each group, as the basis
for a comparison report.</p>""",
    gf=r"""<p>Females: \(M = {@f_med@}\), \(IQR = {@f_iqr@}\). Males:
\(M = {@m_med@}\), \(IQR = {@m_iqr@}\). The female patients were typically older
and much more spread in age &mdash; both sentences of the report come straight
from these four numbers.</p>""",
    note=r"hospital ages",
    boxes=[
        dict(prompt="Median age of the females:", ta="f_med", tol="0.05",
             generic="<p>Average the 5th and 6th ordered ages.</p>"),
        dict(prompt="IQR for the females:", ta="f_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\) for the female ages.</p>"),
        dict(prompt="Median age of the males:", ta="m_med", tol="0.05",
             generic="<p>Average the 5th and 6th ordered ages.</p>"),
        dict(prompt="IQR for the males:", ta="m_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\) for the male ages.</p>"),
    ],
))

A(counts_q(
    "ex2i-04-class-marks",
    "Exercise 2I Q4 - Comparing two classes' marks",
    vars_=stats_block([19, 22, 39, 45, 47, 48, 55, 58, 65, 68, 71, 76,
                       77, 79, 79, 80, 81, 82, 82, 85, 85, 89, 91, 99], "a_")
          + "\n" + stats_block([12, 13, 69, 70, 70, 71, 72, 72, 73, 73, 74, 76,
                                80, 80, 81, 82, 83, 84, 84, 88, 88, 91, 98], "b_") + """
a_u50 : length(sublist(a_lst, lambda([v], v < 50)));
b_u50 : length(sublist(b_lst, lambda([v], v < 50)));""",
    stem=r"""<p>A back-to-back stem plot displays the marks (out of 100) of two
mathematics classes, Class A ({@a_n@} students) and Class B ({@b_n@} students);
the two lists are recorded in this question.</p>""",
    gf=r"""<p>Below 50: Class A has {@a_u50@} students, Class B {@b_u50@}. Class A:
\(M = {@a_med@}\), \(IQR = {@a_iqr@}\); Class B: \(M = {@b_med@}\),
\(IQR = {@b_iqr@}\). Class B's median is higher and its marks are less spread,
apart from its two very low scores.</p>""",
    note=r"classes compare",
    boxes=[
        dict(prompt="How many Class A students scored less than 50?", ta="a_u50",
             generic="<p>Count the Class A leaves on stems 1 to 4.</p>"),
        dict(prompt="How many Class B students scored less than 50?", ta="b_u50",
             generic="<p>Count the Class B leaves on stems 1 to 4.</p>"),
        dict(prompt="Median mark for Class A:", ta="a_med", tol="0.05",
             generic="<p>Middle of the ordered Class A marks.</p>"),
        dict(prompt="Median mark for Class B:", ta="b_med", tol="0.05",
             generic="<p>Middle of the ordered Class B marks.</p>"),
        dict(prompt="IQR for Class A:", ta="a_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
        dict(prompt="IQR for Class B:", ta="b_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
    ],
))

A(counts_q(
    "ex2i-05-tourists",
    "Exercise 2I Q5 - Nights away: Australian and Japanese tourists",
    vars_=stats_block([3, 14, 15, 3, 6, 17, 2, 7, 4, 8,
                       23, 5, 7, 21, 9, 11, 11, 33, 4, 5], "a_")
          + "\n" + stats_block([14, 3, 14, 7, 22, 5, 15, 26, 28, 12,
                                22, 29, 23, 17, 32, 5, 9, 23, 6, 44], "j_"),
    stem=r"""<p>The number of nights spent away from home in the past year by 20
Australian tourists and by 20 Japanese tourists is recorded in this question.
Construct a back-to-back stem plot, then determine the median and IQR for each
distribution.</p>""",
    gf=r"""<p>Australian: \(M = {@a_med@}\), \(IQR = {@a_iqr@}\). Japanese:
\(M = {@j_med@}\), \(IQR = {@j_iqr@}\). The Japanese tourists typically spent
more nights away, and their numbers were more variable.</p>""",
    note=r"tourists compare",
    boxes=[
        dict(prompt="Median for the Australian tourists:", ta="a_med", tol="0.05",
             generic="<p>Average the 10th and 11th ordered values.</p>"),
        dict(prompt="IQR for the Australian tourists:", ta="a_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
        dict(prompt="Median for the Japanese tourists:", ta="j_med", tol="0.05",
             generic="<p>Average the 10th and 11th ordered values.</p>"),
        dict(prompt="IQR for the Japanese tourists:", ta="j_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
    ],
))

A(mixed_q(
    "ex2i-06-homework-parallel",
    "Exercise 2I Q6 - Homework time in Year 8 and Year 12",
    vars_="""y12med : 5.5; y8med : 3; y12iqr : 4; y8iqr : 1.5;
tacen : 1;
cen_opts : [[1, true, "Year 12 - their median is higher"],
            [2, false, "Year 8 - their median is higher"]];""",
    stem=r"""<p>Parallel boxplots display weekly homework time (hours) for a
sample of Year 8 and a sample of Year 12 students. The Year 12 box runs from 3 to
7 with its median at {@y12med@}; the Year 8 box runs from 2 to 3.5 with its
median at {@y8med@}.</p>""",
    gf=r"""<p>Year 12: \(M = {@y12med@}\), \(IQR = {@y12iqr@}\); Year 8:
\(M = {@y8med@}\), \(IQR = {@y8iqr@}\). Year 12 students typically do more
homework, and their times vary more.</p>""",
    note=r"homework compare",
    boxes=[
        dict(prompt="Median homework time for Year 12 (hours):", ta="y12med",
             tol="0.05", generic="<p>The line in the Year 12 box.</p>"),
        dict(prompt="Median for Year 8 (hours):", ta="y8med", tol="0.05",
             generic="<p>The line in the Year 8 box.</p>"),
        dict(prompt="IQR for Year 12 (hours):", ta="y12iqr", tol="0.05",
             generic="<p>The width of the Year 12 box.</p>"),
        dict(prompt="IQR for Year 8 (hours):", ta="y8iqr", tol="0.05",
             generic="<p>The width of the Year 8 box.</p>"),
        dict(prompt="Which group typically does more homework?",
             kind="mc", ta="tacen", opts="cen_opts", wrong="2",
             generic="<p>Compare the medians.</p>"),
    ],
))

A(mixed_q(
    "ex2i-07-smoking-parallel",
    "Exercise 2I Q7 - Smoking rates for males and females",
    vars_="""mmed : 25; fmed : 10; miqr : 11; fiqr : 10;
tacen : 1;
cen_opts : [[1, true, "males - their median is much higher"],
            [2, false, "females - their median is much higher"]];""",
    stem=r"""<p>Parallel boxplots display the percentage of the population who
smoke, for males and for females, across several countries. The male box runs
from 17 to 28 with its median at {@mmed@}; the female box runs from 5 to 15 with
its median at {@fmed@}.</p>""",
    gf=r"""<p>Males: \(M = {@mmed@}\%\), \(IQR = {@miqr@}\); females:
\(M = {@fmed@}\%\), \(IQR = {@fiqr@}\). Male smoking rates are typically much
higher, while the two groups are similarly variable.</p>""",
    note=r"smoking compare",
    boxes=[
        dict(prompt="Median male smoking rate (%):", ta="mmed", tol="0.05",
             generic="<p>The line in the male box.</p>"),
        dict(prompt="Median female smoking rate (%):", ta="fmed", tol="0.05",
             generic="<p>The line in the female box.</p>"),
        dict(prompt="IQR for males:", ta="miqr", tol="0.05",
             generic="<p>The male box width.</p>"),
        dict(prompt="IQR for females:", ta="fiqr", tol="0.05",
             generic="<p>The female box width.</p>"),
        dict(prompt="Which group has the higher typical smoking rate?",
             kind="mc", ta="tacen", opts="cen_opts", wrong="2",
             generic="<p>Compare the medians.</p>"),
    ],
))

A(mixed_q(
    "ex2i-08-situps-parallel",
    "Exercise 2I Q8 - Sit-ups before and after a fitness course",
    vars_="""amed : 28; bmed : 25; aiqr : 10; biqr : 5;
aout1 : 48; aout2 : 54; bout : 45;
tacen : 1;
cen_opts : [[1, true, "after the course - the median rose"],
            [2, false, "before the course - the median fell"]];""",
    stem=r"""<p>Parallel boxplots display the number of sit-ups a person can do in
one minute, before and after a fitness course. Before: box from 22 to 27, median
{@bmed@}, outlier at {@bout@}. After: box from 25 to 35, median {@amed@},
outliers at {@aout1@} and {@aout2@}.</p>""",
    gf=r"""<p>After the course: \(M = {@amed@}\), \(IQR = {@aiqr@}\), outliers
{@aout1@} and {@aout2@}. Before: \(M = {@bmed@}\), \(IQR = {@biqr@}\), outlier
{@bout@}. The median rose after the course and the spread widened &mdash; typical
performance improved, and the group became less uniform.</p>""",
    note=r"situps compare",
    boxes=[
        dict(prompt="Median sit-ups before the course:", ta="bmed",
             generic="<p>The line in the 'before' box.</p>"),
        dict(prompt="Median after the course:", ta="amed",
             generic="<p>The line in the 'after' box.</p>"),
        dict(prompt="IQR before:", ta="biqr", tol="0.05",
             generic="<p>The 'before' box width.</p>"),
        dict(prompt="IQR after:", ta="aiqr", tol="0.05",
             generic="<p>The 'after' box width.</p>"),
        dict(prompt="When could people typically do more sit-ups?",
             kind="mc", ta="tacen", opts="cen_opts", wrong="2",
             generic="<p>Compare the medians.</p>"),
    ],
))

A(counts_q(
    "ex2i-09-alcohol",
    "Exercise 2I Q9 - Task times with and without blood alcohol",
    vars_=stats_block([38, 36, 35, 35, 43, 46, 42, 47, 40, 48,
                       35, 34, 40, 44, 30, 25, 39, 31, 29, 44], "z_")
          + "\n" + stats_block([39, 32, 35, 39, 36, 34, 41, 64, 44, 38,
                                43, 42, 46, 46, 50, 32, 32, 41, 40, 50], "a_"),
    stem=r"""<p>Twenty participants were timed completing a task with 0% blood
alcohol and again with 0.05% blood alcohol; both lists of times (seconds) are
recorded in this question. Draw boxplots for the two sets of scores on the same
scale, and find the medians and IQRs as the basis of your comparison
report.</p>""",
    gf=r"""<p>0%: \(M = {@z_med@}\), \(IQR = {@z_iqr@}\). 0.05%:
\(M = {@a_med@}\), \(IQR = {@a_iqr@}\). Times with 0.05% blood alcohol were
typically longer &mdash; and the value 64 shows up as an outlier on that
plot.</p>""",
    note=r"alcohol compare",
    boxes=[
        dict(prompt="Median time with 0% blood alcohol (seconds):", ta="z_med",
             tol="0.05", generic="<p>Average the 10th and 11th ordered times.</p>"),
        dict(prompt="IQR with 0%:", ta="z_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
        dict(prompt="Median time with 0.05% blood alcohol:", ta="a_med",
             tol="0.05", generic="<p>Average the 10th and 11th ordered times.</p>"),
        dict(prompt="IQR with 0.05%:", ta="a_iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
    ],
))

A(mixed_q(
    "ex2i-10-prestige",
    "Exercise 2I Q10 - Occupational prestige and thinking of changing jobs",
    vars_="""nomed : 48; maymed : 44; yesmed : 38;
tacen : 1; taassoc : 1;
cen_opts : [[1, true, "the 'no' group"], [2, false, "the 'maybe' group"],
            [3, false, "the 'yes' group"]];
assoc_opts : [[1, true, "yes - people thinking of changing jobs tend to have lower-prestige occupations"],
              [2, false, "no - the three groups look essentially the same"]];""",
    stem=r"""<p>Researchers asked 332 people whether they were thinking of changing
to a different kind of work (yes / maybe / no) and recorded the occupational
prestige score (0&ndash;100) of each person's current job. Parallel boxplots show:
'no' box 38&ndash;58 with median {@nomed@}; 'maybe' box 35&ndash;52 with median
{@maymed@}; 'yes' box 32&ndash;45 with median {@yesmed@} and an outlier at
75.</p>""",
    gf=r"""<p>The medians step down from {@nomed@} ('no') through {@maymed@}
('maybe') to {@yesmed@} ('yes'), so prestige and thinking about change are
associated: the lower the typical prestige of the current job, the more likely a
person is to be considering a move. One 'yes' respondent with a high-prestige
job (75) shows up as an outlier.</p>""",
    note=r"prestige compare",
    boxes=[
        dict(prompt="Median prestige for the 'no' group:", ta="nomed",
             generic="<p>The line in the 'no' box.</p>"),
        dict(prompt="Median for the 'maybe' group:", ta="maymed",
             generic="<p>The line in the 'maybe' box.</p>"),
        dict(prompt="Median for the 'yes' group:", ta="yesmed",
             generic="<p>The line in the 'yes' box.</p>"),
        dict(prompt="Which group has the highest typical prestige score?",
             kind="mc", ta="tacen", opts="cen_opts", wrong="3",
             generic="<p>Compare the three medians.</p>"),
        dict(prompt="Does there seem to be an association between prestige and "
                    "thinking of changing jobs?",
             kind="mc", ta="taassoc", opts="assoc_opts", wrong="2",
             generic="<p>Do the medians move systematically across the "
                     "groups?</p>"),
    ],
))
