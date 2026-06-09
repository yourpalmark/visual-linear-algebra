# Curriculum — visual-linear-algebra

The teaching philosophy, lesson-by-lesson objectives, prerequisite chains, and the
rationale behind every major structural decision. This is the document CLAUDE consults
before writing or extending any lesson. It exists so that the *why* behind the structure
is never lost — only the *what* should ever need updating.

---

## Teaching philosophy

### Mathematics first

This course prioritises **geometric intuition before algebraic machinery**. Every concept
is introduced visually and concretely before the formula arrives. The arc is:

1. **See it** — a nature analogy or real-world scenario builds intuition
2. **Feel it** — an interactive widget makes the concept physical and explorable
3. **Name it** — the formula formalises what the student already understands intuitively
4. **Use it** — a real-world application (ML, graphics, physics) shows why it matters

Concepts taken for granted in a university course — the Pythagorean theorem, SOH-CAH-TOA,
what a right triangle's sides are named — must be stated, even if briefly. See CONCEPTS.md.

### Programming second — but taught, not hidden

Code is secondary to the math, but it is still **taught**. A student finishing a notebook
should understand both the concept and the idiomatic Python behind it. The programming
arc runs from tracing `Vector.__init__` in lesson 01 to reading `np.linalg.svd` output
with full understanding in lesson 13. Every library call is annotated on first use.
Every method is traced from call site to implementation.

### The student this course is built for

The primary student is someone who has been **using** linear algebra without the formal
language — often for years. An artist who moved into 3D. A developer who built physics
engines, shaders, or ML pipelines and hit the limits of intuition. An engineer who wants
to finally understand the math behind the systems they build.

Many students who arrive here have already been doing linear algebra for years without
knowing it — in a 3D tool, a physics engine, a shader, an ML library, a data pipeline.
They knew what the operations did. They did not know why they worked, or what unified
them. The math will arrive not as introduction but as recognition: the name for something
already known by feel.

The wider audience is anyone who responds to beauty and geometry: designers who sense the
math in their work, ML practitioners who want depth, curious people who want to understand
the structure of the physical world.

### The 2D → 3D → nD teaching arc

Every concept follows the same three-stage arc:

- **2D first** — everything is visible on screen; widgets let the student feel it
- **3D next** — extend the idea into space; still visualisable; deeply familiar to the
  game developer / 3D animator who is a primary student
- **nD generalisation** — the algebraic pattern; visualised as heatmaps or component arrays

3D is not a footnote in this course — for the target student, it is home. The 3D material
should be rich, not brief. Game engine anchors belong here: the MVP matrix pipeline,
Lambert and Phong shading, rigid body physics, surface normals.

---

## Why the curriculum is ordered the way it is

This section is the rationale log. It must be read before making any structural change
to the lesson order.

The final 14-lesson structure was arrived at by comparing three sources:

1. **3Blue1Brown's Essence of Linear Algebra** (16 videos) — the geometric-first approach
2. **Gilbert Strang's Introduction to Linear Algebra** (MIT 18.06, 5th edition) — the
   authoritative computational treatment
3. **The target student profile** — artist, 3D animator, game developer, engineer

### The central insight from 3B1B

Linear transformations are the core idea of the entire course. Everything else —
determinants, dot products, eigenvectors, SVD — is about understanding transformations
more deeply. Matrices are the notation that *encodes* transformations. This means
transformations must come early, before dot products, before determinants, before systems.
3B1B introduces transformations at lesson 3. We do the same.

### Key ordering decisions

**Span and basis (02) before transformations (03):**
Build the coordinate frame first — what can these vectors reach? — before we talk about
transforming that frame. A basis is the stage; transformations act on it. 3B1B does this
(lesson 2 before lesson 3). It feels right because you cannot talk about where basis
vectors *land* after a transformation without first knowing what a basis is.

**Determinant (05) before dot products (08):**
3B1B puts dot products at lesson 9 — after the determinant. The reason: the deepest
understanding of the dot product (the duality perspective — a dot product with a fixed
vector is a linear transformation from n-D to 1-D) requires knowing what a linear
transformation is. More practically, the cross product formula *is* a 3×3 determinant.
We cannot properly explain the cross product without the determinant already being solid.

**Dot products (08) later than feels instinctive:**
We originally placed dot products in lesson 02. Both 3B1B and Strang suggest this is too
early for the full treatment. We keep the shadow/projection intuition as the *introduction*
to dot products (lesson 08), but we can now also deliver the duality perspective that
makes the concept complete. The student who has worked in 3D already knows what a dot
product does — lesson 08 is finally explaining *why*.

**Four fundamental subspaces (07) as its own lesson:**
This is Strang's signature contribution to linear algebra pedagogy. Every matrix has four
subspaces: column space, null space, row space, left null space. They come in orthogonal
pairs. They tell you everything about what a matrix can and cannot do. Strang considers
this the structural heart of the subject. It earns a dedicated lesson — it cannot be a
footnote inside the systems lesson.

**Orthogonality (09) immediately after dot products (08):**
Strang places orthogonality at chapter 4 — much earlier than most curricula. He is right.
Gram-Schmidt is repeated projection. Least squares is projection onto the column space.
The connection to dot products is immediate. Our original curriculum had a 7-lesson gap
between dot products (lesson 02) and orthogonality (lesson 09). That gap was a
pedagogical liability. Now they are adjacent.

**Cross product (10) after determinant (05) and dot products (08):**
The cross product formula is a 3×3 determinant. Placing it before the determinant (as
lesson 02 originally did) forced an unresolvable forward reference. After lesson 05, the
formula is fully motivated. For the game developer / 3D animator, cross products are not
obscure — they are surface normals, angular velocity, torque. Full treatment, not appendix.

**Change of basis (12) before SVD (13):**
Eigenvectors *are* a basis — a coordinate system in which a transformation becomes
diagonal. SVD is literally two changes of basis (U and V) with scaling (Σ) between them.
Without lesson 12, both eigenvectors and SVD feel like calculations you perform but do
not understand. With it, they feel inevitable.

**Abstract vector spaces (14) as the finale:**
3B1B ends here. Functions, polynomials, signals — anything with the right structure is
a vector space. The Fourier series is a change of basis in an infinite-dimensional function
space. Differential equations are linear transformations on function spaces. This lesson
does not teach new computation — it reveals how vast the territory is that the previous
13 lessons have prepared the student to enter. It opens the door to multivariable calculus,
differential equations, and the further journey.

---

## The overall arc

| Phase | Lessons | What the student is building |
| --- | --- | --- |
| **Geometric foundation** | 01–02 | Vectors as objects; coordinate systems built from basis vectors |
| **Transformation core** | 03–05 | Matrices as transformations; composition; determinants as area/volume |
| **Structure** | 06–07 | What matrices can and cannot do; the four fundamental subspaces |
| **Measurement** | 08–09 | How vectors relate to each other; projection; orthogonality |
| **3D and geometry** | 10 | Cross product; the geometry of 3D space |
| **Synthesis** | 11–13 | Eigenvectors; change of basis; SVD |
| **Generalisation** | 14 | Abstract vector spaces; the bigger picture |

---

## Concept dependency graph

```text
01 Vectors
 └─ 02 Span, basis, linear combinations
     └─ 03 Linear transformations and matrices
         └─ 04 Matrix multiplication as composition
             └─ 05 Determinant
                 ├─ 06 Systems, column space, null space
                 │   └─ 07 Four fundamental subspaces
                 └─ 08 Dot product and projection
                     ├─ 09 Orthogonality, Gram-Schmidt, least squares
                     └─ 10 Cross product
05 + 06 + 08 ── 11 Eigenvectors and eigenvalues
11 ──────────── 12 Change of basis
11 + 09 + 12 ── 13 SVD
03–12 ──────── 14 Abstract vector spaces
```

---

## Lesson objectives and prerequisites

Each entry states what the student should be able to **do** after the lesson, what they
must understand first, and what code concepts are introduced.

---

### Lesson 01 — Vectors

`01_vectors.ipynb`

**After this lesson, a student can:**

- Explain what a vector is and how it differs from a scalar
- Read and write a 2D vector as a pair of components (x, y)
- Compute the magnitude of a 2D vector using the Pythagorean theorem
- Identify the right triangle hidden inside a 2D vector
- Apply SOH-CAH-TOA to find the direction angle θ using arctan2
- Explain why plain arctan fails and why arctan2 fixes it
- Normalise a vector to a unit vector; state the hat notation v̂
- Generalise magnitude and normalisation to n dimensions

**Code introduced:** `Vector` class, `__init__`, `v.x`/`v.y`, `v.magnitude()`,
`v.angle()`, `v.normalize()`, `np.sqrt`, `np.arctan2`, `ax.annotate` for arrows.

**Prerequisites:** None. Pythagorean theorem and SOH-CAH-TOA are stated, not assumed.

**Real-world anchors:** Wind/velocity, brushstroke force/angle, word embeddings (nD preview)

---

### Lesson 02 — Span, Linear Combinations, Basis Vectors

`02_span_basis.ipynb`

**After this lesson, a student can:**

- Write any vector as a linear combination (scaled sum) of other vectors
- Describe what it means for a set of vectors to span a space
- Explain why two linearly independent 2D vectors span all of 2D
- Identify a basis and explain why the standard basis (î, ĵ) is one choice among many
- Recognise that the coordinate system is not given — it is constructed from basis vectors

**Code introduced:** Working with lists of vectors; parametric plotting to visualise span;
`np.linalg.matrix_rank` to test independence.

**Prerequisites:** Lesson 01 (vectors, scaling, addition)

**Real-world anchors:** RGB colour as a basis for colour space; word embeddings spanning
a meaning-space; the coordinate grid itself as a choice of basis

---

### Lesson 03 — Linear Transformations and Matrices

`03_linear_transformations.ipynb`

**After this lesson, a student can:**

- Define a linear transformation (preserves vector addition and scalar multiplication)
- Interpret a matrix as encoding a transformation by tracking where basis vectors land
- Apply a 2×2 matrix transformation to any vector, visually and algebraically
- Extend to 3×3 matrices and 3D transformations
- Identify rotation, scaling, and shear as linear transformations
- Construct a matrix from the images of the basis vectors

**Code introduced:** `np.array([[...],[...]])` for matrices; `A @ v` for matrix-vector
multiplication (the `@` operator introduced and explained); `np.eye(n)` for identity.

**Prerequisites:** Lesson 02 (basis vectors — the transformation is defined by what it
does to the basis)

**Real-world anchors:** The MVP matrix pipeline in a game engine (local → world → view →
clip space is four matrix multiplications); CSS/SVG transforms; 3D rigging hierarchies.

---

### Lesson 04 — Matrix Multiplication as Composition

`04_matrix_composition.ipynb`

**After this lesson, a student can:**

- Multiply two matrices and interpret the result as composed transformations
- Explain why `AB` means "apply B first, then A" — and why that order matters
- Explain geometrically why matrix multiplication is not commutative (AB ≠ BA)
- Use the identity matrix and understand Iv = v
- Compute `Aᵀ` (transpose) and state what it does geometrically

**Code introduced:** `A @ B` for matrix multiplication; `.T` for transpose; demonstrating
non-commutativity with a concrete example.

**Prerequisites:** Lesson 03 (transformations and matrices)

**Real-world anchors:** Applying a rotation then a translation vs translation then rotation
(every game developer has felt this difference); neural network layers as composed linear
transformations.

---

### Lesson 05 — The Determinant

`05_determinants.ipynb`

**After this lesson, a student can:**

- Compute the determinant of a 2×2 matrix (ad − bc)
- Compute the determinant of a 3×3 matrix via cofactor expansion
- Interpret the determinant as the signed area (2D) or volume (3D) scaling factor of
  a transformation
- Explain what det = 0 means: the transformation collapses space into a lower dimension
- Explain the sign of the determinant (positive = preserves orientation; negative = flips)
- Use det(A) = 0 to identify a non-invertible matrix

**Code introduced:** `np.linalg.det(A)` shown *after* the hand computation; implementing
cofactor expansion to show the structure.

**Prerequisites:** Lesson 03 (transformations — the determinant measures what a
transformation does to area)

**Real-world anchors:** Why a singular matrix means "no unique solution" in a system;
why det = 0 breaks a game physics simulation (degenerate transforms).

---

### Lesson 06 — Systems of Equations, Column Space, Null Space

`06_systems.ipynb`

**After this lesson, a student can:**

- Write a system of linear equations as Ax = b
- Apply Gaussian elimination (row reduction) to solve a system
- Identify the three cases: unique solution, infinitely many, no solution
- Interpret each case geometrically
- Define column space (what Ax can reach) and null space (what Ax sends to zero)
- Use the matrix inverse A⁻¹ where it exists

**Code introduced:** Row operations as array slicing; `np.linalg.solve(A, b)` alongside
the hand-rolled version; `np.linalg.inv(A)`.

**Prerequisites:** Lesson 04 (matrices); Lesson 05 (det = 0 ↔ no unique solution)

**Note:** This is chapter 2 in Strang. It appears here (lesson 06) deliberately — after
students understand what A *does* to vectors (lessons 03–05), the question "which x does
Ax = b?" has a satisfying geometric answer.

---

### Lesson 07 — The Four Fundamental Subspaces

`07_four_subspaces.ipynb`

**After this lesson, a student can:**

- Identify all four subspaces for any matrix A: column space, null space, row space,
  left null space
- State that column space and null space are orthogonal complements
- State that row space and left null space are orthogonal complements
- Use rank to determine the dimensions of all four subspaces
- Explain the fundamental theorem of linear algebra

**Code introduced:** `np.linalg.matrix_rank`; visualising subspaces as geometric objects.

**Prerequisites:** Lesson 06 (column space and null space introduced concretely)

**Why this is its own lesson:** This is Strang's signature contribution. The four
subspaces are the structural heart of linear algebra — they tell you everything about
what a matrix can and cannot do. Placing it here, immediately after systems, gives it
the weight it deserves.

---

### Lesson 08 — Dot Product and Projection

`08_dot_product.ipynb`

**After this lesson, a student can:**

- Compute the dot product using the component formula
- Explain what the dot product measures geometrically (shadow × |b|)
- Derive the angle formula a·b = |a||b|cosθ from the component formula
- Explain why perpendicular vectors dot to zero
- Explain the duality perspective: a dot product with a fixed vector is a linear
  transformation from n-D to 1-D (enabled by lesson 03)
- Compute the projection of a onto b: proj_b(a) = (a·b̂)b̂

**Code introduced:** `v.dot(w)`, `v.project_onto(w)`.

**Prerequisites:** Lesson 01 (unit vectors); Lesson 03 (linear transformations — required
for the duality perspective).

**Why this is lesson 08, not lesson 02:** Both 3B1B (lesson 9) and Strang defer the full
dot product treatment. The shadow intuition works early, but the complete picture —
especially duality — requires understanding linear transformations first. The game
developer already knows what a dot product *does* (they wrote N·L in shaders for years).
This lesson tells them *why*.

**Real-world anchors:** N·L Lambert shading in a game engine shader; cosine similarity
in ML search; attention mechanisms in transformers.

---

### Lesson 09 — Orthogonality, Gram-Schmidt, Least Squares

`09_orthogonality.ipynb`

**After this lesson, a student can:**

- Test whether two vectors are orthogonal using the dot product
- Describe what it means for a basis to be orthonormal
- Apply the Gram-Schmidt process to convert any basis into an orthonormal one
- Set up a least squares problem: find x that minimises |Ax − b|²
- Solve using the normal equations: AᵀAx = Aᵀb

**Code introduced:** `np.linalg.qr` shown after the hand-rolled Gram-Schmidt;
`np.linalg.lstsq`; `A.T @ A`, `A.T @ b`.

**Prerequisites:** Lesson 08 (dot product and projection — Gram-Schmidt IS repeated
projection); Lesson 03 (matrices for least squares).

**Why this immediately follows dot products:** Strang places orthogonality at chapter 4
for exactly this reason. The 7-lesson gap in the original curriculum between dot products
and orthogonality was a pedagogical liability. Now they are adjacent.

**Real-world anchors:** Linear regression; variance reduction techniques in A/B testing
(CUPED/CUPAC); GPS triangulation; audio signal decomposition.

---

### Lesson 10 — Cross Product

`10_cross_product.ipynb`

**After this lesson, a student can:**

- Compute the cross product of two 3D vectors
- Apply the right-hand rule to determine the direction of a × b
- Explain why |a × b| = |a||b|sinθ (area of the parallelogram)
- Derive the cross product formula from the 3×3 determinant — resolving the
  forward reference from earlier exposure to the formula
- Explain why b × a = −(a × b)

**Code introduced:** `v.cross(w)`, `np.cross`.

**Prerequisites:** Lesson 05 (determinant — the cross product formula IS a 3×3
determinant; this lesson closes that story completely); Lesson 08 (dot product —
compare both vector products side by side).

**Why this is a full lesson, not an appendix:** For the target student — game developer,
3D animator — cross products are not obscure. They are surface normals for lighting,
angular velocity for rigid bodies, torque in physics engines. This student has computed
thousands of cross products. This lesson finally explains why the formula works.

**Real-world anchors:** Surface normals in 3D rendering; torque in physics simulation;
orientation vectors; the right-hand rule in electrical engineering.

---

### Lesson 11 — Eigenvectors and Eigenvalues

`11_eigenvectors.ipynb`

**After this lesson, a student can:**

- Define eigenvalue and eigenvector: Av = λv
- Explain geometrically: eigenvectors are directions the transformation does not rotate
- Find eigenvalues by solving det(A − λI) = 0
- Find eigenvectors for each eigenvalue
- Explain diagonalisation: A = PDP⁻¹

**Code introduced:** `np.linalg.eig(A)` with full explanation of the output arrays;
constructing and solving the characteristic polynomial before calling numpy.

**Prerequisites:** Lesson 03 (transformations); Lesson 05 (det — characteristic equation
requires det(A − λI) = 0); Lesson 06 (systems — finding eigenvectors means solving
(A − λI)v = 0).

**Real-world anchors:** Google PageRank (dominant eigenvector of the link matrix); PCA
(eigenvectors of the covariance matrix are the principal components); vibration modes
in structural engineering; the inertia tensor in rigid body physics (a matrix whose
eigenvectors are the principal axes of rotation — the game developer has hit this).

---

### Lesson 12 — Change of Basis

`12_change_of_basis.ipynb`

**After this lesson, a student can:**

- Express a vector in a different coordinate system
- Write the change of basis matrix and apply it
- Explain why different coordinate systems are equally valid descriptions of the same reality
- Understand that eigenvectors define a basis in which a transformation becomes diagonal
- Connect change of basis to PCA (rotating to the eigenvector coordinate system)

**Code introduced:** Constructing and applying change of basis matrices; demonstrating
that the same vector has different coordinates in different bases.

**Prerequisites:** Lesson 02 (basis); Lesson 11 (eigenvectors ARE a basis — this lesson
gives that claim its full meaning).

**Why this is its own lesson:** 3B1B places change of basis at lesson 13, after
eigenvectors, for good reason. Without it, SVD is a calculation. With it, SVD is the
story of what every matrix is secretly doing: rotating to a good basis, scaling, rotating
to another. Also directly relevant to the game developer: coordinate space transforms
(local, world, view, clip) are exactly change of basis.

---

### Lesson 13 — Singular Value Decomposition

`13_svd.ipynb`

**After this lesson, a student can:**

- State what SVD says: any matrix A = UΣVᵀ
- Interpret U, Σ, Vᵀ geometrically (rotate, scale, rotate — two changes of basis)
- Explain what singular values measure
- Apply SVD to low-rank approximation
- Connect SVD to PCA and eigenvalues of AᵀA

**Code introduced:** `np.linalg.svd(A)` with full explanation of the three returned arrays;
reconstructing A; low-rank approximation by zeroing small singular values.

**Prerequisites:** Lesson 11 (eigenvalues); Lesson 09 (orthonormal bases — U and V are
orthonormal matrices); Lesson 12 (change of basis — SVD is literally two changes of basis).

**Real-world anchors:** Recommendation systems (Netflix-style matrix factorisation);
image compression; dimensionality reduction; the geometry of data in ML.

---

### Lesson 14 — Abstract Vector Spaces

`14_abstract_vector_spaces.ipynb`

**After this lesson, a student can:**

- State the 8 axioms that define a vector space
- Recognise that functions, polynomials, and signals are vector spaces
- Interpret the Fourier series as a change of basis in an infinite-dimensional function space
- Understand why every concept from this course — span, basis, linear transformation,
  eigenvalue — applies to any object that satisfies the axioms
- See differential equations as linear transformations on function spaces (preview of
  the next course)

**Prerequisites:** All prior lessons — this lesson reveals the full scope of what has
been built.

**Why this closes the course:** 3B1B ends here. It is not a computation lesson. It is
the moment where the student sees that the 13 lessons before it were not a collection
of techniques — they were one idea, expressed in the most general form possible. It opens
the door to multivariable calculus, differential equations, and functional analysis.

---

## What comes after this course

1. **Probability and Statistics** — hypothesis testing, Bayesian inference, causal
   inference; the natural complement to linear algebra for data, ML, and experimentation;
   can run in parallel with this course
2. **Multivariable Calculus** — the Jacobian is a linear transformation (lesson 03 pays
   off here); the gradient is a vector; backpropagation is the chain rule on matrix ops
3. **ML foundations with the math** — by this point, papers are readable, not just
   libraries; the connection from linear algebra to neural networks, PCA, and attention
   is direct
4. **3D math depth** — quaternions, geometric algebra, the full story of rotations in 3D;
   essential for graphics, simulation, and robotics

---

## Current build status

This table tracks which lesson files exist and whether they match the current curriculum.
Update it whenever a lesson is written or significantly revised.

| Lesson | File | Status |
| --- | --- | --- |
| 01 | `notebooks/01_vectors.ipynb` | ✅ Current — matches curriculum |
| 02 | `notebooks/02_vector_operations.ipynb` | ⚠️ Legacy — contains OLD lesson 02 content (vector operations: add, subtract, scale, dot, cross, projection). Must be rebuilt from scratch as the new lesson 02 (span, basis, linear combinations). Do not edit as if it were current. |
| 03–14 | not yet created | 🔲 Not started |

**Before editing any existing notebook file, check this table.** The legacy file at
`notebooks/02_vector_operations.ipynb` is the biggest risk — it has substantial content
that belongs in later lessons (dot product → lesson 08, cross product → lesson 10,
projection → lesson 08) and must be decomposed, not extended.

---

## CLAUDE's responsibilities when writing a lesson

1. **Before writing:** Read this file. Verify prerequisites. Check CONCEPTS.md for gaps.
   A lesson that assumes unestablished concepts is incomplete before it starts.

2. **Objectives are the contract.** Every "after this lesson, a student can..." item must
   be covered with explanation, visual, and code. If an objective is missing, the lesson
   is not done.

3. **Code concepts are also the contract.** Trace instantiation. Trace method calls.
   Annotate library calls on first use. The student must never encounter a function they
   haven't been introduced to.

4. **Honour the ordering rationale.** If something feels like it should come earlier or
   later, read the "Why the curriculum is ordered the way it is" section before changing
   anything. The decisions there were made deliberately and must not be undone casually.

5. **Use the right anchors.** The target student has been using this math in practice —
   in a 3D tool, a physics engine, an ML library, a data pipeline. When a concept lands,
   connect it to something they have already built or used: shading calculations, transform
   pipelines, regression models, recommendation systems. These connections are not
   decorative — they are the reason the math feels inevitable rather than arbitrary.

6. **Update this file** when objectives or rationale change. The why must stay in sync
   with the what.
