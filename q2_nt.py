"""Chapter 2 "Now try this" tasks for sections 2A and 2B (tasks 5-8).

The chapter's first four examples have no accompanying task in the print
edition, so the numbering starts at 5. That gap is preserved.

Two of these tasks ask the student to *draw* a chart, which a STACK input cannot
accept. Rather than drop them, they are converted into the decisions that
determine the chart — what each axis measures and how tall each bar must be —
which is what the printed Hints for those tasks actually coach.
"""

from qhelp import nq2
from q2_ab import freq_table_q, report_q

NT2 = []
A = NT2.append

A(freq_table_q(
    "nt2-05-frequency-table-categorical",
    "Now try this 5 - Constructing a frequency table for categorical data",
    design="Total fixed at 25 as in the printed task so the percentages stay to "
           "one decimal place; the four travel-mode counts are randomised but "
           "always sum to 25.",
    vars_="""tot : 25;
nCar : 9+rand(4);
nBus : 5+rand(3);
nWalk : 4+rand(3);
nOther : tot-nCar-nBus-nWalk;
pCar : float(round(1000*nCar/tot)/10);
pBus : float(round(1000*nBus/tot)/10);
pWalk : float(round(1000*nWalk/tot)/10);
pOther : float(round(1000*nOther/tot)/10);""",
    stem=r"""<p>{@tot@} students were asked how they usually travelled to school.
The responses were: car {@nCar@}, bus {@nBus@}, walk {@nWalk@}, other {@nOther@}.</p>
<p>Complete the frequency table, giving percentages to <strong>one decimal
place</strong>.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> Determine the possible values of the variable
<em>Travel mode</em> &mdash; there are four.</p>
<p><strong>Hint 2.</strong> Check that the frequencies add to {@tot@}.</p>
<p><strong>Hint 3.</strong> Check that the percentage frequencies add to 100%.</p>
\[ \text{car: } \frac{ {@nCar@} }{ {@tot@} }\times 100 = {@pCar@}\% \]
<p>and similarly for the other three modes.</p>""",
    note=r"car={@nCar@}, bus={@nBus@}, walk={@nWalk@}",
    cats=[{"label": "Car", "count": "nCar", "pct": "pCar"},
          {"label": "Bus", "count": "nBus", "pct": "pBus"},
          {"label": "Walk", "count": "nWalk", "pct": "pWalk"},
          {"label": "Other", "count": "nOther", "pct": "pOther"}],
))

A(nq2(
    "nt2-06-bar-chart-from-table",
    "Now try this 6 - Constructing bar and percentage bar charts from a frequency table",
    design="A bar chart cannot be drawn into a STACK input, so the task becomes the "
           "two decisions that fix the chart: the height of the tallest bar on each "
           "of the two vertical scales. Those are exactly what the printed Hints "
           "coach.",
    vars="""tot : 25;
nCar : 9+rand(4);
nBus : 5+rand(3);
nWalk : 4+rand(3);
nOther : tot-nCar-nBus-nWalk;
tallest : float(max(nCar,nBus,nWalk,nOther));
pTall : float(round(1000*tallest/tot)/10);""",
    text=r"""<p>Use the frequency table for <em>Travel mode</em> from Now try this 5
(car {@nCar@}, bus {@nBus@}, walk {@nWalk@}, other {@nOther@}, total {@tot@})
to plan a bar chart and a percentage bar chart.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> The horizontal axis for both charts is
labelled with the values of the variable <em>Travel mode</em>.</p>
<p><strong>Hint 2.</strong> The vertical axis of the bar chart is labelled
Frequency. The scale should start at 0 and extend slightly beyond the maximum
frequency, {@tallest@}.</p>
<p><strong>Hint 3.</strong> The vertical axis of the percentage bar chart is
labelled Percentage, starting at 0 and extending slightly beyond {@pTall@}%.</p>
<p>Remember that the bars are drawn with <em>gaps</em>, because each travel mode is
a separate category.</p>""",
    note=r"tallest={@tallest@}",
    parts=[
        dict(prompt="On the frequency bar chart, how tall is the tallest bar?",
             ta="tallest", tol="0.5",
             generic="<p>The tallest bar has the height of the largest frequency.</p>"),
        dict(prompt="On the percentage bar chart, how tall is that same bar, in "
                    "percent? (one decimal place)", ta="pTall", suffix=" %",
             tol="0.05",
             generic="<p>Divide the largest frequency by {@tot@} and multiply by 100.</p>"),
    ],
))

A(report_q(
    "nt2-07-describe-from-table",
    "Now try this 7 - Describing a categorical distribution from a frequency table",
    design="Mirrors Example 7. The two distractors are the errors the printed Hints "
           "warn against: naming the wrong category as most popular, and omitting "
           "the group size and supporting frequencies.",
    vars_="""tot : 25;
nPaint : 8; nStory : 3; nPlay : 14;
tachoice : 2;""",
    stem=r"""<p>A group of {@tot@} kindergarten children were asked to choose an
activity from painting, story time and playdough. Their choices were: painting
{@nPaint@}, story time {@nStory@}, playdough {@nPlay@}.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> Mention the modal value as the most popular
choice and the lowest frequency as the least popular choice.</p>
<p><strong>Hint 2.</strong> Write as if you are explaining the children's choices
to a friend.</p>
<p>Playdough was the most popular, chosen by {@nPlay@} of the {@tot@} children;
painting was chosen by {@nPaint@}; and story time was least popular, chosen by only
{@nStory@}.</p>""",
    note=r"mode=playdough",
    claims=[
        '"The most popular activity was painting, chosen by 14 of the children, while playdough was chosen by only 8."',
        '"A group of 25 kindergarten children chose an activity. The most popular choice was playdough, chosen by 14 of the children. Eight children chose painting. The least popular was story time, chosen by only 3 of the children."',
        '"Playdough was the most popular activity and story time the least popular."',
    ],
    quantity=dict(prompt="How many children chose the most popular activity?",
                  ta="nPlay", tol="0.5",
                  generic="<p>The most popular activity has the largest frequency.</p>"),
))

A(report_q(
    "nt2-08-describe-from-chart",
    "Now try this 8 - Describing a categorical distribution from a table and bar chart",
    design="Mirrors Example 8, on an ordinal variable. The printed Hints ask for "
           "comparative language, so the correct option ranks the categories and "
           "groups them, rather than merely listing every percentage.",
    vars_="""tot : 66;
pNone : 3.0; pSome : 22.7; pMost : 47.0; pAll : 27.3;
tachoice : 3;""",
    stem=r"""<p>A sample of {@tot@} people were asked how much time they had felt
happy in the past week, choosing one of &lsquo;almost none of the time&rsquo;,
&lsquo;some of the time&rsquo;, &lsquo;most of the time&rsquo; or &lsquo;almost all
of the time&rsquo;. The percentages were {@pNone@}%, {@pSome@}%, {@pMost@}% and
{@pAll@}% respectively.</p>""",
    gf=r"""<p><strong>Hint 1.</strong> Compare the percentage frequencies from
highest to lowest.</p>
<p><strong>Hint 2.</strong> Use comparative terms such as &lsquo;more&rsquo; and
&lsquo;less&rsquo; &mdash; don't just state the percentages.</p>
<p><strong>Hint 3.</strong> Write as if you are explaining the responses to another
person.</p>
<p>Most respondents reported feeling happy for a good deal of the past week:
{@pMost@}% chose &lsquo;most of the time&rsquo; and a further {@pAll@}% &lsquo;almost
all of the time&rsquo;, so nearly three quarters felt happy for most or all of the
week. Only {@pNone@}% said &lsquo;almost none of the time&rsquo;.</p>""",
    note=r"mode=most of the time",
    claims=[
        '"Of 66 people, 3.0% said almost none of the time, 22.7% some of the time, 47.0% most of the time and 27.3% almost all of the time."',
        '"Of 66 people, the least common response was most of the time, chosen by 47.0%."',
        '"Of 66 people asked how much of the past week they felt happy, the most common response was most of the time (47.0%), with a further 27.3% choosing almost all of the time — so nearly three quarters felt happy for most or all of the week. Far fewer, 22.7%, felt happy only some of the time, and only 3.0% almost none of the time."',
    ],
    quantity=dict(prompt="What percentage gave the modal response?", ta="pMost",
                  generic="<p>The modal response is the one with the highest percentage.</p>"),
))
