"""Shared helpers for the Chapter 2 statistics questions (2D-2I and Review).

Two things live here.

`stats_block` emits Maxima that computes every summary statistic the chapter
uses (median, quartiles by the book's split-halves method, IQR, range, mean,
sample standard deviation) directly from the data list. The printed data sets
are kept as-is and the *answers are computed by the CAS*, never transcribed by
hand -- so a mistyped statistic cannot creep into the marking.

`mixed_q` generalises q2_c.counts_q to questions that mix numeric boxes with
multiple-choice boxes, which most of the 2I comparison questions need ("find
both medians, then say WHICH group is higher").
"""

from stackgen import Q, num, mcq, chain

# The book's method: order the data; median is the middle value (average of the
# two middle values when n is even); quartiles are the medians of the lower and
# upper halves, omitting the median itself when n is odd.
_STATS = """{p}n : length({p}lst);
{p}srt : sort({p}lst);
{p}med : ({p}srt[ceiling({p}n/2)] + {p}srt[floor({p}n/2)+1])/2;
{p}nlow : floor({p}n/2);
{p}lowh : rest({p}srt, -({p}n - {p}nlow));
{p}upph : rest({p}srt, {p}n - {p}nlow);
{p}q1 : ({p}lowh[ceiling({p}nlow/2)] + {p}lowh[floor({p}nlow/2)+1])/2;
{p}q3 : ({p}upph[ceiling({p}nlow/2)] + {p}upph[floor({p}nlow/2)+1])/2;
{p}iqr : {p}q3 - {p}q1;
{p}rng : {p}srt[{p}n] - {p}srt[1];
{p}mn : apply("+", {p}lst)/{p}n;
{p}sdev : sqrt(apply("+", map(lambda([vv], (vv - {p}mn)^2), {p}lst))/({p}n - 1));
{p}lof : {p}q1 - 1.5*{p}iqr;
{p}upf : {p}q3 + 1.5*{p}iqr;
{p}nout : length(sublist({p}lst, lambda([vv], vv < {p}lof or vv > {p}upf)));"""


def stats_block(data, prefix=""):
    """Maxima block computing summary stats of `data` with variable prefix."""
    if isinstance(data, str):
        lst = data                       # already a Maxima expression
    else:
        lst = "[" + ",".join(str(v) for v in data) + "]"
    return f"{prefix}lst : {lst};\n" + _STATS.format(p=prefix)


def r1(expr):
    """Maxima: round to 1 decimal place, as a float."""
    return f"float(round(10*({expr}))/10)"


def r2(expr):
    return f"float(round(100*({expr}))/100)"


def mixed_q(label, name, vars_, stem, gf, note, boxes, design="", grade=None):
    """A question whose parts are numeric boxes and/or radio choices.

    box: {prompt, kind: "num"(default)|"mc", ta, opts (mc: name of the Maxima
         options list), suffix, tol, misc, generic, wrong (mc: a wrong option
         value for the question tests)}
    """
    inputs, prts, correct, rows, tests = [], [], {}, [], []
    for i, b in enumerate(boxes, start=1):
        an, pn = f"ans{i}", f"prt{i}"
        rows.append(f'<div><p>{b["prompt"]} [[input:{an}]]{b.get("suffix","")} '
                    f'[[validation:{an}]] [[feedback:{pn}]]</p></div>')
        if b.get("kind") == "mc":
            inputs.append(mcq(an, b["opts"], type="radio"))
            prts.append(chain(pn, "AlgEquiv", "", ta=b["ta"], sans=an,
                              generic=b.get("generic",
                                            "<p>Compare the two summary "
                                            "statistics again.</p>")))
        else:
            inputs.append(num(an, b["ta"]))
            prts.append(chain(pn, "NumAbsolute", b.get("tol", "0.5"),
                              ta=b["ta"], sans=an,
                              misconceptions=list(b.get("misc", ())),
                              generic=b.get("generic",
                                            "<p>Check the display again.</p>")))
        correct[an] = b["ta"]
    tests.append(("All correct", dict(correct),
                  [(f"prt{i}", 1, f"prt{i}-correct")
                   for i in range(1, len(boxes) + 1)]))
    for i, b in enumerate(boxes, start=1):
        for val, _fb, sfx in b.get("misc", ()):
            ins = dict(correct); ins[f"ans{i}"] = val
            tests.append((f"Part {i} diagnostic: {sfx}", ins,
                          [(f"prt{j}", 1 if j != i else 0,
                            f"prt{j}-correct" if j != i else f"prt{i}-{sfx}")
                           for j in range(1, len(boxes) + 1)]))
        if b.get("kind") == "mc" and b.get("wrong"):
            ins = dict(correct); ins[f"ans{i}"] = b["wrong"]
            tests.append((f"Part {i} wrong choice", ins,
                          [(f"prt{j}", 1 if j != i else 0,
                            f"prt{j}-correct" if j != i else f"prt{i}-wrong")
                           for j in range(1, len(boxes) + 1)]))
    return Q(label=label, name=name, vars=vars_, design=design,
             grade=grade or str(len(boxes)),
             text=stem.rstrip() + "\n" + "\n".join(rows),
             gf=gf, note=note, inputs=inputs, prts=prts, tests=tests)
