"""
stackgen.py -- emit Moodle-STACK XML question files from compact specs.

Chapter 1 of *General Mathematics VCE Units 1&2* is arithmetic-heavy: almost every
question is "compute a number, possibly rounded". Hand-writing ~115 near-identical
250-line XML files would be unreviewable and error-prone, so questions are declared
as compact Python specs here and rendered through one audited emitter.

The emitter is deliberately thin -- it does no maths. All randomisation, model
answers and misconception values are Maxima, written per question, so the CAS
remains the single source of truth (design-backwards: pick the answer first, then
build the numbers the student sees).
"""

from dataclasses import dataclass, field
from pathlib import Path
from xml.sax.saxutils import escape

STACK_VERSION = "2025010100"
SEEDS = [1001, 2002, 3003, 4004, 5005, 6006, 7007, 8008]


def cdata(s: str) -> str:
    """Wrap in CDATA, splitting any literal ]]> that would close the section early."""
    return "<![CDATA[" + (s or "").replace("]]>", "]]]]><![CDATA[>") + "]]>"


# --------------------------------------------------------------------------
# Inputs
# --------------------------------------------------------------------------

@dataclass
class Inp:
    """One answer box. Defaults suit a numerical arithmetic answer."""
    name: str = "ans1"
    type: str = "numerical"
    tans: str = "ta1"
    boxsize: int = 12
    forbidfloat: int = 0          # arithmetic answers are usually decimals
    lowestterms: int = 0
    checktype: int = 0
    mustverify: int = 1
    showvalidation: int = 1
    syntaxhint: str = ""
    forbidwords: str = ""
    options: str = ""
    strictsyntax: int = 1
    insertstars: int = 0

    def xml(self) -> str:
        return f"""    <input>
      <name>{self.name}</name>
      <type>{self.type}</type>
      <tans>{escape(self.tans)}</tans>
      <boxsize>{self.boxsize}</boxsize>
      <strictsyntax>{self.strictsyntax}</strictsyntax>
      <insertstars>{self.insertstars}</insertstars>
      <syntaxhint>{escape(self.syntaxhint)}</syntaxhint>
      <syntaxattribute>0</syntaxattribute>
      <forbidwords>{escape(self.forbidwords)}</forbidwords>
      <allowwords></allowwords>
      <forbidfloat>{self.forbidfloat}</forbidfloat>
      <requirelowestterms>{self.lowestterms}</requirelowestterms>
      <checkanswertype>{self.checktype}</checkanswertype>
      <mustverify>{self.mustverify}</mustverify>
      <showvalidation>{self.showvalidation}</showvalidation>
      <options>{escape(self.options)}</options>
    </input>"""


def num(name="ans1", tans="ta1", **kw) -> Inp:
    return Inp(name=name, tans=tans, type="numerical", **kw)


def alg(name="ans1", tans="ta1", **kw) -> Inp:
    """Algebraic input -- used for ratios (a:b), fractions and exact forms."""
    kw.setdefault("forbidfloat", 0)
    return Inp(name=name, tans=tans, type="algebraic", **kw)


def mcq(name="ans1", tans="ta1", type="radio", **kw) -> Inp:
    kw.setdefault("mustverify", 0)
    kw.setdefault("showvalidation", 0)
    return Inp(name=name, tans=tans, type=type, **kw)


# --------------------------------------------------------------------------
# PRT nodes
# --------------------------------------------------------------------------

@dataclass
class Node:
    test: str
    sans: str
    tans: str
    tnote: str
    fnote: str
    opts: str = ""
    desc: str = ""
    quiet: int = 1
    tscore: str = "0"
    tmode: str = "="
    tnext: int = -1
    tfb: str = ""
    fscore: str = "0"
    fmode: str = "="
    fnext: int = -1
    ffb: str = ""

    def xml(self, idx: int) -> str:
        return f"""      <node>
        <name>{idx}</name>
        <description>{escape(self.desc)}</description>
        <answertest>{self.test}</answertest>
        <sans>{escape(self.sans)}</sans>
        <tans>{escape(self.tans)}</tans>
        <testoptions>{escape(self.opts)}</testoptions>
        <quiet>{self.quiet}</quiet>
        <truescoremode>{self.tmode}</truescoremode>
        <truescore>{self.tscore}</truescore>
        <truepenalty></truepenalty>
        <truenextnode>{self.tnext}</truenextnode>
        <trueanswernote>{escape(self.tnote)}</trueanswernote>
        <truefeedback format="html"><text>{cdata(self.tfb)}</text></truefeedback>
        <falsescoremode>{self.fmode}</falsescoremode>
        <falsescore>{self.fscore}</falsescore>
        <falsepenalty></falsepenalty>
        <falsenextnode>{self.fnext}</falsenextnode>
        <falseanswernote>{escape(self.fnote)}</falseanswernote>
        <falsefeedback format="html"><text>{cdata(self.ffb)}</text></falsefeedback>
      </node>"""


@dataclass
class PRT:
    name: str = "prt1"
    nodes: list = field(default_factory=list)
    value: str = "1.0000000"
    fbvars: str = ""
    feedbackstyle: int = 1

    def xml(self) -> str:
        body = "\n".join(n.xml(i) for i, n in enumerate(self.nodes))
        return f"""    <prt>
      <name>{self.name}</name>
      <value>{self.value}</value>
      <autosimplify>1</autosimplify>
      <feedbackstyle>{self.feedbackstyle}</feedbackstyle>
      <feedbackvariables><text>{escape(self.fbvars)}</text></feedbackvariables>
{body}
    </prt>"""


def chain(prt_name: str, correct_test: str, correct_opts: str,
          ta: str = "ta1", sans: str = "ans1",
          misconceptions: list = None, generic: str = "",
          correct_desc: str = "Correct value") -> PRT:
    """Build the standard marking chain used across this chapter.

    Node 0 tests the model answer. Each misconception is a (maxima_value,
    feedback, note_suffix) triple tested in turn on the false branch, so a
    student who made that specific error gets named feedback instead of a bare
    "incorrect". The final false branch delivers `generic`.

    Every intermediate node is terminal on its TRUE branch (the misconception is
    diagnosed and marking stops) and routes onward on FALSE.
    """
    misconceptions = misconceptions or []
    nodes = []
    n_total = 1 + len(misconceptions)
    nodes.append(Node(
        test=correct_test, sans=sans, tans=ta, opts=correct_opts,
        desc=correct_desc, quiet=0,
        tscore="1", tnext=-1, tnote=f"{prt_name}-correct",
        fscore="0", fnext=(1 if misconceptions else -1),
        fnote=(f"{prt_name}-0-F" if misconceptions else f"{prt_name}-wrong"),
        ffb=("" if misconceptions else generic),
    ))
    for i, (val, fb, suffix) in enumerate(misconceptions, start=1):
        last = (i == n_total - 1)
        nodes.append(Node(
            test=correct_test, sans=sans, tans=val, opts=correct_opts,
            desc=f"Diagnose: {suffix}", quiet=1,
            tscore="0", tnext=-1, tnote=f"{prt_name}-{suffix}", tfb=fb,
            fscore="0", fnext=(-1 if last else i + 1),
            fnote=(f"{prt_name}-wrong" if last else f"{prt_name}-{i}-F"),
            ffb=(generic if last else ""),
        ))
    return PRT(name=prt_name, nodes=nodes)


# --------------------------------------------------------------------------
# Question
# --------------------------------------------------------------------------

@dataclass
class Q:
    label: str                 # filename stem, also the PreTeXt @label
    name: str                  # question-bank name
    vars: str                  # Maxima question variables
    text: str                  # CASText question text (inputs + feedback inline)
    gf: str                    # general feedback / worked solution
    note: str                  # variant fingerprint
    inputs: list = field(default_factory=list)
    prts: list = field(default_factory=list)
    tests: list = field(default_factory=list)   # (desc, {input: value}, [(prt, score, note)])
    design: str = ""           # XML comment above questionvariables
    seeds: list = None
    simplify: int = 1
    grade: str = "1"

    def xml(self) -> str:
        seeds = SEEDS if self.seeds is None else self.seeds
        randomised = any(k in self.vars for k in ("rand", "random_"))
        seed_xml = ""
        if randomised and seeds:
            seed_xml = "\n".join(f"    <deployedseed>{s}</deployedseed>" for s in seeds) + "\n"

        tests_xml = []
        for i, (desc, ins, exps) in enumerate(self.tests, start=1):
            ti = "\n".join(
                f"      <testinput><name>{k}</name><value>{escape(v)}</value></testinput>"
                for k, v in ins.items())
            te = "\n".join(
                f"""      <expected>
        <name>{p}</name>
        <expectedscore>{float(s):.7f}</expectedscore>
        <expectedpenalty>0.0000000</expectedpenalty>
        <expectedanswernote>{escape(n)}</expectedanswernote>
      </expected>""" for p, s, n in exps)
            tests_xml.append(
                f"    <qtest>\n      <testcase>{i}</testcase>\n"
                f"      <description>{escape(desc)}</description>\n{ti}\n{te}\n    </qtest>")

        # XML forbids "--" inside a comment, and prose comments naturally contain
        # double hyphens used as dashes. Fold them to an em dash.
        safe_design = self.design.strip().replace("--", "—")
        design = f"    <!--\n      {safe_design}\n    -->\n" if self.design else ""

        return f"""<?xml version="1.0" encoding="UTF-8"?>
<quiz>
  <question type="stack">
    <name><text>{escape(self.name)}</text></name>
    <questiontext format="html"><text>{cdata(self.text.strip())}</text></questiontext>
    <generalfeedback format="html"><text>{cdata(self.gf.strip())}</text></generalfeedback>
    <defaultgrade>{self.grade}</defaultgrade>
    <penalty>0.3333333</penalty>
    <hidden>0</hidden>
    <idnumber></idnumber>
    <stackversion><text>{STACK_VERSION}</text></stackversion>
{design}    <questionvariables><text>{cdata(self.vars.strip())}</text></questionvariables>
    <specificfeedback format="html"><text>{cdata("")}</text></specificfeedback>
    <questionnote format="moodle_auto_format"><text>{escape(self.note)}</text></questionnote>
    <questiondescription format="moodle_auto_format"><text></text></questiondescription>
    <questionsimplify>{self.simplify}</questionsimplify>
    <assumepositive>0</assumepositive>
    <assumereal>0</assumereal>
    <prtcorrect format="html"><text>Correct answer, well done.</text></prtcorrect>
    <prtpartiallycorrect format="html"><text>Your answer is partially correct.</text></prtpartiallycorrect>
    <prtincorrect format="html"><text>Incorrect answer.</text></prtincorrect>
    <multiplicationsign>dot</multiplicationsign>
    <sqrtsign>1</sqrtsign>
    <complexno>i</complexno>
    <inversetrig>cos-1</inversetrig>
    <logicsymbol>lang</logicsymbol>
    <matrixparens>[</matrixparens>
    <variantsselectionseed></variantsselectionseed>
{chr(10).join(i.xml() for i in self.inputs)}
{chr(10).join(p.xml() for p in self.prts)}
{seed_xml}{chr(10).join(tests_xml)}
  </question>
</quiz>
"""


def write_all(questions, outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    seen = set()
    for q in questions:
        if q.label in seen:
            raise SystemExit(f"duplicate label: {q.label}")
        seen.add(q.label)
        (outdir / f"{q.label}.xml").write_text(q.xml(), encoding="utf-8")
    print(f"wrote {len(questions)} question files to {outdir}")
    return len(questions)
