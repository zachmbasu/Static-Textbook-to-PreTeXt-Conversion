"""Render every question spec to source/stack/*.xml.

Imports are deliberately unguarded: a spec module that fails to import is a bug
that must surface loudly, not silently drop a batch of questions from the build.
"""
from pathlib import Path
from stackgen import write_all

from q_nowtry import NT
from q_ex_ab import EX_AB
from q_ex_cf import EX_CF
from q_review import RV
from q2_ab import EX2_AB
from q2_nt import NT2
from q2_c import EX2_C
from q2_de import EX2_DE
from q2_fg import EX2_FG
from q2_hi import EX2_HI
from q2_rev import RV2

ALL = NT + EX_AB + EX_CF + RV + EX2_AB + NT2 + EX2_C + EX2_DE + EX2_FG + EX2_HI + RV2

if __name__ == "__main__":
    OUT = Path(__file__).parent / "source" / "external" / "stack"
    write_all(ALL, OUT)
    print(f"  now try this: {len(NT)}")
    print(f"  exercises 1A-1B: {len(EX_AB)}")
    print(f"  exercises 1C-1F: {len(EX_CF)}")
    print(f"  review: {len(RV)}")
    print(f"  ch2 2A/2B exercises: {len(EX2_AB)}")
    print(f"  ch2 now try this: {len(NT2)}")
    print(f"  ch2 section 2C: {len(EX2_C)}")
    print(f"  ch2 sections 2D-2E: {len(EX2_DE)}")
    print(f"  ch2 sections 2F-2G: {len(EX2_FG)}")
    print(f"  ch2 sections 2H-2I: {len(EX2_HI)}")
    print(f"  ch2 review: {len(RV2)}")
