# Corrections to the row-memory preprint

The revised [paper](paper/main.pdf) and [source](paper/main.tex) supersede the exposition in [the earlier edition](https://github.com/0thernes/erdos142-row-memory-behrend-2505332611/tree/935a6abc80b40e8382ab6f988d7acf672a24936c). The Lean propositions and the deposited witness have not changed.

## Mathematical scope

- **Rate and constant.** The sub-eigenfunction gives a lower growth rate. It does not identify the operator's spectral radius. The coefficient 2.505332611 is admissible for the eventual integer lower bound. Optimality and priority remain unproved.
- **Transfer.** In [LatticeBridge.lean](lean/RowMemoryBehrend/LatticeBridge.lean), the integer theorem uses a positive dilation, a weak volume inequality and a strict inequality on the exponent. The group theorem uses a power-of-two dilation, a strict volume inequality and an odd modulus of at least three. The dimension may depend on the desired rate.
- **Indexing.** At recursion depth $d+1$, the input has dimension $d+2$ and the tail has dimension $d+1$. The old branch formulas assigned the wrong dimension to their tails. Compare [the recursion](lean/RowMemoryBehrend/RowTowerGeom.lean).
- **Trimming.** The volume-loss estimate in [RowTowerVol.lean](lean/RowMemoryBehrend/RowTowerVol.lean) assumes $|b(t)x-1/2|\ge\delta$ in addition to validity of the state and $0<\delta\le 1/20$. The initial state satisfies this condition. A recursive state exactly on the cut is excluded by the trimmed definition.
- **Comparisons.** Five declarations compare fixed decimal constants. Only two of the named comparison declarations establish strict eventual inequalities for the Roth number. See [Main.lean](lean/RowMemoryBehrend/Main.lean).
- **Tables.** The JSON witness has 32,769 grid values. Each depth-15 tree has 32,768 left-endpoint leaves. Each prefix recurrence compares 32,767 adjacent pairs because the last leaf has no successor in the tree. The new [table reader](check_witness_tables.py) reconstructs all four arrays and checks their order and values. The minimum affine-slope slack is 17,967,231,950,796,800 at cell 4,309.
- **Coefficient.** The negative-side coefficient is $4147/100000$. The previous denominator of 10000 made it ten times too large in print. Both [the real definition](lean/RowMemoryBehrend/Params.lean) and [its rational implementation](lean/RowMemoryBehrend/CertCore.lean) use the correct value.
- **Interpolation.** The grid and breakpoint tests use different margins. At each non-grid breakpoint the comparison is against $\lambda W+5/(16n^2)$. On each mark interval the proof uses continuity up to the endpoints and a nonpositive second derivative in the interior. It needs no derivative at the knots.

## A counterexample to the unrestricted trimming estimate

At depth one, the valid state $(647/1536,0,1,0)$ lies exactly on the cut. The original tower has volume $1/4$ and every positive trim is empty. At $\delta=1/1000$, the proposed bound without the separation hypothesis gives only $1/25$. For every $C>0$ and every $\delta_0>0$, one can choose $0<\delta\le\min(\delta_0,1/20)$ so that the loss exceeds $C\delta$. The initial state used for the progression-free construction stays away from the cut. Its volume estimate is unaffected.

[Lean proof](lean/TrimCut.lean) · [Supplement](paper/TrimCut.pdf) · [Source](paper/TrimCut.tex)

## Reproduction

Use [the reproduction guide](REPLICATION.md). The earlier command without options regenerates a separate witness. The read-only replay now checks the deposited witness and all three negative controls against their receipt. The transcript checker requires 23 distinct declarations with their expected dependencies. The five type checks are separate examples.

The original runner shutdown and Palomar memory failure are documented in the [README](README.md). Local checker reports establish only the checks recorded there. No registry certificate, external peer review or solution of the unrestricted problem is claimed.
