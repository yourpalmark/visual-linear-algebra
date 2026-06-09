# Concept Map — visual-linear-algebra

Tracks every foundational concept: where it is **introduced with explanation** and where it is
**referenced** — with a brief recall, or silently without re-explanation (a gap).

**Legend**
- `I` — introduced here, with explanation
- `R` — recalled with a brief reminder (acceptable)
- `GAP` — used without prior introduction or recall (needs fixing)
- `FWD` — forward-referenced to a later lesson; note the target lesson

Section references use `NN §heading` (e.g. `01 §magnitude`).

---

## Foundational math concepts

| Concept | Introduced | Referenced in | Notes |
|---|---|---|---|
| Scalar | `01 §intro` | `02 §scaling` (R) | Re-defined with etymology in 02 |
| Vector (direction + magnitude) | `01 §intro` | `02 §intro` (R) | |
| Components (x, y) | `01 §first vector` | throughout | |
| Magnitude / length | `01 §magnitude` | `02 §third dimension` (R) | |
| Pythagorean theorem | `01 §magnitude` (stated, not proved — assumed prior knowledge) | `02 §third dimension` (GAP) | Theorem itself never stated as a sentence; assumed |
| Right triangle (hypotenuse, adjacent, opposite) | `01 §direction` | `01 §SOH-CAH-TOA` (R), `02 §dot product shadow` (GAP) | Triangle geometry not recalled in 02 shadow derivation |
| Greek letter θ (theta) | `01 §direction` | `02 §dot product` (R) | |
| sin — SOH (opposite/hypotenuse) | `01 §SOH-CAH-TOA` | `02 §cross product` (GAP) | Used in `\|a×b\| = \|a\|\|b\|sinθ` without recall |
| cos — CAH (adjacent/hypotenuse) | `01 §SOH-CAH-TOA` | `02 §dot product shadow` (GAP), `02 §dot product derivation` (R) | "Why shadow has length \|a\|cosθ" does not re-explain cos = adj/hyp |
| tan — TOA (opposite/adjacent) | `01 §SOH-CAH-TOA` | — | Not revisited in 02 |
| arctan / inverse trig | `01 §from tan to angle` | — | |
| arctan2 | `01 §why arctan breaks` | — | |
| Unit vector / normalizing | `01 §unit vectors` | `02 §dot product derivation` (R), `02 §projection` (R) | Hat notation v̂ introduced in 01 |
| Unit circle — coordinates (cos α, sin α) | `01 §unit circle` | `02 §dot product derivation` (R) | 02 explicitly references unit circle |
| Scalar multiplication / scaling | `01 §scaling preview` (preview) | `02 §scaling` (I, formal) | |
| 3D vectors | `02 §third dimension` | throughout 02 | |
| 3D magnitude | `02 §third dimension` | — | |
| Vector addition / tip-to-tail rule | `02 §addition` | — | |
| Commutativity (a+b = b+a) | `02 §addition` | — | |
| Vector subtraction / negation (−b) | `02 §subtraction` | — | |
| Dot product — component formula | `02 §dot product` | — | |
| Dot product — geometric (shadow × \|b\|) | `02 §dot product` | `02 §projection` (R) | |
| Perpendicular → dot product = 0 | `02 §dot product` | `02 §projection` (R) | |
| Cosine subtraction identity | — | `02 §dot product derivation` (GAP) | Invoked by name only: "matches the cosine subtraction identity" — never stated |
| Cross product / right-hand rule | `02 §cross product` | — | |
| 3×3 determinant | — | `02 §cross product` (FWD → `07 §determinants`) | "From the 3×3 determinant" with no explanation |
| Projection formula | `02 §projection` | — | |

---

## Gaps requiring action

| # | Location | Concept used | Gap type | Recommended fix |
|---|---|---|---|---|
| 1 | `01 §magnitude` | Pythagorean theorem | Assumed prior knowledge, never stated | Add one sentence: "The Pythagorean theorem says that in a right triangle, the square of the hypotenuse equals the sum of squares of the other two sides." |
| 2 | `02 §dot product` — "Why the shadow has length \|a\| cos θ" | cos = adjacent / hypotenuse | Used without re-explaining | Add a one-line recall: "cos θ is the ratio of the adjacent side to the hypotenuse — from SOH-CAH-TOA in lesson 01." Then: "so adjacent = hypotenuse × cos θ = \|a\| cos θ." |
| 3 | `02 §dot product derivation` | Cosine subtraction identity | Used by name, never stated | Add inline: state the identity (cosα cosβ + sinα sinβ = cos(α−β)) and note it is a standard trig identity; or add a `<details>` block with a brief geometric explanation. |
| 4 | `02 §cross product` | sin θ (from SOH-CAH-TOA) | No recall from 01 | Add one line before the magnitude formula recalling that sin θ is the ratio of the opposite side to the hypotenuse — and that sin(0°) = 0 when the vectors are parallel. |
| 5 | `02 §cross product` | 3×3 determinant | Forward reference with no explanation | Add: "The derivation uses the 3×3 determinant — covered fully in Lesson 07." |

---

## Lessons 03–10 — placeholder rows

Fill these in as each notebook is written. Replace free-text lists with proper rows in the main table above.

| Lesson | Concepts to introduce |
|---|---|
| `02_span_basis.ipynb` | span, linear combinations, basis vectors |
| `03_linear_transformations.ipynb` | linear maps, rotation, scaling, shear; matrix as transformation |
| `04_matrix_composition.ipynb` | matrix multiplication as composition of transformations |
| `05_determinants.ipynb` | area, volume, orientation, invertibility |
| `06_systems.ipynb` | Gaussian elimination, column space, null space |
| `07_four_subspaces.ipynb` | the four fundamental subspaces |
| `08_dot_product.ipynb` | dot product, projection, duality |
| `09_orthogonality.ipynb` | Gram-Schmidt, orthonormal bases, least squares |
| `10_cross_product.ipynb` | cross product grounded in the determinant |
| `11_eigenvectors.ipynb` | eigenvalue, eigenvector, characteristic equation |
| `12_change_of_basis.ipynb` | change of basis |
| `13_svd.ipynb` | singular values, SVD decomposition, geometric interpretation |
| `14_abstract_vector_spaces.ipynb` | abstract vector spaces — the finale |
