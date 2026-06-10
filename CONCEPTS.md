# Concept Map — visual-linear-algebra

Tracks every foundational concept: where it is **introduced with explanation** and where it is
**referenced** — with a brief recall, or silently without re-explanation (a gap).

**Legend**
- `I` — introduced here, with explanation
- `R` — recalled with a brief reminder (acceptable)
- `GAP` — used without prior introduction or recall (needs fixing)
- `FWD` — forward-referenced to a later lesson; note the target lesson

Section references use `NN §heading` (e.g. `01 §magnitude`).

**Workflow**
1. Before writing a lesson: read the main table — everything listed is already established and free to use.
2. While writing: every concept not yet in the main table must be introduced here or flagged FWD.
3. After writing: add newly introduced concepts to the main table; log any gaps found; update the writing checklist below.

---

## Foundational math concepts — written lessons only

| Concept | Introduced | Referenced in later lessons | Notes |
|---|---|---|---|
| Scalar | `01 §intro` | — | |
| Vector (direction + magnitude) | `01 §intro` | — | |
| Components (x, y) | `01 §first vector` | — | |
| Magnitude / length | `01 §magnitude` | — | |
| Pythagorean theorem | `01 §magnitude` | — | Stated: a² + b² = c² |
| Right triangle (hypotenuse, adjacent, opposite) | `01 §direction` | — | Recalled within 01 at §SOH-CAH-TOA |
| Greek letter θ (theta) | `01 §direction` | — | |
| sin — SOH (opposite/hypotenuse) | `01 §SOH-CAH-TOA` | — | |
| cos — CAH (adjacent/hypotenuse) | `01 §SOH-CAH-TOA` | — | |
| tan — TOA (opposite/adjacent) | `01 §SOH-CAH-TOA` | — | |
| arctan / inverse trig | `01 §from tan to angle` | — | |
| arctan2 | `01 §why arctan breaks` | — | |
| Unit vector / normalizing | `01 §unit vectors` | — | Hat notation v̂ introduced here |
| Unit circle | `01 §unit circle` | — | |
| Scalar multiplication (preview) | `01 §scaling preview` | `02 §linear combinations` | Formal treatment in Lesson 02 |
| Vector addition (tip-to-tail) | `02 §vector addition` | — | |
| Linear combination (c₁v₁ + c₂v₂) | `02 §linear combinations` | — | |
| Span | `02 §span` | — | Set of all reachable linear combinations |
| Linear independence | `02 §linear independence` | — | Neither vector is a scalar multiple of the other |
| Basis | `02 §basis vectors` | — | Minimal spanning set; coordinates are coefficients |
| Standard basis î, ĵ | `02 §basis vectors` | — | Hat notation î, ĵ introduced here |
| Coordinate system as constructed choice | `02 §grid is constructed` | — | |
| np.linalg.matrix_rank | `02 §linear independence` | — | Returns number of independent columns |
| np.linalg.solve(A, b) | `02 §custom basis` | — | Finds x such that A @ x = b |
| np.column_stack | `02 §custom basis` | — | Stacks 1D arrays as columns of a 2D matrix |

*Fill in "Referenced in later lessons" as subsequent notebooks are written.*

---

## Gaps requiring action — written lessons only

| # | Location | Concept used | Gap type | Fix |
|---|---|---|---|---|
| ~~1~~ | ~~`01 §magnitude`~~ | ~~Pythagorean theorem~~ | ~~Fixed~~ | Stated in `01 §magnitude`. |

*No open gaps in written lessons.*

---

## Writing checklist — upcoming lessons

Use this when starting a new lesson. Concepts to introduce come from CURRICULUM.md objectives.
Pre-identified gaps are things to watch for — they were flagged during earlier writing and must be
addressed in the lesson noted.

---

### ~~Lesson 02 — Span, Linear Combinations, and Basis~~ ✅ Written

All concepts introduced. See main table entries `02 §*`.

---

### Lesson 03 — Linear Transformations and Matrices

**Concepts to introduce:**
- Linear transformation — preserves vector addition and scalar multiplication
- Matrix — encodes a transformation by recording where basis vectors land
- 2×2 and 3×3 matrix-vector multiplication
- Identity matrix
- Rotation, scaling, shear as linear transformations
- 3D vectors (first proper 3D content; CLAUDE.md: "3D enters properly in lesson 03")
- 3D magnitude — √(x² + y² + z²), same pattern as 2D

**Can use freely:** everything from 01–02 (scalar, vector, components, magnitude, unit vector, vector addition, linear combination, span, basis, î/ĵ, np.linalg.matrix_rank, np.linalg.solve)

**Code to introduce:** `np.array([[...],[...]])`, `A @ v` (`@` operator explained), `np.eye(n)`

---

### Lesson 04 — Matrix Multiplication as Composition

**Concepts to introduce:**
- Matrix multiplication as function composition (AB means "apply B first, then A")
- Non-commutativity (AB ≠ BA) with geometric explanation
- Transpose Aᵀ — geometric meaning
- Identity matrix as neutral element (Iv = v)

**Code to introduce:** `A @ B`, `.T`

---

### Lesson 05 — The Determinant

**Concepts to introduce:**
- Determinant of a 2×2 matrix (ad − bc)
- Determinant of a 3×3 matrix via cofactor expansion
- Determinant as signed area / volume scaling factor
- det = 0 → transformation collapses dimension → non-invertible
- Sign of determinant → orientation (positive = preserves, negative = flips)
- 3×3 determinant formula (needed by Lesson 10 cross product)

**Code to introduce:** `np.linalg.det(A)` shown after hand computation

---

### Lesson 06 — Systems of Equations, Column Space, Null Space

**Concepts to introduce:**
- System Ax = b
- Gaussian elimination / row reduction
- Three cases: unique, infinite, no solution — with geometric interpretation
- Column space — what Ax can reach
- Null space — what Ax sends to zero
- Matrix inverse A⁻¹

**Code to introduce:** `np.linalg.solve(A, b)`, `np.linalg.inv(A)`

---

### Lesson 07 — The Four Fundamental Subspaces

**Concepts to introduce:**
- Row space, left null space (completing the four)
- Column space and null space are orthogonal complements
- Row space and left null space are orthogonal complements
- Rank and the rank-nullity theorem
- Fundamental theorem of linear algebra

**Code to introduce:** `np.linalg.matrix_rank`

---

### Lesson 08 — Dot Product and Projection

**Concepts to introduce:**
- Dot product — component formula: a·b = a₁b₁ + a₂b₂ + …
- Dot product — geometric: shadow × |b|, angle formula a·b = |a||b|cosθ
- Perpendicular vectors → dot product = 0
- Duality perspective: a fixed dot product is a linear map from nD to 1D
- Projection of a onto b: proj_b(a) = (a·b̂)b̂

**Pre-identified gaps to fix in this lesson:**
- **cos recall**: "why the shadow has length |a|cosθ" — add one-line recall: "cos θ is the ratio of the adjacent side to the hypotenuse (SOH-CAH-TOA, Lesson 01), so adjacent = hypotenuse × cos θ = |a|cosθ."
- **cosine subtraction identity**: if the derivation invokes `cos(α−β) = cosα cosβ + sinα sinβ`, state it explicitly or put it in a `<details>` block — do not invoke it by name only.

**Code to introduce:** `v.dot(w)`, `v.project_onto(w)`

---

### Lesson 09 — Orthogonality, Gram-Schmidt, Least Squares

**Concepts to introduce:**
- Orthogonality — zero dot product
- Orthonormal basis
- Gram-Schmidt process — repeated projection
- Least squares: minimise |Ax − b|², normal equations AᵀAx = Aᵀb
- QR decomposition

**Code to introduce:** `np.linalg.qr`, `np.linalg.lstsq`, `A.T @ A`, `A.T @ b`

---

### Lesson 10 — Cross Product

**Concepts to introduce:**
- Cross product a × b — direction (right-hand rule), magnitude |a||b|sinθ
- Anti-commutativity: b × a = −(a × b)
- Cross product formula derived from the 3×3 determinant (Lesson 05 pays off here)

**Pre-identified gaps to fix in this lesson:**
- **sin recall**: before the magnitude formula |a × b| = |a||b|sinθ, add one-line recall: "sin θ is the ratio of the opposite side to the hypotenuse (SOH-CAH-TOA, Lesson 01) — and sin(0°) = 0, so parallel vectors have zero cross product."

**Code to introduce:** `v.cross(w)`, `np.cross`

---

### Lesson 11 — Eigenvectors and Eigenvalues

**Concepts to introduce:**
- Eigenvector / eigenvalue: Av = λv
- Geometric interpretation: directions a transformation does not rotate
- Characteristic equation: det(A − λI) = 0
- Diagonalisation: A = PDP⁻¹

**Code to introduce:** `np.linalg.eig(A)` with full explanation of output arrays

---

### Lesson 12 — Change of Basis

**Concepts to introduce:**
- Change of basis matrix
- Same vector, different coordinates in different bases
- Eigenvectors as a basis — transformation becomes diagonal in eigenbasis

**Code to introduce:** constructing and applying change of basis matrices

---

### Lesson 13 — Singular Value Decomposition

**Concepts to introduce:**
- SVD: A = UΣVᵀ
- U, Σ, Vᵀ geometrically: rotate → scale → rotate
- Singular values and what they measure
- Low-rank approximation

**Code to introduce:** `np.linalg.svd(A)` with full explanation; reconstructing A

---

### Lesson 14 — Abstract Vector Spaces

**Concepts to introduce:**
- The 8 axioms defining a vector space
- Functions, polynomials, signals as vector spaces
- Fourier series as change of basis in an infinite-dimensional function space
- Differential equations as linear transformations on function spaces (preview of next course)
