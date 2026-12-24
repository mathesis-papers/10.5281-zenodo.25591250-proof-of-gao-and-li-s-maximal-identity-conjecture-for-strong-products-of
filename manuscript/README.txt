Proof of Gao and Li's maximal identity conjecture for strong products of paths
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The bibliography is part of note.tex. The output is note.pdf.

Section 4 links the Lean proof of Corollary 3 and the definitions for
the all-sink criterion. Sections 1 to 3 give the exponent bound and the
consequence for a single leaf. Section 4 gives the individual sink
calculation for two rows.

Run python3 check.py with Python 3.9 or newer and assertions enabled.
Only the standard library is needed. It checks 28 boards and 714 sink
choices for 2 <= i <= j <= 8. The rows give examples. The final line
lists the qualifying pairs (2, 2), (2, 4) and (2, 7).

Grounding one vertex gives a fixed reduced Laplacian. The least common
denominator of its inverse is the group exponent since an integer kills
the cokernel exactly when multiplying the inverse by it clears all
denominators. The adjugate tests equation (1) for each sink using this
same matrix. The code also checks the tree and group order bounds.
