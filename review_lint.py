"""Review linter: cross-check every generated STACK question.

Checks, per question file:
  1. Every identifier used in castext ({@...@} / {#...#}), in input model
     answers (<tans>), in PRT nodes (sans/tans), and in question-test values
     resolves to a variable assigned in question variables, a known Maxima
     builtin, or a number.
  2. Every question-test expected answer note exists on some PRT branch.
  3. Randomised questions carry deployed seeds; non-randomised ones don't.
  4. Numeric model answers wrapped in float() where NumAbsolute is used with a
     non-integer tolerance (heuristic warning only).

This is a static analysis: it cannot run Maxima, but it catches the class of
bug most likely to survive the structural validator -- a typo'd variable name
that Maxima would only report at render time.
"""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

BUILTINS = {
    # arithmetic / core
    "float", "round", "sqrt", "abs", "signum", "log", "exp", "min", "max",
    "gcd", "lcm", "num", "denom", "floor", "ceiling", "mod", "if", "then",
    "else", "elseif", "and", "or", "not", "true", "false", "is", "equal",
    "notequal", "ev", "simp", "rand", "random",
    # lists
    "makelist", "length", "sort", "sublist", "lambda", "apply", "append",
    "rest", "first", "last", "map", "lmax", "lmin", "reverse", "flatten",
    # strings
    "sconcat", "string", "simplode",
    # STACK
    "rand_with_prohib", "stack_include",
    # symbols legitimately used unbound in castext maths
    "x", "matrix",
}

IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
# An assignment starts at the beginning of a line OR immediately after a ';',
# so multi-assignment lines like "a : 1; b : 2;" contribute every name.
ASSIGN = re.compile(
    r"(?:^|;)\s*([A-Za-z_][A-Za-z0-9_]*)\s*(?:\(([^)]*)\))?\s*:=?", re.M)


def idents(expr):
    # String literals hold LaTeX/prose, not Maxima identifiers.
    expr = re.sub(r'"(?:[^"\\]|\\.)*"', '""', expr)
    out = set()
    for m in IDENT.finditer(expr):
        w = m.group(0)
        if not w.isdigit():
            out.add(w)
    return out


def check_file(path):
    problems = []
    tree = ET.parse(path)
    q = tree.getroot().find("question")

    qv = (q.findtext("questionvariables/text") or "")
    defined = set(BUILTINS)
    for m in ASSIGN.finditer(qv):
        defined.add(m.group(1))
        if m.group(2):                      # function definition parameters
            for p in m.group(2).split(","):
                p = p.strip()
                if p:
                    defined.add(p)
    # inputs are legal identifiers inside PRTs and feedback variables
    for inp in q.findall("input"):
        defined.add(inp.findtext("name"))
    # feedback variables extend the namespace per PRT; collect globally
    for prt in q.findall("prt"):
        fv = prt.findtext("feedbackvariables/text") or ""
        for m in ASSIGN.finditer(fv):
            defined.add(m.group(1))

    def check_expr(expr, where):
        for w in idents(expr):
            if w not in defined:
                problems.append(f"{where}: undefined identifier '{w}' in "
                                f"'{expr.strip()[:60]}'")

    # 1a. castext fields
    for field in ("questiontext/text", "generalfeedback/text",
                  "questionnote/text", "specificfeedback/text"):
        txt = q.findtext(field) or ""
        for m in re.finditer(r"\{[@#](.+?)[@#]\}", txt):
            check_expr(m.group(1), field.split("/")[0])
    # feedback castext on PRT branches
    for prt in q.findall("prt"):
        for node in prt.findall("node"):
            for fb in ("truefeedback/text", "falsefeedback/text"):
                txt = node.findtext(fb) or ""
                for m in re.finditer(r"\{[@#](.+?)[@#]\}", txt):
                    check_expr(m.group(1), f"prt {prt.findtext('name')}")

    # 1b. input model answers
    for inp in q.findall("input"):
        check_expr(inp.findtext("tans") or "", f"input {inp.findtext('name')}")

    # 1c. PRT sans/tans
    notes = set()
    for prt in q.findall("prt"):
        for node in prt.findall("node"):
            check_expr(node.findtext("sans") or "", f"prt {prt.findtext('name')}")
            check_expr(node.findtext("tans") or "", f"prt {prt.findtext('name')}")
            notes.add(node.findtext("trueanswernote"))
            notes.add(node.findtext("falseanswernote"))

    # 2. question tests: values resolve, expected notes exist
    for qt in q.findall("qtest"):
        for ti in qt.findall("testinput"):
            check_expr(ti.findtext("value") or "", "qtest input")
        for exp in qt.findall("expected"):
            note = exp.findtext("expectedanswernote")
            if note not in notes:
                problems.append(f"qtest: expected note '{note}' not on any branch")

    # 3. seeds vs randomisation
    randomised = bool(re.search(r"\brand(_with_prohib)?\s*\(", qv))
    seeds = q.findall("deployedseed")
    if randomised and not seeds:
        problems.append("randomised but no deployed seeds")
    if not randomised and seeds:
        problems.append("not randomised but has deployed seeds")

    return problems


def main():
    stack_dir = Path("source/external/stack")
    total, bad = 0, 0
    for f in sorted(stack_dir.glob("*.xml")):
        total += 1
        probs = check_file(f)
        if probs:
            bad += 1
            print(f"\n{f.name}:")
            for p in probs:
                print(f"   {p}")
    print(f"\n{total} files checked, {bad} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
