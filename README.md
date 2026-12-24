# Proof of Gao and Li's maximal identity conjecture for strong products of paths

**Authors:** Haobo Ma, Wenlin Zhang

We prove Gao and Li's Conjecture 6.2 (arXiv:2008.10079v1, §6, p. 23) by bounding the exponent of the sandpile group. For 2 ≤ i ≤ j, the maximal stable configuration on P_i ⊠ P_j is the recurrent identity for every sink exactly when i = 2 and either j = 2 or j ≡ 1 mod 3. Gao and Li proved the two-row case. For 3 ≤ i ≤ j, even attaching a leaf at any vertex cannot produce a common recurrent identity.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25591251](https://doi.org/10.5281/zenodo.25591251)
- Concept DOI: [https://doi.org/10.5281/zenodo.25591250](https://doi.org/10.5281/zenodo.25591250)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [gao-li-2020-conjecture-6-2](https://mathesis-omega-research.apps.chrono-ai.fun/papers/gao-li-2020-conjecture-6-2?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Proof of Gao and Li's maximal identity conjecture for strong products of paths. Mathesis, version 3. https://doi.org/10.5281/zenodo.25591251

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/StatisticalMechanics/Sandpiles/GaoLiWideExclusion.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/StatisticalMechanics/Sandpiles/GaoLiWideExclusion.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/StatisticalMechanics/Sandpiles/GaoLiWideExclusion.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
