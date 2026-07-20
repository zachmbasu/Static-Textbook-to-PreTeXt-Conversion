"""Shared shorthand for the exercise questions.

Exercises 1A-1F are mostly routine drill: compute one number, sometimes rounded.
`nq` collapses that whole shape into a single call so each exercise spec stays
readable and the interesting questions (ratios, best-buy, true/false) stand out.
"""

from stackgen import Q, num, chain, PRT, Node

TOL = "0.005"          # money to the nearest cent
TOL_TIGHT = "0.00005"  # decimals / proportions
TOL_WHOLE = "0.5"      # answers rounded to the nearest whole number


def nq(label, name, vars, text, gf, note, misc=(), tol=TOL, generic="",
       design="", ta="ta1", unit_prefix="", unit_suffix="", grade="1"):
    """A one-numerical-input exercise question.

    `misc` is a sequence of (maxima_value, feedback_html, note_suffix) triples,
    each becoming a diagnostic node so a recognised error gets named feedback.
    `text` should NOT include the input; it is appended here with the answer line.
    """
    body = (text.rstrip()
            + f'\n<div><p>Answer: {unit_prefix}[[input:ans1]]{unit_suffix} '
              '[[validation:ans1]] [[feedback:prt1]]</p></div>')
    tests = [("Correct answer", {"ans1": ta}, [("prt1", 1, "prt1-correct")])]
    for val, _fb, suffix in misc:
        tests.append((f"Diagnostic: {suffix}", {"ans1": val},
                      [("prt1", 0, f"prt1-{suffix}")]))
    tests.append(("Generic wrong answer", {"ans1": f"ev({ta}+91,simp)"},
                  [("prt1", 0, "prt1-wrong")]))
    return Q(
        label=label, name=name, vars=vars, text=body, gf=gf, note=note,
        design=design, grade=grade,
        inputs=[num("ans1", ta)],
        prts=[chain("prt1", "NumAbsolute", tol, ta=ta,
                    misconceptions=list(misc),
                    generic=generic or "<p>Not correct. Work back through the "
                                       "method shown in the worked solution.</p>")],
        tests=tests,
    )


def nq2(label, name, vars, text, gf, note, parts, tol=TOL, design="", grade="2"):
    """A two-part exercise ("a) ... b) ...") with one PRT per part.

    Separate trees mean a student who gets the discount right but the sale price
    wrong still earns the first mark -- the printed exercises are structured that
    way deliberately, so the conversion preserves it.

    `parts` is a list of dicts: {prompt, ta, misc, generic, prefix, suffix}.
    """
    body = [text.rstrip()]
    inputs, prts, tests = [], [], []
    correct_inputs = {}
    for i, p in enumerate(parts, start=1):
        an, pn = f"ans{i}", f"prt{i}"
        body.append(
            f'<div><p><strong>{"abcdef"[i-1]}</strong>&nbsp; {p["prompt"]} '
            f'{p.get("prefix","")}[[input:{an}]]{p.get("suffix","")} '
            f'[[validation:{an}]] [[feedback:{pn}]]</p></div>')
        inputs.append(num(an, p["ta"]))
        prts.append(chain(pn, "NumAbsolute", p.get("tol", tol), ta=p["ta"], sans=an,
                          misconceptions=list(p.get("misc", ())),
                          generic=p.get("generic",
                                        "<p>Not correct. See the worked solution.</p>")))
        correct_inputs[an] = p["ta"]
    for i, p in enumerate(parts, start=1):
        for val, _fb, suffix in p.get("misc", ()):
            ins = dict(correct_inputs); ins[f"ans{i}"] = val
            exps = [(f"prt{j}", 1 if j != i else 0,
                     f"prt{j}-correct" if j != i else f"prt{i}-{suffix}")
                    for j in range(1, len(parts) + 1)]
            tests.append((f"Part {'abcdef'[i-1]} diagnostic: {suffix}", ins, exps))
    tests.insert(0, ("All parts correct", correct_inputs,
                     [(f"prt{j}", 1, f"prt{j}-correct")
                      for j in range(1, len(parts) + 1)]))
    return Q(label=label, name=name, vars=vars, text="\n".join(body), gf=gf,
             note=note, design=design, grade=grade,
             inputs=inputs, prts=prts, tests=tests)
