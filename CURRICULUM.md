# Curriculum — math-linear-algebra

The teaching philosophy, lesson-by-lesson objectives, prerequisite chains, and structural flags.
This is the document CLAUDE consults before writing or extending any lesson.

---

## Teaching philosophy

### Mathematics first

This course prioritises **geometric intuition before algebraic machinery**. Every concept is
introduced visually and concretely before the formula arrives. The arc is:

1. **See it** — a nature analogy or real-world scenario builds intuition
2. **Feel it** — an interactive widget makes the concept physical and explorable
3. **Name it** — the formula formalises what the student already understands intuitively
4. **Use it** — a real-world application (ML, graphics, physics) shows why it matters

The course is written for someone who is intelligent and motivated but does **not** have a
mathematics degree. Concepts taken for granted in a university course — Pythagorean theorem,
SOH-CAH-TOA, what a right triangle's sides are called — must be stated, even if briefly.
See CONCEPTS.md for the full concept-tracking policy.

### Programming second — but taught, not hidden

Code is secondary to the math, but it is still **taught**. A student finishing a notebook
should understand both the linear algebra concept and the idiomatic Python behind it.

The programming layer follows its own arc across the course:

- **Early lessons (01–02):** Introduce the `Vector` class. Show `__init__`, what gets stored,
  how `v.x` and `v.magnitude()` connect to the underlying data. Every library call — `np.dot`,
  `np.cross`, `ax.quiver` — gets a comment or inline explanation the first time it appears.
  Code is kept simple: one concept per cell, no abstractions beyond what the math requires.

- **Middle lessons (03–05):** Introduce NumPy arrays directly as the natural representation
  for matrices. Show `@` for matrix multiplication, `np.linalg.inv`, `np.eye`. Connect each
  operation back to the math just taught. The student starts seeing patterns — how the same
  NumPy idioms recur across problems.

- **Later lessons (06–10):** Code becomes more expressive. Multi-step algorithms (Gaussian
  elimination, Gram-Schmidt) are written out step by step so the student can trace the
  math in the code. NumPy's built-in solvers (`np.linalg.solve`, `np.linalg.svd`) appear
  alongside hand-rolled versions — not as black boxes, but with the connection to the
  algorithm made explicit.

**The rule:** every piece of code a student reads must reflect how things are actually done in
Python, NumPy, and matplotlib. No invented workarounds. No premature abstractions. The code
teaches good habits alongside correct results.

**What this means in practice:**

- Trace instantiation: when a class is used, show `__init__` and what gets stored.
- Trace method calls: show that `v.dot(w)` becomes `Vector.dot(v, w)` — connect call site to code.
- Annotate library calls: `np.arctan2(y, x)` gets a comment the first time; `ax.quiver` gets one
  the first time. Anything a reader couldn't guess from the name alone must be explained.
- Introduce variables before using them. If a name appears without context, the reader is guessing.

### The 2D → 3D → nD teaching arc

Every concept follows the same three-stage arc:

- **2D first** — everything is visible on screen; widgets let the student feel it
- **3D next** — extend the idea into space; still visualisable
- **nD generalisation** — the algebraic pattern; visualised as heatmaps or component arrays

Lesson 01 is the exception: stays 2D throughout, closes with a brief nD teaser.
3D is introduced properly at the start of lesson 02.

### The overall arc

| Phase | Lessons | What the student is building |
| --- | --- | --- |
| **Geometric foundation** | 01–02 | Vectors as objects with direction and magnitude; how they combine |
| **Algebraic structure** | 03–04 | The rules that govern sets of vectors; matrices as a notation |
| **Transformation** | 05–07 | Matrices as actions on space; measuring those actions |
| **Synthesis** | 08–10 | The deep ideas that tie everything together: eigenvectors, orthogonality, SVD |

---

## Lesson objectives and prerequisites

Each entry states what the student should be able to **do** after the lesson, and what
they must already understand to follow it. If a lesson begins without these prerequisites
being met, the lesson will feel unmotivated or confusing.

---

### Lesson 01 — Vectors

`01_vectors.ipynb`

**After this lesson, a student can:**

- Explain what a vector is and how it differs from a scalar
- Read and write a 2D vector as a pair of components (x, y)
- Compute the magnitude of a 2D vector using the Pythagorean theorem
- Identify the right triangle hidden inside a 2D vector (hypotenuse, adjacent, opposite)
- Apply SOH-CAH-TOA to find the direction angle θ using arctan2
- Explain why plain arctan fails and why arctan2 is needed
- Normalize a vector to produce a unit vector (pure direction, length 1)
- State the hat notation v̂ and what it promises
- Recognise that all three formulas (magnitude, angle, normalization) extend to n dimensions

**Code concepts introduced in this lesson:**

- The `Vector` class: `__init__`, stored data, `v.x` / `v.y` properties
- `v.magnitude()`, `v.angle()`, `v.normalize()` — connect call to implementation
- `np.sqrt`, `np.arctan2` — annotated on first use
- `ax.annotate` for drawing arrows, `ax.plot` for dashed component lines

**Prerequisites:** None. This is the starting point. The lesson introduces all foundational
geometry from scratch. Pythagorean theorem and SOH-CAH-TOA are stated (not proved),
not assumed silently.

**Real-world anchors:** wind/velocity, brushstroke force/angle, word embeddings (nD preview)

---

### Lesson 02 — Vector Operations

`02_vector_operations.ipynb`

**After this lesson, a student can:**

- Describe what a 3D vector is and extend magnitude to √(x²+y²+z²)
- Add and subtract two vectors using both the component formula and the tip-to-tail construction
- Explain why a − b points from b's tip to a's tip
- Scale a vector by a scalar and predict the result (direction, magnitude, sign)
- Compute the dot product using the component formula (multiply matching components, sum)
- Explain what the dot product measures geometrically (shadow × |b|)
- Derive the angle formula a·b = |a||b|cosθ from the component formula
- Explain why perpendicular vectors always dot to zero
- Compute the cross product of two 3D vectors from the formula
- Apply the right-hand rule to determine the direction of a × b
- State why cross product magnitude equals |a||b|sinθ (area of the parallelogram)
- Compute the projection of vector a onto vector b using proj\_b(a) = (a·b̂)b̂

**Code concepts introduced in this lesson:**

- `v + w`, `v - w`, `s * v` as operator overloads — connect to `__add__`, `__sub__`, `__mul__`
- `v.dot(w)`, `v.cross(w)`, `v.project_onto(w)` — show the implementation
- `ax.quiver` for 3D arrows (annotated on first use)
- `mpl_toolkits.mplot3d` — 3D axes setup, `view_init`, `ax.disable_mouse_rotation`
- matplotlib widget pattern: `fig.add_axes`, `mwidgets.Slider`, `on_changed`, `draw_idle`

**Prerequisites:**

- Lesson 01 (vectors, magnitude, components, unit vectors, hat notation)
- SOH-CAH-TOA: cos = adjacent/hypotenuse is used directly in the dot product derivation
- sin = opposite/hypotenuse is used in the cross product magnitude formula

**Real-world anchors:** swimming across a current (addition); camera direction (subtraction);
cosine similarity in ML (dot product); surface normals in 3D graphics (cross product);
least-squares shadow intuition (projection)

**⚠ Structural flag — lesson density:**
Lesson 02 covers seven distinct topics (3D intro, add, subtract, scale, dot, cross, project).
This is the densest lesson in the course. Each topic must be a clearly separated section.
Each section must be self-contained enough that a student can pause and return. If the lesson
grows further, cross product and projection are the natural candidates to split into a
dedicated lesson (e.g. "02b — Cross Product and Projection").

**⚠ Structural flag — forward reference to determinants:**
The cross product formula comes from the 3×3 determinant, which is not taught until lesson 07.
This must remain a forward reference, clearly labelled: "The derivation uses the 3×3
determinant — you will see exactly why in Lesson 07." Do not derive it here. Do not leave
the reference unlabelled (see CONCEPTS.md gap #5).

---

### Lesson 03 — Vector Spaces

`03_vector_spaces.ipynb`

**After this lesson, a student can:**

- Explain what it means for a set of vectors to *span* a space
- Test whether two or more vectors are linearly independent
- Identify a basis for a 2D or 3D vector space
- State the dimension of a vector space
- Explain why the standard basis vectors (e₁, e₂, ...) form a basis
- Recognise that any vector can be expressed as a unique linear combination of basis vectors

**Code concepts introduced in this lesson:**

- Working with lists of vectors; iterating over a set of vectors
- `np.linalg.matrix_rank` to test independence
- Visualising span as a swept region (parametric plotting)

**Prerequisites:**

- Lesson 01 (vectors, components, scaling)
- Lesson 02 §addition and §scaling (linear combinations are addition + scaling)

**Real-world anchors:** RGB colour as a 3D vector space; word embeddings spanning a meaning-space

**Note:** This lesson is intentionally abstract. The visualisations carry the full weight of
making span and independence concrete — especially the "try to reach every point" framing.
If the visualisations are weak, this lesson will feel like pure formalism.

---

### Lesson 04 — Matrices

`04_matrices.ipynb`

**After this lesson, a student can:**

- Read matrix notation: rows, columns, dimensions (m × n)
- Multiply a matrix by a vector (Ax)
- Multiply two matrices together (AB), including when it is and isn't defined
- Identify the identity matrix I and explain what Iv = v means
- Explain matrix-vector multiplication as a weighted sum of columns

**Code concepts introduced in this lesson:**

- `np.array([[...], [...]])` — 2D arrays as matrices
- `A @ v` for matrix-vector multiplication (the `@` operator, introduced and explained)
- `np.eye(n)` for the identity matrix
- `A.shape`, `A.T` (transpose) — introduced with explanation

**Prerequisites:**

- Lesson 01 (vectors)
- Lesson 02 §addition, §scaling (matrix-vector multiplication is scaling + addition of columns)
- Lesson 03 (column space intuition — what Ax actually reaches)

**Real-world anchors:** image transformations in Photoshop/Illustrator; neural network layers

---

### Lesson 05 — Linear Transformations

`05_linear_transformations.ipynb`

**After this lesson, a student can:**

- Interpret a 2D matrix as a transformation of the plane
- Construct matrices for rotation, scaling, and shear
- Compose two transformations by multiplying their matrices
- Explain why matrix multiplication is not commutative (AB ≠ BA in general)
- Recognise that a matrix is completely defined by what it does to the basis vectors

**Code concepts introduced in this lesson:**

- Building transformation matrices from known actions on basis vectors
- `A @ B` for composition — connect to the geometric "apply B then A" order
- Animating or sliding a transformation parameter and redrawing the grid

**Prerequisites:**

- Lesson 04 (matrices, matrix-vector multiplication)
- Lesson 03 (basis — transformations are defined by what they do to basis vectors)

**Real-world anchors:** 2D game transforms; CSS transforms; image warping in Photoshop

---

### Lesson 06 — Systems of Equations

`06_systems_of_equations.ipynb`

**After this lesson, a student can:**

- Write a system of linear equations as the matrix equation Ax = b
- Apply Gaussian elimination (row reduction) to solve a system
- Identify the three cases: unique solution, infinitely many solutions, no solution
- Interpret each case geometrically (intersecting lines/planes)
- Explain what it means for a matrix to be invertible

**Code concepts introduced in this lesson:**

- Implementing Gaussian elimination step by step in code (algorithm tracing)
- `np.linalg.solve(A, b)` — shown alongside the hand-rolled version, not instead of it
- Row operations as array slicing and arithmetic

**Prerequisites:**

- Lesson 04 (matrices — Ax = b notation)
- Lesson 05 (transformations — geometric interpretation of solutions)

**Note:** This lesson would appear in chapter 1 of a traditional linear algebra course.
Here it comes in lesson 06 — intentionally, because the geometric interpretation of
"what does Ax = b mean?" is only clear after students understand what A *does* to vectors.
This is a deliberate pedagogical choice, not an oversight.

---

### Lesson 07 — Determinants

`07_determinants.ipynb`

**After this lesson, a student can:**

- Compute the determinant of a 2×2 matrix (ad − bc)
- Compute the determinant of a 3×3 matrix using cofactor expansion
- Interpret the determinant as the area (2D) or volume (3D) scaling factor of a transformation
- Use det(A) = 0 to identify a non-invertible (singular) matrix
- Explain why the cross product formula comes from the 3×3 determinant, resolving the
  forward reference introduced in Lesson 02

**Code concepts introduced in this lesson:**

- `np.linalg.det(A)` — shown after the hand computation, not before
- Implementing cofactor expansion to show the structure, then comparing to numpy's result

**Prerequisites:**

- Lesson 05 (transformations — the determinant measures what a transformation does to area)
- Lesson 06 (systems — determinant = 0 ↔ no unique solution)

**Note:** This lesson closes the forward reference from Lesson 02 §cross product. After
completing it, the student should be able to re-read the cross product formula and see
exactly where it comes from.

---

### Lesson 08 — Eigenvectors

`08_eigenvectors.ipynb`

**After this lesson, a student can:**

- Define eigenvalue and eigenvector: Av = λv
- Explain geometrically what an eigenvector is (a direction the transformation doesn't rotate)
- Find eigenvalues by solving det(A − λI) = 0
- Find eigenvectors for each eigenvalue
- Explain what diagonalisation means and when it is possible

**Code concepts introduced in this lesson:**

- `np.linalg.eig(A)` — eigenvalues and eigenvectors; show how to interpret the output
- Constructing and solving the characteristic polynomial symbolically before using numpy

**Prerequisites:**

- Lesson 05 (transformations — eigenvectors are defined by their behaviour under a transformation)
- Lesson 07 (determinants — the characteristic equation requires det(A − λI) = 0)

**Real-world anchors:** Google PageRank; PCA in ML; vibration modes in structural engineering

---

### Lesson 09 — Orthogonality

`09_orthogonality.ipynb`

**After this lesson, a student can:**

- Test whether two vectors are orthogonal using the dot product
- Describe what it means for a basis to be orthonormal
- Apply the Gram-Schmidt process to convert any basis into an orthonormal one
- Set up a least squares problem: find x that minimises |Ax − b|²
- Solve a least squares problem using the normal equations AᵀAx = Aᵀb

**Code concepts introduced in this lesson:**

- Implementing Gram-Schmidt step by step before calling `np.linalg.qr`
- `np.linalg.lstsq` — shown alongside the normal equations derivation
- `A.T @ A`, `A.T @ b` — connecting the transpose operation to the geometric derivation

**Prerequisites:**

- Lesson 02 §dot product and §projection (orthogonality and Gram-Schmidt build directly
  on these — a long gap since lesson 02; the opening must deliberately re-activate them)
- Lesson 03 (basis — Gram-Schmidt orthogonalises a basis)
- Lesson 04 (matrices — least squares uses Aᵀ and matrix multiplication)

**⚠ Structural flag — long dependency gap:**
Lesson 09 depends heavily on dot product and projection from Lesson 02. There are six lessons
between them. The opening of Lesson 09 must deliberately re-activate these concepts — not just
reference them, but briefly re-demonstrate them — before building on them.

**Real-world anchors:** linear regression in ML; GPS triangulation; audio signal decomposition

---

### Lesson 10 — Singular Value Decomposition

`10_svd.ipynb`

**After this lesson, a student can:**

- State what SVD says: any matrix A = UΣVᵀ
- Interpret U, Σ, and V geometrically (rotate, scale, rotate)
- Explain what the singular values measure
- Apply SVD to low-rank approximation (image compression)
- Connect SVD to PCA and the eigenvalues of AᵀA

**Code concepts introduced in this lesson:**

- `np.linalg.svd(A)` — full breakdown of the three returned arrays (U, s, Vt)
- Reconstructing A from its components: `U @ np.diag(s) @ Vt`
- Low-rank approximation by zeroing small singular values

**Prerequisites:**

- Lesson 08 (eigenvalues — singular values are square roots of eigenvalues of AᵀA)
- Lesson 09 (orthonormal bases — U and V are orthonormal matrices)

**Real-world anchors:** image compression; recommendation systems; dimensionality reduction;
the geometry of data in machine learning

---

## Concept dependency graph

```text
01 Vectors
 └─ 02 Operations (add, subtract, scale, dot, cross, project)
     └─ 03 Vector Spaces (span, independence, basis)
         └─ 04 Matrices (notation, multiplication)
             └─ 05 Transformations (rotation, scaling, shear)
                 ├─ 06 Systems (Ax = b, elimination)
                 └─ 07 Determinants (area, invertibility)
                     └─ 08 Eigenvectors (Av = λv)
02 + 03 + 04 ─── 09 Orthogonality (Gram-Schmidt, least squares)
08 + 09 ───────── 10 SVD (A = UΣVᵀ)
```

---

## CLAUDE's responsibilities when writing a lesson

1. **Before writing:** Read this file for the lesson's objectives, prerequisites, and code
   concepts. Verify the prerequisites were established in prior lessons. If anything is
   missing, note it before writing.

2. **The objectives are the contract.** Every item in "After this lesson, a student can..."
   must be covered with explanation, visual, and code — the three-layer rule. If an objective
   is not addressed, the lesson is not complete.

3. **The code concepts are also the contract.** Each code concept listed must be introduced
   with explanation — not just used. Trace instantiation, trace method calls, annotate
   library calls. A student should never encounter a function they haven't been introduced to.

4. **Honour the dependency chain.** Never introduce a concept that depends on a later lesson
   without a clear forward reference. If a concept appears earlier than its formal lesson
   (like the determinant in lesson 02), the reference must be explicit.

5. **Flag density.** If a lesson is growing beyond its stated scope, raise this before writing
   rather than silently expanding the lesson. Lesson 02's density is the reference case.

6. **Update this file** when a lesson's objectives or code concepts are written or revised.
   The objectives here and the lesson content must stay in sync.
