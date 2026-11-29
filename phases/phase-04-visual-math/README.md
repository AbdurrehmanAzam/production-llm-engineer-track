# Phase 4 · Visual math and transformer intuition

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 22 | 2 | Pure-NumPy cosine similarity matrix; attention explained aloud |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 4](../../docs/roadmap-v2.md#phase-4--visual-math-and-transformer-intuition). Evidence in the repo today: none yet; the folders are placeholders.

You need to understand why attention works, not derive it from first principles, so 3Blue1Brown plus one hands-on NumPy script is the whole approach. About 22 hours over 2 weeks (v1 had 20; v2 adds the transformer and attention videos v1 promised but never listed). Do not open MIT OpenCourseWare or a textbook.

**Lab.** Write a pure-NumPy script that computes cosine similarity across a batch of vectors, plus a pairwise similarity matrix for N vectors. The same code reappears in your Phase 6 embedding evaluation, so build it once, here.

```math
\cos(\theta) = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
```

**Gate.** Identical vectors give 1, orthogonal vectors give 0, opposite vectors give -1, and a zero vector is handled without a crash. Then explain in two minutes what the query, key and value do in attention.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 4.1 Linear algebra (4 days) | `4.1-linear-algebra` |
| 4.2 Calculus (3 days) | `4.2-calculus` |
| 4.3 Statistics (3 days) | `4.3-statistics` |
| 4.4 Neural network and transformer intuition (3 days) | `4.4-neural-networks` |
| Lab: cosine similarity and the NumPy network | [`projects/neural-net-from-scratch`](../../projects/neural-net-from-scratch) |

**Notebooks.** The NumPy network code-along runs in a free Colab notebook, not on the laptop. Export the notebook to [`projects/kaggle-runs/`](../../projects/kaggle-runs) and write the GPU name (if any) in its first cell.

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`
- [ ] Exported notebook committed to `projects/kaggle-runs/` with the GPU name in its first cell

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
