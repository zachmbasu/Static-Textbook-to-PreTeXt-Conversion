"""Chapter 2 Review: multiple-choice, short-answer and written-response.

The printed multiple-choice items share stimuli (one histogram serves Q5-8, one
data set serves Q9-11, one boxplot serves Q15-18, and so on), so each stimulus
group becomes ONE multi-part STACK question rather than several near-empty ones.
The written-response items keep their machine-markable spine: completing tables,
reading percentages, and the fill-in-the-blanks summary report of WR3 -- the
free-prose reporting itself stays a classroom task.
"""

from stackgen import Q, num, mcq, chain
from qhelp import nq
from q2_c import counts_q
from q2help import stats_block, mixed_q
from q_review import mc

RV2 = []
A = RV2.append

# ------------------------------------------------------- multiple choice ----

A(mc(
    "rev2-mc-01-data-type",
    "Review MC Q1 - The type of data an exercise survey generates",
    vars="""ta1 : 4;
opts : [[1, false, "a variable"], [2, false, "numerical"], [3, false, "nominal"],
        [4, true, "ordinal"], [5, false, "discrete"]];""",
    text=r"""<p>In a survey, people indicated how much they exercised by choosing
one of the options never, seldom, sometimes or regularly. The type of data
generated is:</p>""",
    gf=r"""<p>The responses are categories, so the data is categorical &mdash; and
the categories have a natural order from never up to regularly, which makes it
<em>ordinal</em>. Nominal categories, by contrast, are names with no order.</p>""",
    note=r"ordinal",
    feedback=[("3", "<p>Nominal would mean the categories are mere names. These "
                    "four can be ranked from least to most exercise.</p>")],
))

A(mc(
    "rev2-mc-02-barchart-variable",
    "Review MC Q2 - When a bar chart is the appropriate display",
    vars="""ta1 : 4;
opts : [[1, false, "weight (kg)"], [2, false, "age (years)"],
        [3, false, "distance between towns (km)"], [4, true, "hair colour"],
        [5, false, "reaction time (seconds)"]];""",
    text=r"""<p>For which of the following variables is a bar chart an appropriate
display?</p>""",
    gf=r"""<p>A bar chart displays a <em>categorical</em> variable. Hair colour is
the only categorical variable in the list; the other four are numerical and call
for a histogram or similar numerical display.</p>""",
    note=r"bar chart -> categorical",
    feedback=[],
))

A(mc(
    "rev2-mc-03-histogram-variable",
    "Review MC Q3 - When a histogram is the appropriate display",
    vars="""ta1 : 3;
opts : [[1, false, "hair colour"], [2, false, "sex (male, female)"],
        [3, true, "distance between towns (km)"], [4, false, "postcode"],
        [5, false, "weight recorded as low, average or high"]];""",
    text=r"""<p>For which of the following variables is a histogram an appropriate
display?</p>""",
    gf=r"""<p>A histogram displays a <em>numerical</em> variable. Distance is
numerical; hair colour and sex are categorical, a postcode is a label despite
being made of digits, and weight recorded as low/average/high has been turned
into ordered categories.</p>""",
    note=r"histogram -> numerical",
    feedback=[("4", "<p>A postcode is made of digits, but arithmetic on postcodes "
                    "is meaningless: it is a nominal label.</p>")],
))

A(mc(
    "rev2-mc-04-sunlight-growth",
    "Review MC Q4 - Classifying two experimental variables",
    vars="""ta1 : 3;
opts : [[1, false, "both ordinal variables"],
        [2, false, "numerical and ordinal respectively"],
        [3, true, "ordinal and numerical respectively"],
        [4, false, "ordinal and nominal respectively"],
        [5, false, "both numerical"]];""",
    text=r"""<p>Researchers exposed groups of plants to three levels of daily
sunlight (3&ndash;5 hours, 6&ndash;8 hours, 9&ndash;11 hours) and measured each
plant's growth in centimetres after three months. The variables <em>level of
sunlight</em> and <em>growth</em> are:</p>""",
    gf=r"""<p>Sunlight was recorded in three ordered bands &mdash; ordered
categories, so ordinal. Growth is a measurement in centimetres, so numerical.
How a variable was <em>recorded</em>, not what it measures underneath, decides
its type.</p>""",
    note=r"ordinal + numerical",
    feedback=[],
))

A(counts_q(
    "rev2-mc-05to08-hours-histogram",
    "Review MC Q5-8 - Reading a percentage frequency histogram",
    design="The four printed items share one histogram, so they become one "
           "four-part question. The percentage table is stated outright; the "
           "work is reading it cumulatively.",
    vars_="""p0 : [1, 5, 31, 39, 13, 8, 3];   /* 10-20, ..., 70-80 */
under30 : p0[1]+p0[2];
modal_lo : 40;
med_lo : 40;""",
    stem=r"""<p>The hours worked per week by the employees of a large company are
shown in a percentage frequency histogram over the intervals 10&ndash;20,
20&ndash;30, &#8230;, 70&ndash;80, with column heights (in %) of {#p0#}
respectively.</p>""",
    gf=r"""<p>The 20&ndash;30 column reads {@p0[2]@}%. Below 30 is the first two
columns, {@under30@}%. The tallest column, {@p0[4]@}%, starts at {@modal_lo@},
making 40&ndash;50 the modal interval. Accumulating, the percentages reach
{@p0[1]+p0[2]+p0[3]@}% by 40 and pass 50% inside the 40&ndash;50 interval, so the
median also lies in the interval starting at {@med_lo@}.</p>""",
    note=r"pct histogram",
    boxes=[
        dict(prompt="What percentage of employees work from 20 to less than 30 "
                    "hours per week?", ta="p0[2]", suffix=" %",
             generic="<p>Read the second column.</p>"),
        dict(prompt="What percentage work less than 30 hours?", ta="under30",
             suffix=" %",
             generic="<p>Add the columns below 30.</p>"),
        dict(prompt="The modal interval starts at:", ta="modal_lo",
             generic="<p>The tallest column.</p>"),
        dict(prompt="The interval containing the median number of hours starts "
                    "at:", ta="med_lo",
             generic="<p>Accumulate the percentages until they pass 50%.</p>"),
    ],
))

A(counts_q(
    "rev2-mc-09to11-meetings",
    "Review MC Q9-11 - Range, median and IQR of meeting counts",
    vars_=stats_block([1, 1, 2, 3, 4, 5, 5, 6, 7, 9, 10, 12, 14, 14, 16, 22, 23, 44]),
    stem=r"""<p>A group of {@n@} employees recorded the number of meetings they had
attended in the last month: 1, 1, 2, 3, 4, 5, 5, 6, 7, 9, 10, 12, 14, 14, 16, 22,
23, 44.</p>""",
    gf=r"""\[ R = {@srt[n]@}-{@srt[1]@} = {@rng@}, \qquad M = {@med@}, \qquad
   IQR = {@q3@}-{@q1@} = {@iqr@} \]""",
    note=r"meetings stats",
    boxes=[
        dict(prompt="The range of the number of meetings is:", ta="rng",
             generic="<p>Largest minus smallest.</p>"),
        dict(prompt="The median number of meetings is:", ta="med", tol="0.05",
             generic="<p>Average the two middle ordered values.</p>"),
        dict(prompt="The IQR of the number of meetings is:", ta="iqr", tol="0.05",
             generic="<p>Quartiles by the split-halves method.</p>"),
    ],
))

A(counts_q(
    "rev2-mc-12-heights-mean-sd",
    "Review MC Q12 - Mean and standard deviation of six heights",
    vars_=stats_block([178.1, 185.6, 173.3, 193.4, 183.1, 193.0]) + """
mn1 : float(round(10*mn)/10);
s1 : float(round(10*sdev)/10);""",
    stem=r"""<p>The heights of six basketball players, in cm, are: 178.1, 185.6,
173.3, 193.4, 183.1, 193.0. Find the mean and the standard deviation, each
<strong>to one decimal place</strong>.</p>""",
    gf=r"""\[ \bar{x} = {@mn1@} \text{ cm}, \qquad s = {@s1@} \text{ cm} \]""",
    note=r"heights mean sd",
    boxes=[
        dict(prompt=r"\(\bar{x}\) (cm):", ta="mn1", tol="0.05",
             generic="<p>Total over 6.</p>"),
        dict(prompt=r"\(s\) (cm):", ta="s1", tol="0.05",
             generic="<p>The sample standard-deviation formula.</p>"),
    ],
))

A(counts_q(
    "rev2-mc-13to14-dotplot",
    "Review MC Q13-14 - Reading a dot plot of test scores",
    vars_="""f56 : 3;
tot : 20;
inband : 18;
pband : float(100*inband/tot);""",
    stem=r"""<p>A dot plot shows the mathematics test scores of {@tot@} students on
a scale from 32 to 88. The stack above 56 holds {@f56@} dots, and {@inband@} of
the {@tot@} dots lie between 40 and 80.</p>""",
    gf=r"""<p>The number scoring 56 is the height of that stack, {@f56@}. Between
40 and 80: \({@inband@}/{@tot@}\times 100 = {@pband@}\%\).</p>""",
    note=r"dotplot read",
    boxes=[
        dict(prompt="How many students scored 56?", ta="f56",
             generic="<p>Count the dots in that stack.</p>"),
        dict(prompt="What percentage scored between 40 and 80?", ta="pband",
             suffix=" %", tol="0.5",
             generic="<p>Count the dots in the band and divide by {@tot@}.</p>"),
    ],
))

A(counts_q(
    "rev2-mc-15to18-boxplot-years",
    "Review MC Q15-18 - Reading a boxplot of years at an address",
    design="The four printed items share one boxplot; the outlier is included in "
           "the range, which is the deliberate trap in the first part.",
    vars_="""mn0 : 0; q1v : 5; mv : 9; q3v : 15; whisk : 30; outv : 47;
rng0 : outv-mn0;
iqr0 : q3v-q1v;""",
    stem=r"""<p>The number of years people have lived at their current address is
summarised in a boxplot: whiskers from {@mn0@} to {@whisk@}, box from {@q1v@} to
{@q3v@} with the median line at {@mv@}, and one outlier at {@outv@}.</p>""",
    gf=r"""<p>The range runs to the largest <em>value</em>, outlier included:
\({@outv@}-{@mn0@} = {@rng0@}\). Median {@mv@}; \(IQR = {@q3v@}-{@q1v@} =
{@iqr0@}\). More than {@q3v@} years is beyond \(Q_3\): 25%.</p>""",
    note=r"years boxplot",
    boxes=[
        dict(prompt="The range is closest to:", ta="rng0",
             misc=[("ev(whisk-mn0,simp)",
                    "<p>The whisker stops at the largest non-outlier, but the "
                    "range uses the largest <em>data value</em> &mdash; the "
                    "outlier counts.</p>", "whiskeronly")],
             generic="<p>Largest data value minus smallest, outliers "
                     "included.</p>"),
        dict(prompt="The median number of years is:", ta="mv",
             generic="<p>The line inside the box.</p>"),
        dict(prompt="The IQR is:", ta="iqr0",
             generic="<p>The width of the box.</p>"),
        dict(prompt="The percentage who have lived there more than {@q3v@} years "
                    "is closest to:", ta="25", suffix=" %",
             generic="<p>{@q3v@} is \\(Q_3\\).</p>"),
    ],
))

A(counts_q(
    "rev2-mc-19to20-normal",
    "Review MC Q19-20 - Applying the 68-95-99.7 rule to exam marks",
    design="Randomised mean and SD; the two printed items become the two "
           "directions of the rule (interval to percentage, then percentage to "
           "interval).",
    vars_="""m0 : 55+rand(20);
s0 : 5+rand(6);
a2 : float(m0-2*s0);  b2 : float(m0+2*s0);
a3 : float(m0-3*s0);  b3 : float(m0+3*s0);""",
    stem=r"""<p>The distribution of marks on an examination is approximately
symmetric and bell-shaped, with a mean of {@m0@} and a standard deviation of
{@s0@}.</p>""",
    gf=r"""<p>{@a2@} and {@b2@} are two SDs either side of the mean, so about 95%
of students score between them. For 99.7%, go three SDs either side: from
{@a3@} to {@b3@}.</p>""",
    note=r"m {@m0@} s {@s0@}",
    boxes=[
        dict(prompt="Approximately what percentage of students score between "
                    "{@a2@} and {@b2@}?", ta="95", suffix=" %",
             generic="<p>How many SDs from the mean are these bounds?</p>"),
        dict(prompt=r"If 99.7% of students score between \(a\) and \(b\), then "
                    r"\(a\) =", ta="a3", tol="0.05",
             generic="<p>Mean minus three SDs.</p>"),
        dict(prompt=r"and \(b\) =", ta="b3", tol="0.05",
             generic="<p>Mean plus three SDs.</p>"),
    ],
))

A(mixed_q(
    "rev2-mc-21to23-companies",
    "Review MC Q21-23 - Comparing salaries at three companies",
    vars_="""c1q1 : 85; c1m : 97; c1q3 : 110;
c2q1 : 78; c2m : 90; c2q3 : 100;
c3q1 : 75; c3m : 82; c3q3 : 90;
talow : 3; tawide : 1;
low_opts : [[1, false, "company 1"], [2, false, "company 2"],
            [3, true, "company 3"]];
wide_opts : [[1, true, "company 1"], [2, false, "company 2"],
             [3, false, "company 3"]];""",
    stem=r"""<p>Annual pay at three large companies is summarised in parallel
boxplots (all values in thousands of dollars): company 1 box
{@c1q1@}&ndash;{@c1q3@} with median {@c1m@}; company 2 box
{@c2q1@}&ndash;{@c2q3@} with median {@c2m@}; company 3 box
{@c3q1@}&ndash;{@c3q3@} with median {@c3m@}.</p>""",
    gf=r"""<p>Lowest median: company 3 ({@c3m@}). Largest IQR: company 1
({@c1q3@}-{@c1q1@} = {@c1q3-c1q1@}, against {@c2q3-c2q1@} and {@c3q3-c3q1@}).
And since \${@c2q3@}k is company 2's \(Q_3\), 75% of its workers earn less than
\$100&#8201;000.</p>""",
    note=r"companies boxplots",
    boxes=[
        dict(prompt="Which company has the lowest median wage?",
             kind="mc", ta="talow", opts="low_opts", wrong="1",
             generic="<p>Compare the three median lines.</p>"),
        dict(prompt="Which company has the largest spread (IQR) in wages?",
             kind="mc", ta="tawide", opts="wide_opts", wrong="3",
             generic="<p>Compare the three box widths.</p>"),
        dict(prompt="What percentage of company 2's workers earn less than "
                    "$100&#8201;000?", ta="75", suffix=" %",
             generic="<p>\\$100k is company 2's \\(Q_3\\).</p>"),
    ],
))

# ---------------------------------------------------------- short answer ----

A(mixed_q(
    "rev2-sa-01-classify",
    "Review SA Q1 - Classifying two data situations",
    vars_="""ta_a : 3; ta_b : 2;
type_opts_a : [[1, false, "nominal"], [2, false, "ordinal"],
               [3, is(equal(ta_a,3)), "discrete"], [4, is(equal(ta_a,4)), "continuous"]];
type_opts_b : [[1, false, "nominal"], [2, is(equal(ta_b,2)), "ordinal"],
               [3, false, "discrete"], [4, false, "continuous"]];""",
    stem=r"""<p>Classify the data that arises from each situation.</p>""",
    gf=r"""<p>Counting phone calls gives whole numbers from counting: numerical
and <em>discrete</em>. The 1&ndash;5 interest-in-politics scale records ordered
categories, so it is categorical and <em>ordinal</em> &mdash; the numerals are
labels, not quantities.</p>""",
    note=r"classify",
    boxes=[
        dict(prompt="The number of phone calls a hotel receptionist receives each "
                    "day:", kind="mc", ta="ta_a", opts="type_opts_a", wrong="4",
             generic="<p>Counting gives which type of numerical data?</p>"),
        dict(prompt="Interest in politics recorded on a scale of 1 to 5, from "
                    "very interested down to uninterested:",
             kind="mc", ta="ta_b", opts="type_opts_b", wrong="3",
             generic="<p>Are the numbers quantities, or ordered labels?</p>"),
    ],
))

A(mixed_q(
    "rev2-sa-02-barchart",
    "Review SA Q2 - Reading a percentage bar chart of employment",
    vars_="""pPriv : 45; pGov : 48; pSelf : 7;
npeople : 80;
nPriv : float(pPriv/100*npeople);
tacat : 1;
cat_opts : [[1, true, "categorical"], [2, false, "numerical"]];""",
    stem=r"""<p>A percentage bar chart shows the type of employer for working
people in a town: private company {@pPriv@}%, government {@pGov@}%,
self-employed {@pSelf@}%. The study included {@npeople@} people.</p>""",
    gf=r"""<p>Employer type is a set of categories, so the data is categorical.
The self-employed bar reads {@pSelf@}%. Private-company employees number
\({@pPriv@}\%\) of \({@npeople@}\):
\(\frac{ {@pPriv@} }{100}\times{@npeople@} = {@nPriv@}\).</p>""",
    note=r"barchart read",
    boxes=[
        dict(prompt="Is the data categorical or numerical?",
             kind="mc", ta="tacat", opts="cat_opts", wrong="2",
             generic="<p>What kind of values does 'type of employer' take?</p>"),
        dict(prompt="Approximately what percentage of the people are "
                    "self-employed?", ta="pSelf", suffix=" %",
             generic="<p>Read the shortest bar.</p>"),
        dict(prompt="How many of the {@npeople@} people work for private "
                    "companies?", ta="nPriv",
             generic="<p>Take {@pPriv@}% of {@npeople@}.</p>"),
    ],
))

A(mixed_q(
    "rev2-sa-03-cigarettes",
    "Review SA Q3 - Histogram of cigarettes smoked",
    vars_=stats_block([0, 0, 9, 10, 23, 25, 0, 0, 34, 32, 0, 0, 30, 0, 4,
                       5, 0, 17, 14, 3, 6, 0, 33, 23, 0, 32, 13, 21, 22, 6]) + """
tashape : 2;
shape_opts : [[1, false, "approximately symmetric"],
              [2, true, "positively skewed"],
              [3, false, "negatively skewed"]];
med_lo : 5;""",
    stem=r"""<p>Thirty people recorded how many cigarettes they had smoked on a
particular day (this question's data set; a third of the values are 0).
Construct a histogram using class intervals of width 5.</p>""",
    gf=r"""<p>The tallest column is the first (0&ndash;4), and the frequencies
trail away toward the large values, so the histogram is positively skewed. The
median of the {@n@} values is {@med@}, which lies in the interval starting at
{@med_lo@}.</p>""",
    note=r"cigarettes",
    boxes=[
        dict(prompt="What shape is the histogram?",
             kind="mc", ta="tashape", opts="shape_opts", wrong="3",
             generic="<p>Which way does the long tail point?</p>"),
        dict(prompt="The median number of cigarettes lies in which interval? "
                    "Give the interval's lower boundary.", ta="med_lo",
             generic="<p>Find the middle pair of the ordered data, then locate "
                     "their interval.</p>"),
    ],
))

A(counts_q(
    "rev2-sa-04-test-times",
    "Review SA Q4 - Dot plot, stem plot and outliers for test times",
    vars_=stats_block([56, 57, 47, 68, 52, 51, 43, 22, 59, 51, 39,
                       54, 52, 69, 72, 65, 45, 44, 55, 56, 49, 50]),
    stem=r"""<p>A teacher recorded the time (minutes) each student in a class took
to complete a test: 56, 57, 47, 68, 52, 51, 43, 22, 59, 51, 39, 54, 52, 69, 72,
65, 45, 44, 55, 56, 49, 50. Make a dot plot and a stem plot, then use them to
answer:</p>""",
    gf=r"""<p>\(M = {@med@}\), \(Q_1 = {@q1@}\), \(Q_3 = {@q3@}\), so the fences
are {@lof@} and {@upf@}. The value 22 lies below {@lof@}, so it is an outlier;
72 equals the upper fence and therefore is <em>not</em> one. {@nout@}
outlier(s) in all.</p>""",
    note=r"test times",
    boxes=[
        dict(prompt="Median (minutes):", ta="med", tol="0.05",
             generic="<p>Average the middle pair.</p>"),
        dict(prompt=r"\(Q_1\):", ta="q1", tol="0.05",
             generic="<p>Median of the lower half.</p>"),
        dict(prompt=r"\(Q_3\):", ta="q3", tol="0.05",
             generic="<p>Median of the upper half.</p>"),
        dict(prompt="How many outliers does the data contain?", ta="nout",
             misc=[("ev(nout+1,simp)",
                    "<p>Check the boundary case: a value exactly on a fence is "
                    "not an outlier.</p>", "fencecase")],
             generic="<p>Compare the extremes with the fences.</p>"),
    ],
))

A(counts_q(
    "rev2-sa-05-phone-bills",
    "Review SA Q5 - Summary statistics for monthly phone bills",
    vars_=stats_block([285, 185, 210, 215, 320, 680, 280,
                       265, 300, 210, 270, 190, 245, 315]) + """
mn1 : float(round(10*mn)/10);
s1 : float(round(10*sdev)/10);""",
    stem=r"""<p>The monthly phone bills, in dollars, of {@n@} people are: 285, 185,
210, 215, 320, 680, 280, 265, 300, 210, 270, 190, 245, 315. Find the mean and
standard deviation (<strong>one decimal place</strong>), the median and IQR, and
the range.</p>""",
    gf=r"""\[ \bar{x} = {@mn1@}, \quad s = {@s1@}, \quad M = {@med@}, \quad
   IQR = {@iqr@}, \quad R = {@rng@} \]
<p>Note how far the single \$680 bill drags the mean above the median.</p>""",
    note=r"phone bills",
    boxes=[
        dict(prompt=r"\(\bar{x}\):", ta="mn1", prefix="$ ", tol="0.05",
             generic="<p>Total over {@n@}.</p>"),
        dict(prompt=r"\(s\):", ta="s1", prefix="$ ", tol="0.05",
             generic="<p>Standard-deviation formula.</p>"),
        dict(prompt="Median:", ta="med", prefix="$ ", tol="0.05",
             generic="<p>Average the middle pair.</p>"),
        dict(prompt="IQR:", ta="iqr", prefix="$ ", tol="0.05",
             generic="<p>\\(Q_3-Q_1\\).</p>"),
        dict(prompt="Range:", ta="rng", prefix="$ ",
             generic="<p>Largest minus smallest.</p>"),
    ],
))

A(counts_q(
    "rev2-sa-06-sms-boxplot",
    "Review SA Q6 - A boxplot from an SMS five-number summary",
    vars_="""mn0 : 0; q1v : 3; mv : 5; q3v : 12; mx0 : 24;
iqr0 : q3v-q1v;
upfv : float(q3v+1.5*iqr0);""",
    stem=r"""<p>Students recorded the number of SMS messages they sent in a
24-hour period. Use the five-number summary Min = {@mn0@}, \(Q_1\) = {@q1v@},
\(M\) = {@mv@}, \(Q_3\) = {@q3v@}, Max = {@mx0@} to construct a boxplot, and
check whether the maximum is an outlier.</p>""",
    gf=r"""<p>Box from {@q1v@} to {@q3v@}, median line at {@mv@}, whiskers to
{@mn0@} and {@mx0@}. The upper fence is
\({@q3v@}+1.5\times{@iqr0@} = {@upfv@}\), and {@mx0@} does not exceed it, so
there are no outliers and the whisker reaches all the way to {@mx0@}.</p>""",
    note=r"sms boxplot",
    boxes=[
        dict(prompt="The box runs from:", ta="q1v",
             generic="<p>\\(Q_1\\).</p>"),
        dict(prompt="to:", ta="q3v", generic="<p>\\(Q_3\\).</p>"),
        dict(prompt="The line inside the box is at:", ta="mv",
             generic="<p>The median.</p>"),
        dict(prompt="Upper fence:", ta="upfv", tol="0.05",
             generic="<p>\\(Q_3+1.5\\times IQR\\); compare with the maximum.</p>"),
    ],
))

A(counts_q(
    "rev2-sa-07-absences",
    "Review SA Q7 - Boxplot of daily absences",
    vars_=stats_block([7, 22, 12, 15, 21, 16, 23, 23, 17, 23, 8, 16,
                       7, 3, 21, 30, 13, 2, 7, 12, 18, 14, 14, 0,
                       15, 16, 13, 21, 10, 16, 11, 4, 3, 0, 31, 44]) + """
over20 : length(sublist(lst, lambda([v], v > 20)));
pover : float(round(1000*over20/n)/10);""",
    stem=r"""<p>The number of students absent from a large secondary college on
each of {@n@} school days is recorded in this question's data set (0 up to 44).
Construct a boxplot of the data, then answer:</p>""",
    gf=r"""<p>The median number of absences is {@med@}. On {@over20@} of the
{@n@} days more than 20 students were absent:
\({@over20@}/{@n@}\times 100 = {@pover@}\%\).</p>""",
    note=r"absences",
    boxes=[
        dict(prompt="Median number of students absent each day:", ta="med",
             tol="0.05", generic="<p>Average the middle pair.</p>"),
        dict(prompt="On what percentage of days were more than 20 students "
                    "absent? (one decimal place)", ta="pover", suffix=" %",
             tol="0.05",
             generic="<p>Count days above 20, divide by {@n@}.</p>"),
    ],
))

# ------------------------------------------------------ written response ----

A(mixed_q(
    "rev2-wr-01-health-table",
    "Review WR Q1 - Completing a general-health frequency table",
    design="The report-writing stays a classroom task; the marked spine is the "
           "table completion, which fixes every number the report would quote.",
    vars_="""tot : 500;
nvh : 255; pvh : 51.0;
pph : 35.6;
nph : float(tot*pph/100);
nvu : 29;
nlu : tot-nvh-nph-nvu;
plu : float(round(1000*nlu/tot)/10);
pvu : float(round(1000*nvu/tot)/10);
tatype : 2;
type_opts : [[1, false, "nominal"], [2, true, "ordinal"],
             [3, false, "discrete"], [4, false, "continuous"]];""",
    stem=r"""<p>{@tot@} people described their general health as very healthy,
pretty healthy, a little unhealthy or very unhealthy. The frequency table records:
very healthy {@nvh@} ({@pvh@}%), pretty healthy ({@pph@}%), a little unhealthy
(count and % missing), very unhealthy {@nvu@}. Complete the table.</p>""",
    gf=r"""<p>The categories are ordered from best to worst health, so the data is
ordinal. Pretty healthy: \({@pph@}\%\) of {@tot@} is {@nph@} people. The counts
must total {@tot@}, so a little unhealthy is
\({@tot@}-{@nvh@}-{@nph@}-{@nvu@} = {@nlu@}\), which is {@plu@}%. Very
unhealthy: \({@nvu@}/{@tot@} = {@pvu@}\%\).</p>""",
    note=r"health table",
    boxes=[
        dict(prompt="What type of data has been collected?",
             kind="mc", ta="tatype", opts="type_opts", wrong="1",
             generic="<p>Are the categories ordered?</p>"),
        dict(prompt="How many people said pretty healthy?", ta="nph",
             generic="<p>{@pph@}% of {@tot@}.</p>"),
        dict(prompt="How many said a little unhealthy?", ta="nlu",
             generic="<p>The four counts must total {@tot@}.</p>"),
        dict(prompt="What percentage said very unhealthy? (one decimal place)",
             ta="pvu", suffix=" %", tol="0.05",
             generic="<p>{@nvu@} out of {@tot@}.</p>"),
    ],
))

A(mixed_q(
    "rev2-wr-02-divorce",
    "Review WR Q2 - Divorce rates across 19 countries",
    vars_=stats_block([27, 18, 14, 25, 28, 6, 32, 44, 53, 0,
                       26, 8, 14, 5, 15, 32, 6, 19, 9]) + """
mn1 : float(round(10*mn)/10);
over30 : length(sublist(lst, lambda([v], v > 30)));
pover : float(round(1000*over30/n)/10);
tashape : 2;
shape_opts : [[1, false, "approximately symmetric"],
              [2, true, "positively skewed"],
              [3, false, "negatively skewed"]];""",
    stem=r"""<p>The divorce rates (percentages) of {@n@} countries are: 27, 18, 14,
25, 28, 6, 32, 44, 53, 0, 26, 8, 14, 5, 15, 32, 6, 19, 9. Construct a dot plot,
then answer:</p>""",
    gf=r"""<p>The dots bunch at the lower rates with a tail stretching toward the
high ones, so the distribution is positively skewed. {@over30@} of the {@n@}
countries exceed 30%: {@pover@}%. The mean is {@mn1@} and the median {@med@};
the tail pulls the mean above the median, as skewness always does.</p>""",
    note=r"divorce rates",
    boxes=[
        dict(prompt="What shape is the distribution?",
             kind="mc", ta="tashape", opts="shape_opts", wrong="3",
             generic="<p>Which way does the tail point?</p>"),
        dict(prompt="What percentage of the countries have divorce rates greater "
                    "than 30%? (one decimal place)", ta="pover", suffix=" %",
             tol="0.05",
             generic="<p>Count countries above 30, divide by {@n@}.</p>"),
        dict(prompt="Mean divorce rate (one decimal place):", ta="mn1",
             tol="0.05", generic="<p>Total over {@n@}.</p>"),
        dict(prompt="Median divorce rate:", ta="med", tol="0.05",
             generic="<p>The middle ordered value.</p>"),
    ],
))

A(counts_q(
    "rev2-wr-03-journey-report",
    "Review WR Q3 - Completing the journey-time summary report",
    design="The printed item is a fill-in-the-blanks report -- already a STACK "
           "question in spirit. Every blank is computed from the data by Maxima.",
    vars_=stats_block([60, 61, 70, 72, 68, 80, 76, 65, 69, 79, 82, 90, 59, 86,
                       70, 77, 64, 57, 65, 60, 68, 60, 63, 67, 74, 78, 65, 68,
                       82, 89, 75, 62, 64, 58, 64, 69, 59, 62, 63, 89, 74, 60]) + """
mn2 : float(round(100*mn)/100);
s2 : float(round(100*sdev)/100);""",
    stem=r"""<p>Trains on the Lilydale line were timed over six weeks; the {@n@}
journey times (minutes) are recorded in this question's data set. Use summary
statistics to complete the report:</p>""",
    gf=r"""<p>The completed report reads: the mean time was {@mn2@} minutes; 50% of
trains took more than {@med@} minutes; the range of travelling times was {@rng@}
minutes, while the interquartile range was {@iqr@} minutes; 25% of trains took
more than {@q3@} minutes; and the standard deviation of travelling times was
{@s2@} minutes.</p>""",
    note=r"journey report",
    boxes=[
        dict(prompt="The mean time taken was", ta="mn2", suffix=" minutes.",
             tol="0.005", generic="<p>Total over {@n@}.</p>"),
        dict(prompt="50% of the trains took more than", ta="med",
             suffix=" minutes.", tol="0.05",
             generic="<p>The value with half the data above it is the "
                     "median.</p>"),
        dict(prompt="The range of travelling times was", ta="rng",
             suffix=" minutes,", generic="<p>Largest minus smallest.</p>"),
        dict(prompt="while the interquartile range was", ta="iqr",
             suffix=" minutes.", tol="0.05", generic="<p>\\(Q_3-Q_1\\).</p>"),
        dict(prompt="25% of trains took more than", ta="q3", suffix=" minutes.",
             tol="0.05",
             generic="<p>The value with a quarter of the data above it is "
                     "\\(Q_3\\).</p>"),
        dict(prompt="The standard deviation of travelling times was", ta="s2",
             suffix=" minutes.", tol="0.005",
             generic="<p>The sample standard-deviation formula.</p>"),
    ],
))
