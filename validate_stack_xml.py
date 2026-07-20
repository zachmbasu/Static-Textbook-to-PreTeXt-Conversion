#!/usr/bin/env python3
"""
Structural validator for STACK questions exported as Moodle XML.

Checks the things that most often break a generated STACK question on import or
at preview time:

  * the file is well-formed XML with the expected <quiz>/<question type="stack">
  * every [[input:NAME]] has a matching <input><name>NAME</name> and a
    [[validation:NAME]] tag (and vice versa)
  * every [[feedback:PRT]] has a matching <prt><name>PRT</name> (and vice versa)
  * within each PRT: node names are unique; every true/false nextnode is -1 or an
    existing node; answer notes are unique and contain no ';' or '|'
  * each <qtest> expectedanswernote matches a real answer note in its PRT

Usage:  python3 validate_stack_xml.py question.xml [more.xml ...]

Exit code 0 = no errors (warnings allowed); 1 = errors found or parse failure.
This is a static structural check; it does NOT run Maxima, so it cannot verify
that the mathematics or randomisation is correct. Always also preview, run the
question tests, and review deployed variants in Moodle.
"""
import re
import sys
import xml.etree.ElementTree as ET

INPUT_RE = re.compile(r"\[\[input:([A-Za-z0-9_]+)\]\]")
VALID_RE = re.compile(r"\[\[validation:([A-Za-z0-9_]+)\]\]")
FEEDBACK_RE = re.compile(r"\[\[feedback:([A-Za-z0-9_]+)\]\]")


def text_of(parent, tag):
    """Concatenated text from <tag><text>...</text></tag> children."""
    out = []
    for el in parent.findall(tag):
        t = el.find("text")
        if t is not None and t.text:
            out.append(t.text)
    return "\n".join(out)


def all_castext(question):
    """All CASText a student/teacher sees, where [[...]] tags may live."""
    chunks = [
        text_of(question, "questiontext"),
        text_of(question, "specificfeedback"),
        text_of(question, "generalfeedback"),
    ]
    return "\n".join(c for c in chunks if c)


def validate_question(question, qi, errors, warnings):
    name = (question.findtext("name/text") or f"#{qi}").strip()
    tag = f'[question "{name}"]'

    castext = all_castext(question)
    input_list = INPUT_RE.findall(castext)
    valid_list = VALID_RE.findall(castext)
    feedback_list = FEEDBACK_RE.findall(castext)
    used_inputs = set(input_list)
    validations = set(valid_list)
    used_prts = set(feedback_list)

    # Each tag should appear exactly once across all CASText; duplicates render twice.
    for label, lst in (("[[input:%s]]", input_list),
                       ("[[validation:%s]]", valid_list),
                       ("[[feedback:%s]]", feedback_list)):
        for item in set(lst):
            if lst.count(item) > 1:
                errors.append(f"{tag} {label % item} appears {lst.count(item)} times "
                              f"(it must appear exactly once, e.g. don't repeat "
                              f"[[feedback:..]] in both the question text and specific feedback).")

    declared_inputs = [i.findtext("name") for i in question.findall("input")]
    declared_input_set = set(filter(None, declared_inputs))
    declared_prts = [p.findtext("name") for p in question.findall("prt")]
    declared_prt_set = set(filter(None, declared_prts))

    # Inputs <-> tags
    for inp in used_inputs:
        if inp not in declared_input_set:
            errors.append(f"{tag} [[input:{inp}]] has no matching <input> element.")
        if inp not in validations:
            errors.append(f"{tag} [[input:{inp}]] has no matching [[validation:{inp}]] tag.")
    for inp in declared_input_set:
        if inp not in used_inputs:
            warnings.append(f"{tag} <input> '{inp}' is never placed with [[input:{inp}]] (unused?).")
    for v in validations:
        if v not in used_inputs:
            warnings.append(f"{tag} [[validation:{v}]] has no matching [[input:{v}]].")

    # duplicate input names
    seen = set()
    for n in declared_inputs:
        if n in seen:
            errors.append(f"{tag} duplicate <input> name '{n}'.")
        seen.add(n)

    # PRTs <-> tags
    for prt in used_prts:
        if prt not in declared_prt_set:
            errors.append(f"{tag} [[feedback:{prt}]] has no matching <prt> element.")
    for prt in declared_prt_set:
        if prt not in used_prts:
            warnings.append(f"{tag} <prt> '{prt}' is never shown with [[feedback:{prt}]] "
                            f"(ok if you show it inline another way).")

    # Per-PRT node + answernote checks
    for prt in question.findall("prt"):
        pname = (prt.findtext("name") or "?").strip()
        nodes = prt.findall("node")
        node_names = [n.findtext("name") for n in nodes]
        node_name_set = set(filter(None, node_names))
        if node_names and "0" not in node_name_set:
            warnings.append(f"{tag} PRT '{pname}' has no node named '0' (the tree normally starts at node 0).")
        ns = set()
        for n in node_names:
            if n in ns:
                errors.append(f"{tag} PRT '{pname}' duplicate node name '{n}'.")
            ns.add(n)

        notes = []
        for n in nodes:
            nn = n.findtext("name")
            for branch in ("true", "false"):
                nxt = (n.findtext(f"{branch}nextnode") or "").strip()
                if nxt and nxt != "-1" and nxt not in node_name_set:
                    errors.append(f"{tag} PRT '{pname}' node {nn} {branch}nextnode -> "
                                  f"'{nxt}', which is not a node or -1.")
                note = (n.findtext(f"{branch}answernote") or "").strip()
                if note:
                    if ";" in note or "|" in note:
                        errors.append(f"{tag} PRT '{pname}' answer note '{note}' "
                                      f"contains ';' or '|' (not allowed).")
                    notes.append(note)
                else:
                    warnings.append(f"{tag} PRT '{pname}' node {nn} {branch} branch has an empty answer note.")
        dup = {x for x in notes if notes.count(x) > 1}
        for d in dup:
            errors.append(f"{tag} PRT '{pname}' answer note '{d}' is not unique within the tree.")

        # qtest expected notes referencing this prt
        valid_notes = set(notes)
        for qt in question.findall("qtest"):
            for exp in qt.findall("expected"):
                if (exp.findtext("name") or "").strip() == pname:
                    en = (exp.findtext("expectedanswernote") or "").strip()
                    if en and en not in valid_notes:
                        warnings.append(f"{tag} qtest expects note '{en}' for PRT '{pname}', "
                                        f"which no branch produces (check the wiring).")

    if not declared_prts:
        warnings.append(f"{tag} has no <prt> — the question cannot mark anything.")
    if not question.findall("qtest"):
        warnings.append(f"{tag} has no <qtest> — add question tests (at least correct + a wrong answer).")

    # Randomised question with no deployed seeds fails through the STACK API.
    qv = text_of(question, "questionvariables")
    has_random = bool(re.search(r"\brand\w*\s*\(|\brandom_\w+\s*\(", qv))
    n_seeds = len(question.findall("deployedseed"))
    if has_random and n_seeds == 0:
        warnings.append(f"{tag} question variables use randomisation but there are no "
                        f"<deployedseed> entries. It will render once imported and deployed "
                        f"in Moodle, but fails through the STACK API/standalone renderer with "
                        f"'no deployed variants'. Add some <deployedseed> values.")

    # Randomised question should have a questionnote (variant fingerprint).
    qnote = text_of(question, "questionnote").strip()
    if has_random and not qnote:
        warnings.append(f"{tag} randomised question has an empty <questionnote>. Add a variant "
                        f"fingerprint that displays the randomised variables (e.g. "
                        f"\\(a={{@a@}}\\)) so variants are distinguishable and per-seed reporting "
                        f"works.")

    # "Simplify" smell in the question stem (Sangwin: name the operation instead).
    qtext = text_of(question, "questiontext")
    if re.search(r"\bsimplif(y|ies|ied|ication)\b", qtext, re.IGNORECASE):
        warnings.append(f"{tag} the question text uses 'simplify', which is ambiguous. Prefer a "
                        f"specific operation: expand, factorise, collect like terms, write as a "
                        f"single fraction, rationalise the denominator, etc.")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    total_err = 0
    for path in argv[1:]:
        errors, warnings = [], []
        try:
            tree = ET.parse(path)
        except ET.ParseError as e:
            print(f"FAIL  {path}: not well-formed XML: {e}")
            total_err += 1
            continue
        root = tree.getroot()
        questions = root.findall(".//question[@type='stack']")
        if not questions:
            warnings.append("No <question type=\"stack\"> elements found.")
        for qi, q in enumerate(questions, 1):
            validate_question(q, qi, errors, warnings)

        print(f"\n=== {path} : {len(questions)} STACK question(s) ===")
        for w in warnings:
            print(f"  WARN  {w}")
        for e in errors:
            print(f"  ERROR {e}")
        if not errors and not warnings:
            print("  OK — no issues found.")
        elif not errors:
            print(f"  OK — {len(warnings)} warning(s), 0 errors.")
        else:
            print(f"  {len(errors)} error(s), {len(warnings)} warning(s).")
        total_err += len(errors)

    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
