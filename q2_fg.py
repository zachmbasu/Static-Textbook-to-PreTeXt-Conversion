"""Chapter 2, sections 2F (measures of spread) and 2G (the 68-95-99.7 rule).

All statistics on fixed data sets are computed by Maxima through
q2help.stats_block. The 2G questions are fully randomised: they are pure
arithmetic on a mean and standard deviation, so design-backwards randomisation
costs nothing and buys unlimited practice.
"""

from stackgen import Q, num, mcq, chain
from qhelp import nq
from q2_c import counts_q
from q2help import stats_block, mixed_q
from q_review import mc

EX2_FG = []
A = EX2_FG.append

CATS = [0.5, 0.9, 2.1, 2.3, 2.5, 2.8, 3.0, 3.0, 3.4, 3.9,
        3.9, 4.0, 4.4, 4.5, 4.8, 5.3, 5.7, 6.3, 6.4]

# ================================================================== 2F ======

A(nq(
    "nt2-19-range-cats",
    "Now try this 19 - Range from an ordered stem plot",
    design="The stem plot's key (1|2 = 1.2 kg) is the assessed detail: reading "
           "the leaves as whole numbers gives a range ten times too big.",
    vars=stats_block(CATS) + """
ta1 : float(rng);
w_nokey : float(10*rng);""",
    text=r"""<p>The weights of 19 cats are displayed in an ordered stem plot with
the key 1 | 2 = 1.2 kg; the smallest recorded weight is {@srt[1]@} kg and the
largest is {@srt[n]@} kg. Find the range of the weights.</p>""",
    gf=r"""\[ R = \text{largest} - \text{smallest} = {@srt[n]@} - {@srt[1]@}
   = {@ta1@} \text{ kg} \]
<p>The key matters: the leaves are tenths of a kilogram, not whole
kilograms.</p>""",
    note=r"range {@ta1@}",
    tol="0.05",
    misc=[("w_nokey", "<p>You have read the stem plot as whole numbers. The key "
                      "says 1 | 2 means 1.2 kg, so every value is in tenths.</p>",
           "ignoredkey")],
    generic="<p>Subtract the smallest value from the largest, using the key.</p>",
))

A(counts_q(
    "nt2-20-iqr-cats",
    "Now try this 20 - Interquartile range from a stem plot",
    design="n = 19 is odd, so the median must be omitted before halving -- the "
           "step this data set exists to force.",
    vars_=stats_block(CATS),
    stem=r"""<p>For the same 19 cat weights (key 1 | 2 = 1.2 kg), find the
interquartile range.</p>""",
    gf=r"""<p>With {@n@} values the median is the \(({@n@}+1)/2\)th value,
{@med@} kg. Omitting it leaves {@nlow@} values in each half.
\(Q_1\) is the median of the lower half, {@q1@} kg; \(Q_3\) is the median of the
upper half, {@q3@} kg. So</p>
\[ IQR = Q_3 - Q_1 = {@q3@} - {@q1@} = {@iqr@} \text{ kg} \]""",
    note=r"IQR {@iqr@}",
    boxes=[
        dict(prompt=r"\(Q_1\) (kg):", ta="q1", tol="0.05",
             generic="<p>The median of the lower half, after setting the overall "
                     "median aside.</p>"),
        dict(prompt=r"\(Q_3\) (kg):", ta="q3", tol="0.05",
             generic="<p>The median of the upper half.</p>"),
        dict(prompt="IQR (kg):", ta="iqr", tol="0.05",
             generic="<p>Subtract \\(Q_1\\) from \\(Q_3\\).</p>"),
    ],
))

A(counts_q(
    "nt2-21-sd-by-hand",
    "Now try this 21 - Standard deviation from the formula",
    design="Four small integers, as printed, so the squared-deviations table is "
           "genuinely by-hand. Negative deviations squaring to positives is the "
           "step the printed hint flags.",
    vars_=stats_block([0, 1, 3, 5]) + """
s2 : float(round(100*sdev)/100);""",
    stem=r"""<p>Use the formula
\( s = \sqrt{\dfrac{\sum (x-\bar{x})^2}{n-1}} \)
to calculate the standard deviation of the data set 0, 1, 3, 5. Give both answers
<strong>to two decimal places</strong>.</p>""",
    gf=r"""<p>First the mean: \(\bar{x} = {@mn@}\). The deviations are
\(x-\bar{x}\); squaring makes them all positive; their sum divided by \(n-1 = 3\)
and square-rooted gives \(s = {@s2@}\).</p>""",
    note=r"sd {@s2@}",
    boxes=[
        dict(prompt=r"\(\bar{x}\):", ta="mn", tol="0.005",
             generic="<p>Add the four values, divide by 4.</p>"),
        dict(prompt=r"\(s\):", ta="s2", tol="0.005",
             generic="<p>Table of deviations, square each, sum, divide by "
                     "\\(n-1\\), square root.</p>"),
    ],
))

A(counts_q(
    "ex2f-01-order-iqr",
    "Exercise 2F Q1 - Range and quartiles step by step",
    vars_=stats_block([1, 2, 1, 0, 2, 3, 1, 2, 6, 7]),
    stem=r"""<p>For the data set 1, 2, 1, 0, 2, 3, 1, 2, 6, 7: order the data, then
work through the five parts.</p>""",
    gf=r"""<p>Ordered: {#srt#}. Range \(= {@srt[n]@}-{@srt[1]@} = {@rng@}\).
The lower half's median is \(Q_1 = {@q1@}\) and the upper half's is
\(Q_3 = {@q3@}\), so \(IQR = {@iqr@}\).</p>""",
    note=r"IQR {@iqr@}",
    boxes=[
        dict(prompt="Range:", ta="rng", generic="<p>Largest minus smallest.</p>"),
        dict(prompt=r"\(Q_1\):", ta="q1", tol="0.05",
             generic="<p>The median of the lower half of the ordered data.</p>"),
        dict(prompt=r"\(Q_3\):", ta="q3", tol="0.05",
             generic="<p>The median of the upper half.</p>"),
        dict(prompt="IQR:", ta="iqr", tol="0.05",
             generic="<p>\\(Q_3 - Q_1\\).</p>"),
    ],
))

A(counts_q(
    "ex2f-02-sd-table",
    "Exercise 2F Q2 - Mean and standard deviation via a table",
    vars_=stats_block([1, 2, 3, 6]) + """
s2 : float(round(100*sdev)/100);""",
    stem=r"""<p>For the data set 1, 2, 3, 6, find the mean, and then use a table of
squared deviations to calculate the standard deviation
(<strong>two decimal places</strong>).</p>""",
    gf=r"""<p>\(\bar{x} = {@mn@}\); the squared deviations sum to
\(\sum(x-\bar{x})^2\), and \(s = \sqrt{\sum(x-\bar{x})^2/(n-1)} = {@s2@}\).</p>""",
    note=r"sd {@s2@}",
    boxes=[
        dict(prompt=r"\(\bar{x}\):", ta="mn", tol="0.005",
             generic="<p>Total divided by 4.</p>"),
        dict(prompt=r"\(s\):", ta="s2", tol="0.005",
             generic="<p>Square the deviations from the mean, sum, divide by 3, "
                     "square root.</p>"),
    ],
))

A(counts_q(
    "ex2f-03-iqr-range-sets",
    "Exercise 2F Q3 - IQR and range of an ordered data set",
    vars_=stats_block([2, 2, 5, 7, 9, 11, 12, 16, 23]),
    stem=r"""<p>Find, without using a calculator, the IQR and the range of the
ordered data set 2, 2, 5, 7, 9, 11, 12, 16, 23.</p>""",
    gf=r"""<p>{@n@} values: the median {@med@} is set aside, leaving {@nlow@} in
each half. \(Q_1 = {@q1@}\), \(Q_3 = {@q3@}\), so \(IQR = {@iqr@}\) and the range
is {@rng@}.</p>""",
    note=r"IQR {@iqr@}, range {@rng@}",
    boxes=[
        dict(prompt="IQR:", ta="iqr", tol="0.05",
             generic="<p>Set the median aside, then find the median of each "
                     "half.</p>"),
        dict(prompt="Range:", ta="rng",
             generic="<p>Largest minus smallest.</p>"),
    ],
))

A(counts_q(
    "ex2f-04-iqr-stems",
    "Exercise 2F Q4 - IQR from stem plots",
    vars_=stats_block([48, 49, 49, 50, 52, 57, 57, 58, 59, 59, 60, 67], "a_")
          + "\n" + stats_block([4, 17, 19, 20, 21, 22, 24, 25, 26, 26, 27, 27,
                                28, 30, 30, 31, 31, 33, 33, 34, 37, 40, 41, 46],
                               "b_"),
    stem=r"""<p>Without a calculator, determine the IQR for the two data sets shown
in stem plots earlier: monthly rainfall (mm, {@a_n@} values) and battery time
(hours, {@b_n@} values).</p>""",
    gf=r"""<p>Rainfall: \(Q_1 = {@a_q1@}\), \(Q_3 = {@a_q3@}\), IQR = {@a_iqr@} mm.
Battery: \(Q_1 = {@b_q1@}\), \(Q_3 = {@b_q3@}\), IQR = {@b_iqr@} hours.</p>""",
    note=r"IQRs {@a_iqr@}, {@b_iqr@}",
    boxes=[
        dict(prompt="IQR of the rainfall data (mm):", ta="a_iqr", tol="0.05",
             generic="<p>Count leaves to the quartile positions.</p>"),
        dict(prompt="IQR of the battery data (hours):", ta="b_iqr", tol="0.05",
             generic="<p>Count leaves to the quartile positions.</p>"),
    ],
))

A(counts_q(
    "ex2f-05-dotplot-quartiles",
    "Exercise 2F Q5 - Median and quartiles from a dot plot",
    vars_="""f0 : [2, 3, 3, 2, 1, 3, 2, 1, 1, 1, 1];   /* values 0..10 */
mk(fr, st) := apply(append, makelist(makelist(st+i-1, j, 1, fr[i]), i, 1, length(fr)));
""" + stats_block("mk(f0, 0)"),
    stem=r"""<p>A dot plot over the values 0 to 10 has stacks of {#f0#} dots
respectively ({@n@} values). Without a calculator, find the median and the
quartiles.</p>""",
    gf=r"""<p>Counting dots in order: \(Q_1 = {@q1@}\), \(M = {@med@}\),
\(Q_3 = {@q3@}\).</p>""",
    note=r"M {@med@}",
    boxes=[
        dict(prompt=r"\(Q_1\):", ta="q1", tol="0.05",
             generic="<p>The median of the lower half of the dots.</p>"),
        dict(prompt="Median:", ta="med", tol="0.05",
             generic="<p>Count in to the middle dot(s).</p>"),
        dict(prompt=r"\(Q_3\):", ta="q3", tol="0.05",
             generic="<p>The median of the upper half.</p>"),
    ],
))

A(counts_q(
    "ex2f-06-cans",
    "Exercise 2F Q6 - Summary statistics for soft-drink volumes",
    vars_=stats_block([357, 375, 366, 360, 371, 363, 351, 369,
                       358, 382, 367, 372, 360, 375, 356, 371]) + """
mn1 : float(round(10*mn)/10);
s1 : float(round(10*sdev)/10);""",
    stem=r"""<p>A can of soft drink is advertised as containing 375 mL. A sample of
{@n@} cans gave the contents (mL): 357, 375, 366, 360, 371, 363, 351, 369, 358,
382, 367, 372, 360, 375, 356, 371. Find each statistic
<strong>to one decimal place</strong>.</p>""",
    gf=r"""\[ \bar{x} = {@mn1@}, \quad s = {@s1@}, \quad M = {@med@}, \quad
   IQR = {@iqr@}, \quad R = {@rng@} \]
<p>Note that the median and both quartiles sit below the advertised 375 mL.</p>""",
    note=r"mean {@mn1@}",
    boxes=[
        dict(prompt=r"\(\bar{x}\) (mL):", ta="mn1", tol="0.05",
             generic="<p>Total divided by {@n@}.</p>"),
        dict(prompt=r"\(s\) (mL):", ta="s1", tol="0.05",
             generic="<p>Use the standard-deviation formula or a calculator.</p>"),
        dict(prompt="Median (mL):", ta="med", tol="0.05",
             generic="<p>Average of the two middle ordered values.</p>"),
        dict(prompt="IQR (mL):", ta="iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\) using the split-halves method.</p>"),
        dict(prompt="Range (mL):", ta="rng",
             generic="<p>Largest minus smallest.</p>"),
    ],
))

A(counts_q(
    "ex2f-07-cholesterol",
    "Exercise 2F Q7 - Summary statistics for serum cholesterol",
    vars_=stats_block([231, 159, 203, 304, 248, 238, 209, 193, 225,
                       190, 192, 209, 161, 206, 224, 276, 196, 189]) + """
mn1 : float(round(10*mn)/10);
s1 : float(round(10*sdev)/10);""",
    stem=r"""<p>The serum cholesterol levels for a sample of {@n@} people are: 231,
159, 203, 304, 248, 238, 209, 193, 225, 190, 192, 209, 161, 206, 224, 276, 196,
189. Find each statistic <strong>to one decimal place</strong>.</p>""",
    gf=r"""\[ \bar{x} = {@mn1@}, \quad s = {@s1@}, \quad M = {@med@}, \quad
   IQR = {@iqr@}, \quad R = {@rng@} \]""",
    note=r"chol mean {@mn1@}",
    boxes=[
        dict(prompt=r"\(\bar{x}\):", ta="mn1", tol="0.05",
             generic="<p>Total divided by {@n@}.</p>"),
        dict(prompt=r"\(s\):", ta="s1", tol="0.05",
             generic="<p>Standard-deviation formula.</p>"),
        dict(prompt="Median:", ta="med", tol="0.05",
             generic="<p>Average the middle pair of the ordered data.</p>"),
        dict(prompt="IQR:", ta="iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
        dict(prompt="Range:", ta="rng",
             generic="<p>Largest minus smallest.</p>"),
    ],
))

A(counts_q(
    "ex2f-08-dotplot-spread",
    "Exercise 2F Q8 - Range, IQR and standard deviation from a dot plot",
    vars_="""f0 : [1, 1, 0, 2, 3, 5, 4, 2, 1, 1];    /* values 12..21 */
mk(fr, st) := apply(append, makelist(makelist(st+i-1, j, 1, fr[i]), i, 1, length(fr)));
""" + stats_block("mk(f0, 12)") + """
s1 : float(round(10*sdev)/10);""",
    stem=r"""<p>For the dot plot over 12 to 21 with stacks {#f0#} ({@n@} values),
find the range, the interquartile range, and the standard deviation
(<strong>one decimal place</strong>).</p>""",
    gf=r"""\[ R = {@rng@}, \qquad IQR = {@iqr@}, \qquad s = {@s1@} \]""",
    note=r"IQR {@iqr@}",
    boxes=[
        dict(prompt="Range:", ta="rng",
             generic="<p>Largest minus smallest dot value.</p>"),
        dict(prompt="IQR:", ta="iqr", tol="0.05",
             generic="<p>Quartiles by counting dots.</p>"),
        dict(prompt=r"\(s\):", ta="s1", tol="0.05",
             generic="<p>Standard-deviation formula on the {@n@} values.</p>"),
    ],
))

A(counts_q(
    "ex2f-09-birth-weights",
    "Exercise 2F Q9 - Summary statistics for birth weights",
    vars_=stats_block([2.1, 2.5, 2.7, 2.9, 2.9, 3.1, 3.3, 3.3, 3.4, 3.4,
                       3.5, 3.6, 3.7, 3.7, 3.9, 4.1, 4.2, 4.2, 4.3, 4.5]) + """
mn1 : float(round(100*mn)/100);
s1 : float(round(100*sdev)/100);""",
    stem=r"""<p>Twenty babies were born at a local hospital one weekend; a stem plot
(key 3 | 6 = 3.6 kg) records their birth weights, from {@srt[1]@} kg to
{@srt[n]@} kg. Find the mean and standard deviation
(<strong>two decimal places</strong>), and the median, IQR and range.</p>""",
    gf=r"""\[ \bar{x} = {@mn1@}, \quad s = {@s1@}, \quad M = {@med@}, \quad
   IQR = {@iqr@}, \quad R = {@rng@} \text{ (all kg)} \]""",
    note=r"bw mean {@mn1@}",
    boxes=[
        dict(prompt=r"\(\bar{x}\) (kg):", ta="mn1", tol="0.005",
             generic="<p>Total divided by 20, using the key.</p>"),
        dict(prompt=r"\(s\) (kg):", ta="s1", tol="0.005",
             generic="<p>Standard-deviation formula.</p>"),
        dict(prompt="Median (kg):", ta="med", tol="0.05",
             generic="<p>Average of the 10th and 11th ordered weights.</p>"),
        dict(prompt="IQR (kg):", ta="iqr", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
        dict(prompt="Range (kg):", ta="rng", tol="0.05",
             generic="<p>Largest minus smallest.</p>"),
    ],
))

A(mixed_q(
    "ex2f-10-error-effect",
    "Exercise 2F Q10 - How one wrong value moves each statistic",
    design="The printed transcription slip (6.0 typed as 60) is recomputed on "
           "both versions of the data, so the comparison -- mean and SD wrecked, "
           "median and IQR barely moved -- is the student's own numbers.",
    vars_=stats_block([7.3, 8.3, 5.9, 7.4, 6.2, 7.4, 5.8, 6.1, 6.0], "a_")
          + "\n" + stats_block([7.3, 8.3, 5.9, 7.4, 6.2, 7.4, 5.8, 6.1, 60], "b_") + """
a_m1 : float(round(100*a_mn)/100);
b_m1 : float(round(100*b_mn)/100);
tachoice : 1;
opts : [[1, true, "the mean and standard deviation changed greatly; the median and IQR barely moved"],
        [2, false, "all four statistics changed greatly"],
        [3, false, "the median and IQR changed greatly; the mean and standard deviation barely moved"],
        [4, false, "none of the statistics changed"]];""",
    stem=r"""<p>A student's chemistry results were 7.3, 8.3, 5.9, 7.4, 6.2, 7.4,
5.8, 6.1, 6.0 &mdash; but transcribing them he wrote the last value as 60.</p>""",
    gf=r"""<p>Correct data: \(\bar{x} = {@a_m1@}\), \(M = {@a_med@}\).
With the error: \(\bar{x} = {@b_m1@}\), \(M = {@b_med@}\).</p>
<p>The mean is built from the total, so one wild value drags it far off; the
median only cares about the middle of the ordered list, so it barely moves. This
is the whole case for median-and-IQR summaries when outliers are possible.</p>""",
    note=r"error effect",
    boxes=[
        dict(prompt="Mean of the correct results (two decimal places):",
             ta="a_m1", tol="0.005", generic="<p>Total over 9.</p>"),
        dict(prompt="Median of the correct results:", ta="a_med", tol="0.05",
             generic="<p>The 5th ordered value.</p>"),
        dict(prompt="Mean with the transcription error:", ta="b_m1", tol="0.005",
             generic="<p>Replace 6.0 by 60 and re-total.</p>"),
        dict(prompt="Median with the transcription error:", ta="b_med", tol="0.05",
             generic="<p>Re-order and take the 5th value.</p>"),
        dict(prompt="Which statement describes the effect of the error?",
             kind="mc", ta="tachoice", opts="opts", wrong="3",
             generic="<p>Compare your four numbers above.</p>"),
    ],
))

# ================================================================== 2G ======
# All randomised: mean/sd chosen so every bound is exact.

def rule_q(label, name, context, unit, mrange, srange, parts, design=""):
    """A 68-95-99.7 question: mean/sd randomised, bounds computed."""
    vars_ = f"""m0 : {mrange};
s0 : {srange};
lo1 : float(m0-s0);   hi1 : float(m0+s0);
lo2 : float(m0-2*s0); hi2 : float(m0+2*s0);
lo3 : float(m0-3*s0); hi3 : float(m0+3*s0);"""
    return counts_q(label, name, vars_,
        stem=(f"<p>{context} The distribution is approximately symmetric and "
              "bell-shaped, with a mean of {@m0@}" + unit +
              " and a standard deviation of {@s0@}" + unit + ".</p>"),
        gf=(r"""<p>The 68&ndash;95&ndash;99.7% rule: about 68% of values lie within
one standard deviation of the mean, 95% within two, and 99.7% within three. The
intervals here are \(({@lo1@},\ {@hi1@})\), \(({@lo2@},\ {@hi2@})\) and
\(({@lo3@},\ {@hi3@})\).</p>"""),
        note=r"m {@m0@}, s {@s0@}", boxes=parts, design=design)


A(rule_q(
    "ex2g-01-intervals",
    "Exercise 2G Q1 - Intervals one, two and three SDs either side of the mean",
    "A large data set is summarised.", "", "float((170+rand(230))/10)",
    "float((15+rand(40))/10)",
    [dict(prompt="One SD either side of the mean: interval from", ta="lo1",
          tol="0.005", generic="<p>Mean minus one SD.</p>"),
     dict(prompt="to", ta="hi1", tol="0.005",
          generic="<p>Mean plus one SD.</p>"),
     dict(prompt="Two SDs either side: from", ta="lo2", tol="0.005",
          generic="<p>Mean minus two SDs.</p>"),
     dict(prompt="to", ta="hi2", tol="0.005",
          generic="<p>Mean plus two SDs.</p>"),
     dict(prompt="Three SDs either side: from", ta="lo3", tol="0.005",
          generic="<p>Mean minus three SDs.</p>"),
     dict(prompt="to", ta="hi3", tol="0.005",
          generic="<p>Mean plus three SDs.</p>")],
    design="Randomised drill on the interval arithmetic that everything else in "
           "2G rests on.",
))

A(rule_q(
    "ex2g-02-intervals-large",
    "Exercise 2G Q2 - The same intervals with larger numbers",
    "A large data set of larger values is summarised.", "",
    "float((3000+rand(4000))/10)", "float((300+rand(500))/10)",
    [dict(prompt="One SD either side: from", ta="lo1", tol="0.05",
          generic="<p>Mean minus one SD.</p>"),
     dict(prompt="to", ta="hi1", tol="0.05", generic="<p>Mean plus one SD.</p>"),
     dict(prompt="Two SDs either side: from", ta="lo2", tol="0.05",
          generic="<p>Mean minus two SDs.</p>"),
     dict(prompt="to", ta="hi2", tol="0.05", generic="<p>Mean plus two SDs.</p>"),
     dict(prompt="Three SDs either side: from", ta="lo3", tol="0.05",
          generic="<p>Mean minus three SDs.</p>"),
     dict(prompt="to", ta="hi3", tol="0.05",
          generic="<p>Mean plus three SDs.</p>")],
))


def pct_q(label, name, context, unit, mexpr, sexpr, k1, k2, design=""):
    """Asks the percentage inside the k1-SD and k2-SD intervals."""
    pcts = {1: "68", 2: "95", 3: "99.7"}
    vars_ = f"""m0 : {mexpr};
s0 : {sexpr};
a1 : float(m0-{k1}*s0);  b1 : float(m0+{k1}*s0);
a2 : float(m0-{k2}*s0);  b2 : float(m0+{k2}*s0);
p1 : {pcts[k1]};  p2 : {pcts[k2]};"""
    return counts_q(label, name, vars_,
        stem=(f"<p>{context} is approximately symmetric and bell-shaped, with a "
              "mean of {@m0@}" + unit + " and a standard deviation of {@s0@}"
              + unit + ".</p>"),
        gf=(f"<p>The interval ({{@a1@}}, {{@b1@}}) is {k1} SD(s) either side of "
            f"the mean, so about {{@p1@}}% of values lie there; "
            f"({{@a2@}}, {{@b2@}}) is {k2} SD(s) either side, so about "
            "{@p2@}%.</p>"),
        note=r"m {@m0@} s {@s0@}",
        boxes=[
            dict(prompt="Approximately what percentage of values lie between "
                        "{@a1@} and {@b1@}?", ta="p1", suffix=" %",
                 generic="<p>How many SDs from the mean are these bounds?</p>"),
            dict(prompt="Approximately what percentage lie between {@a2@} and "
                        "{@b2@}?", ta="p2", suffix=" %",
                 generic="<p>How many SDs from the mean are these bounds?</p>"),
        ], design=design)


A(pct_q("ex2g-03-heights",
        "Exercise 2G Q3 - Percentages of heights in given intervals",
        "The distribution of female heights in a certain country", " cm",
        "155+rand(15)", "6+rand(4)", 2, 3,
        design="Randomised; the bounds are stated as numbers, so the student "
               "must recognise how many SDs they are from the mean."))

A(pct_q("ex2g-04-iq",
        "Exercise 2G Q4 - Percentages of IQ scores in given intervals",
        "The distribution of IQ scores in a certain country", "",
        "100", "10+5*rand(2)", 3, 2))

A(pct_q("ex2g-05-eggs",
        "Exercise 2G Q5 - Percentages of egg weights in given intervals",
        "The distribution of the weights of eggs from a farm", " g",
        "55+rand(10)", "2+rand(3)", 1, 3))

A(pct_q("ex2g-06-puzzle",
        "Exercise 2G Q6 - Percentages of puzzle times in given intervals",
        "The distribution of times taken to solve a puzzle", " seconds",
        "20+rand(10)", "3+rand(4)", 1, 2))

A(counts_q(
    "ex2g-07-bottle",
    "Exercise 2G Q7 - The interval containing 95% of bottles",
    design="Reverse direction: the percentage is given and the bounds are asked "
           "for. Millilitre SD against a litre mean adds the unit care.",
    vars_="""s0 : 2+rand(4);              /* mL */
a0 : float(1 - 2*s0/1000);
b0 : float(1 + 2*s0/1000);""",
    stem=r"""<p>The volume of soft drink in a 1 litre bottle is approximately
symmetric and bell-shaped, with a mean of 1.0 litre and a standard deviation of
{@s0@} mL. If approximately 95% of bottles contain between \(a\) and \(b\)
litres, find \(a\) and \(b\).</p>""",
    gf=r"""<p>95% corresponds to two SDs either side of the mean. Two SDs is
\(2\times{@s0@} = {@2*s0@}\) mL \(= {@2*s0/1000@}\) L, so
\(a = {@a0@}\) L and \(b = {@b0@}\) L. The SD must be converted to litres before
adding and subtracting.</p>""",
    note=r"s {@s0@} mL",
    boxes=[
        dict(prompt=r"\(a\) (litres):", ta="a0", tol="0.0005",
             generic="<p>Mean minus two SDs, in litres.</p>"),
        dict(prompt=r"\(b\) (litres):", ta="b0", tol="0.0005",
             generic="<p>Mean plus two SDs, in litres.</p>"),
    ],
))

A(counts_q(
    "ex2g-08-salaries",
    "Exercise 2G Q8 - Salary intervals for 95% and 99.7%",
    vars_="""m0 : 1000*(80+rand(25));
s0 : 500*(30+rand(20));
a0 : float(m0-2*s0);  b0 : float(m0+2*s0);
c0 : float(m0-3*s0);  d0 : float(m0+3*s0);""",
    stem=r"""<p>The distribution of salaries in a certain country is approximately
symmetric and bell-shaped, with a mean of \${@m0@} per year and a standard
deviation of \${@s0@}.</p>""",
    gf=r"""<p>95% lies within two SDs: \((\${@a0@},\ \${@b0@})\).
99.7% lies within three: \((\${@c0@},\ \${@d0@})\).</p>""",
    note=r"m {@m0@}",
    boxes=[
        dict(prompt=r"95% of salaries lie between \(a\) =", ta="a0", prefix="$ ",
             tol="1", generic="<p>Mean minus two SDs.</p>"),
        dict(prompt=r"and \(b\) =", ta="b0", prefix="$ ", tol="1",
             generic="<p>Mean plus two SDs.</p>"),
        dict(prompt=r"99.7% lie between \(c\) =", ta="c0", prefix="$ ", tol="1",
             generic="<p>Mean minus three SDs.</p>"),
        dict(prompt=r"and \(d\) =", ta="d0", prefix="$ ", tol="1",
             generic="<p>Mean plus three SDs.</p>"),
    ],
))

A(counts_q(
    "ex2g-09-exercise-hours",
    "Exercise 2G Q9 - Combining the bands of the rule",
    design="The last part needs a band between +1 SD and +2 SD, which is "
           "(95-68)/2 = 13.5% -- the first question that cannot be answered by "
           "quoting 68, 95 or 99.7 directly. The common wrong answer 27 "
           "(forgetting to halve) is diagnosed.",
    vars_="""m0 : float((55+rand(25))/10);
s0 : float((12+rand(6))/10);
a0 : float(m0-2*s0);  b0 : float(m0+2*s0);
c0 : float(m0-3*s0);  d0 : float(m0+3*s0);
e0 : m0;
band_lo : float(m0+s0);
band_hi : float(m0+2*s0);
pband : 13.5;""",
    stem=r"""<p>The number of hours of exercise per week in a certain country is
approximately symmetric and bell-shaped, with a mean of {@m0@} hours and a
standard deviation of {@s0@} hours.</p>""",
    gf=r"""<p>95%: \(({@a0@},\ {@b0@})\); 99.7%: \(({@c0@},\ {@d0@})\). In a
symmetric distribution, half the values exceed the mean, so 50% exercise more
than {@e0@} hours.</p>
<p>Between {@band_lo@} and {@band_hi@} hours is the band from +1 SD to +2 SD.
Within 2 SDs is 95%, within 1 SD is 68%; the difference, 27%, is split equally
between the two sides, so one side holds \(27/2 = 13.5\%\).</p>""",
    note=r"m {@m0@} s {@s0@}",
    boxes=[
        dict(prompt=r"95% exercise between \(a\) =", ta="a0", tol="0.005",
             generic="<p>Mean minus two SDs.</p>"),
        dict(prompt=r"and \(b\) =", ta="b0", tol="0.005",
             generic="<p>Mean plus two SDs.</p>"),
        dict(prompt=r"99.7% exercise between \(c\) =", ta="c0", tol="0.005",
             generic="<p>Mean minus three SDs.</p>"),
        dict(prompt=r"and \(d\) =", ta="d0", tol="0.005",
             generic="<p>Mean plus three SDs.</p>"),
        dict(prompt=r"50% exercise for more than \(e\) =", ta="e0", tol="0.005",
             generic="<p>In a symmetric distribution the mean is also the "
                     "median.</p>"),
        dict(prompt="Approximately what percentage exercise between {@band_lo@} "
                    "and {@band_hi@} hours?", ta="pband", suffix=" %",
             tol="0.05",
             misc=[("27", "<p>27% is the total in <em>both</em> tails between "
                          "1 and 2 SDs. This band is on one side only, so halve "
                          "it.</p>", "forgothalf")],
             generic="<p>Subtract the 68% band from the 95% band, then take one "
                     "side.</p>"),
    ],
))
