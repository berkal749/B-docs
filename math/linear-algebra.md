# Linear Algebra — Complete Knowledge Notes

**Topic:** Linear Algebra fundamentals (vectors, matrices, transformations, systems, eigenvalues)
**Context:** Concepts explained through a 2D spaceship game (movement, aiming, thrusters, camera, docking, stability)

> **Math rendering:** GitHub may not render all LaTeX expressions in this document. For correctly rendered equations (KaTeX), open [render.html](render.html) via a local web server (see [README](../README.md#viewing-math-notes)).

---

# 1. The big idea

Linear algebra is the mathematics of **moving, transforming, and combining points and directions**.

The concepts are connected through a 2D spaceship game:

- Moving the spaceship → vectors
- Aiming at enemies → dot product
- Combining thrusters → linear combinations and span
- Rotating the spaceship → matrices and linear transformations
- Moving the camera → matrix multiplication
- Measuring changes in area → determinants
- Docking the spaceship → systems of linear equations
- Reversing camera transformations → inverse matrices
- Understanding what gets flattened → rank
- Predicting whether a camera spring settles or explodes → eigenvalues and eigenvectors

Each concept builds on the previous ones.

---

# Part 1 — Vectors and directions

## 2. Vectors

A **vector** is a list of numbers that represents a direction and a magnitude.

![Vector addition (tip-to-tail)](assets/vector-addition.svg)

In 2D, a vector has two components:

\[
v=\begin{bmatrix}x\\y\end{bmatrix}
\]

For example:

\[
v=\begin{bmatrix}3\\4\end{bmatrix}
\]

This means:

- Move 3 units to the right.
- Move 4 units up.

A vector can represent:
- Position
- Velocity
- Direction
- Force
- Displacement

### Position and the origin

The **origin** is the center of the coordinate system:

\[
O=(0,0)
\]

If the spaceship is at:

\[
P=(2,1)
\]

it is 2 units right and 1 unit up from the origin.

### Vector addition

To move an object, add its velocity to its position.

Suppose:

\[
P=(2,1)
\]

and its velocity is:

\[
v=(3,4)
\]

After one time unit:

\[
P+v=(2+3,1+4)=(5,5)
\]

After another time unit:

\[
(5,5)+(3,4)=(8,9)
\]

**Important:** Vector addition is component-by-component.

### Vector length (magnitude)

The length of a vector tells us how large it is.

Using Pythagoras:

\[
\|v\|=\sqrt{x^2+y^2}
\]

For:

\[
v=(3,4)
\]

we get:

\[
\|v\|=\sqrt{3^2+4^2}
=\sqrt{25}=5
\]

So the spaceship moves at 5 units per second.

### Scalar multiplication (scaling)

A **scalar** is an ordinary number used to multiply a vector.

\[
2\begin{bmatrix}3\\4\end{bmatrix}
=
\begin{bmatrix}6\\8\end{bmatrix}
\]

The vector becomes twice as long, but its direction stays the same.

- Positive scalar: same direction.
- Negative scalar: opposite direction.
- Scalar between 0 and 1: shorter vector.

### Unit vectors

A **unit vector** has a length of exactly 1.

It represents direction without carrying a particular distance or speed.

To normalize a vector, divide it by its length:

\[
\hat{v}=\frac{v}{\|v\|}
\]

For:

\[
v=(12,5)
\]

its length is:

\[
\sqrt{12^2+5^2}=13
\]

Therefore:

\[
\hat{v}=\left(\frac{12}{13},\frac{5}{13}\right)
\]

Approximately:

\[
\hat{v}=(0.92,0.38)
\]

If a bullet should travel at 26 units per second:

\[
v_{\text{bullet}}=26\hat{v}
\]

The unit vector gives the direction; the scalar 26 gives the speed.

### Finding the direction from one point to another

Suppose the spaceship is at:

\[
S=(2,1)
\]

and the enemy is at:

\[
E=(14,6)
\]

The vector from the spaceship to the enemy is:

\[
E-S=(14-2,6-1)=(12,5)
\]

**Remember:** To get the direction from point A to point B, subtract A from B.

---

## 3. Dot product

The **dot product** takes two vectors and produces one number.

For two 2D vectors:

\[
a=(a_x,a_y),\quad b=(b_x,b_y)
\]

the dot product is:

\[
a\cdot b=a_xb_x+a_yb_y
\]

Example:

\[
a=(0.6,0.8)
\]

\[
b=(12,5)
\]

Then:

\[
a\cdot b=(0.6)(12)+(0.8)(5)
\]

\[
=7.2+4=11.2
\]

### What does the result mean?

The dot product measures how much two vectors point in the same direction.

It can determine whether an enemy is in front of the spaceship.

Assume the spaceship faces along a unit vector.

| Dot product | Meaning |
|---|---|
| Positive | Enemy is in front |
| Negative | Enemy is behind |
| Zero | Enemy is exactly beside the ship |

Why?

The geometric formula is:

\[
a\cdot b=\|a\|\|b\|\cos(\theta)
\]

Where \(\theta\) is the angle between the vectors.

When the first vector is a unit vector:

\[
\|a\|=1
\]

So:

\[
a\cdot b=\|b\|\cos(\theta)
\]

The result is the length of the other vector's projection (its shadow) along the unit vector.

### Dot product as a projection

![Dot product projection onto a unit direction](assets/dot-product-projection.svg)

Think of shining a light straight down onto an arrow.

The shadow tells us how much of that arrow points along the direction we're interested in.

- Same direction: positive shadow.
- Opposite direction: negative shadow.
- Perpendicular: zero shadow.

### Detecting enemies inside a viewing cone

Suppose the warning light should activate only for enemies within 60 degrees of the ship's nose.

For two unit vectors:

\[
a\cdot b=\cos(\theta)
\]

Since:

\[
\cos(60^\circ)=0.5
\]

the condition is:

\[
a\cdot b>0.5
\]

This checks the angle without calculating the angle itself.

**Why normalize first?**

Without normalization, a distant enemy could produce a large dot product simply because its position vector is long.

Normalizing removes the distance effect, leaving the cosine of the angle.

### Lighting in computer graphics

The dot product also helps calculate surface brightness.

A surface has a **normal vector**: a unit vector pointing straight out of the surface.

The light has a direction vector.

The basic diffuse-lighting calculation is:

\[
brightness=\max(0,n\cdot l)
\]

Where:
- \(n\) = surface normal
- \(l\) = light direction (as a unit vector)
- `max(0, ...)` prevents negative brightness.

A surface facing the light directly receives maximum brightness. A surface facing away receives zero in this simplified model.

**Applications:**
- Enemy detection
- Field-of-view calculations
- 3D lighting
- Collision and orientation calculations
- Graphics programming

---

## 4. Linear combinations, span, independence, and basis

Imagine the spaceship has two thrusters.

Thruster A moves it:

\[
A=(1,2)
\]

Thruster B moves it:

\[
B=(3,1)
\]

The player can control how long each thruster fires.

### Linear combination

A **linear combination** is a mixture of vectors using scalar multiplication and addition.

\[
xA+yB
\]

For example, firing A for 2 seconds and B for 1 second:

\[
2A+B
\]

\[
=2(1,2)+(3,1)
\]

\[
=(2,4)+(3,1)=(5,5)
\]

The spaceship moves by 5 units right and 5 units up.

The values \(x\) and \(y\) can also be fractions or negative numbers.

### Span

![Span: independent vectors cover the plane, dependent vectors collapse to a line](assets/span-independence.svg)

The **span** of a set of vectors is every vector you can create by taking their linear combinations.

\[
Span(A,B)=\{xA+yB\}
\]

In the example, the two thrusters point in different directions. Their combinations can reach every point in the 2D plane.

But suppose B is changed to:

\[
B=(2,4)
\]

Notice:

\[
B=2A
\]

The second thruster points in exactly the same direction as the first.

Now every combination stays on one line. The spaceship cannot reach the entire plane.

### Linear independence

Vectors are **linearly independent** when none of them can be made by combining the others.

Vectors are **linearly dependent** when at least one vector can be made from the others.

In the example:

\[
A=(1,2),\quad B=(3,1)
\]

are independent.

But:

\[
A=(1,2),\quad B=(2,4)
\]

are dependent because:

\[
B=2A
\]

**Intuition:** An independent vector contributes a new direction.

### Basis

A **basis** is a set of linearly independent vectors that can span the entire space.

For a 2D plane, a basis contains two independent vectors.

The standard basis is:

\[
e_1=(1,0)
\]

\[
e_2=(0,1)
\]

Every 2D vector can be expressed using these two vectors.

For example:

\[
(7,5)=7(1,0)+5(0,1)
\]

A third vector in 2D cannot add a completely new direction: the plane already has two independent directions.

### Dimensions

- A line is one-dimensional.
- A plane is two-dimensional.
- Ordinary 3D space is three-dimensional.

The number of vectors in a basis equals the dimension of the space.

---

# Part 2 — Matrices and transformations

## 5. Matrices

A **matrix** is a rectangular grid of numbers.

For example:

\[
M=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
\]

A matrix can describe a transformation: a rule that moves points and vectors.

### The important idea: columns describe where basis vectors go

The standard basis vectors are:

\[
e_1=(1,0),\quad e_2=(0,1)
\]

Suppose a transformation sends them to:

\[
e_1\rightarrow(0,1)
\]

\[
e_2\rightarrow(-1,0)
\]

Put the resulting vectors into the matrix as columns:

\[
M=
\begin{bmatrix}
0&-1\\
1&0
\end{bmatrix}
\]

This matrix rotates the plane 90 degrees counterclockwise.

### Matrix-vector multiplication

![A 90° rotation matrix transforms basis vectors and a point](assets/matrix-rotation.svg)

A matrix transforms a vector.

\[
M
\begin{bmatrix}
x\\y
\end{bmatrix}
=
\begin{bmatrix}
ax+by\\
cx+dy
\end{bmatrix}
\]

Example:

\[
M=
\begin{bmatrix}
0&-1\\
1&0
\end{bmatrix}
\]

and:

\[
v=\begin{bmatrix}2\\0\end{bmatrix}
\]

Then:

\[
Mv=
\begin{bmatrix}
0(2)+(-1)(0)\\
1(2)+0(0)
\end{bmatrix}
=
\begin{bmatrix}0\\2\end{bmatrix}
\]

The point moves from 2 units right to 2 units up.

### Common transformations

**Scaling:**

\[
\begin{bmatrix}
2&0\\
0&2
\end{bmatrix}
\]

Doubles both dimensions.

**Horizontal reflection:**

\[
\begin{bmatrix}
-1&0\\
0&1
\end{bmatrix}
\]

Flips the horizontal direction.

**Rotation:**

\[
R(\theta)=
\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}
\]

Rotates every point by angle \(\theta\).

For 30 degrees:

\[
R(30^\circ)=
\begin{bmatrix}
0.866&-0.5\\
0.5&0.866
\end{bmatrix}
\]

### Linear transformations

A linear transformation preserves:
- The origin.
- Straight lines.
- The spacing structure of parallel lines.

In particular, it does not move the origin.

A translation (moving everything by the same offset) is not a linear transformation by itself because it moves the origin.

This distinction matters when building cameras and game-world transformations.

---

## 6. Matrix multiplication

Sometimes a point needs to go through several transformations.

For example:

1. Rotate it.
2. Zoom it.
3. Stretch it.

Instead of applying each transformation separately to every point, we can combine the matrices.

This is **matrix multiplication**.

### Example: combining rotation and zoom

Suppose the rotation matrix is:

\[
R=
\begin{bmatrix}
0&-1\\
1&0
\end{bmatrix}
\]

The zoom matrix is:

\[
S=
\begin{bmatrix}
0.5&0\\
0&0.5
\end{bmatrix}
\]

To rotate first and zoom second:

\[
M=SR
\]

\[
M=
\begin{bmatrix}
0&-0.5\\
0.5&0
\end{bmatrix}
\]

Now one multiplication performs both operations.

### Order matters

In general:

\[
AB\neq BA
\]

Matrix multiplication is not commutative.

The matrix nearest to the vector acts first:

\[
ABv
\]

means:
1. Apply \(B\) to \(v\).
2. Apply \(A\) to the result.

This is especially important in:
- Camera systems
- Game engines
- 3D graphics
- Animation pipelines

### Translation and camera movement

A camera can move the world relative to the camera by subtracting the camera position.

If:

\[
Enemy=(12,7)
\]

and:

\[
Camera=(10,4)
\]

then the enemy relative to the camera is:

\[
(12,7)-(10,4)=(2,3)
\]

Then the camera rotates and zooms the result.

A translation cannot be represented by an ordinary 2×2 linear transformation alone. This step is kept separate.

In graphics, a larger matrix representation called a homogeneous transformation matrix can combine translation and linear transformations.

---

## 7. Determinants

The **determinant** is a single number calculated from a square matrix.

For a 2×2 matrix:

\[
M=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
\]

the determinant is:

\[
\boxed{\det(M)=ad-bc}
\]

### What does it tell us?

![Determinant as area scaling](assets/determinant-area.svg)

The determinant tells us how a transformation changes area.

For example:

\[
M=
\begin{bmatrix}
2&0\\
0&0.5
\end{bmatrix}
\]

Then:

\[
\det(M)=2(0.5)-0=1
\]

The shape becomes twice as wide and half as tall.

Its area remains unchanged.

### More examples

**Zoom by 0.5 in both directions:**

\[
M=
\begin{bmatrix}
0.5&0\\
0&0.5
\end{bmatrix}
\]

\[
\det(M)=0.25
\]

Every area becomes one quarter of its original size.

**Reflection:**

\[
M=
\begin{bmatrix}
-1&0\\
0&1
\end{bmatrix}
\]

\[
\det(M)=-1
\]

The area stays the same size, but the orientation flips.

**Flattening:**

\[
M=
\begin{bmatrix}
1&0\\
0&0
\end{bmatrix}
\]

\[
\det(M)=0
\]

The vertical direction disappears. The plane is flattened into a line.

### Interpreting the determinant

| Determinant | Meaning |
|---|---|
| Positive | Orientation is preserved |
| Negative | Orientation is flipped |
| Zero | Area is destroyed; the transformation is not invertible |
| Absolute value greater than 1 | Area increases |
| Absolute value between 0 and 1 | Area decreases |
| Absolute value equal to 1 | Area is preserved |

**Important:** The determinant's absolute value measures area scaling. Its sign tells us whether orientation is preserved or flipped.

---

# Part 3 — Solving and reversing transformations

## 8. Systems of linear equations

A **system of linear equations** is a group of equations that must all be true at the same time.

Example (docking problem): two thrusters must combine to reach a target.

Thruster A:

\[
A=(1,2)
\]

Thruster B:

\[
B=(3,1)
\]

Target:

\[
P=(7,5)
\]

We want to find how long to fire each thruster.

Let:
- \(x\) = firing time for A.
- \(y\) = firing time for B.

The equations are:

\[
x+3y=7
\]

\[
2x+y=5
\]

### Matrix form

These equations can be written as:

\[
\begin{bmatrix}
1&3\\
2&1
\end{bmatrix}
\begin{bmatrix}
x\\y
\end{bmatrix}
=
\begin{bmatrix}
7\\5
\end{bmatrix}
\]

In general:

\[
\boxed{AX=B}
\]

Where:
- \(A\) = coefficient matrix.
- \(X\) = unknown variables.
- \(B\) = target values.

### Solving using elimination

Start with:

\[
x+3y=7
\]

\[
2x+y=5
\]

Double the first equation:

\[
2x+6y=14
\]

Subtract the second equation:

\[
(2x+6y)-(2x+y)=14-5
\]

\[
5y=9
\]

\[
y=1.8
\]

Substitute into the first equation:

\[
x+3(1.8)=7
\]

\[
x=1.6
\]

The solution is:

\[
\boxed{x=1.6,\quad y=1.8}
\]

The two thrusters reach the target exactly.

### Gaussian elimination

**Gaussian elimination** is a systematic method for solving systems of linear equations.

Instead of working with equations individually, we organize their coefficients into a matrix.

The augmented matrix is:

\[
\left[
\begin{array}{cc|c}
1&3&7\\
2&1&5
\end{array}
\right]
\]

Subtract twice the first row from the second:

\[
\left[
\begin{array}{cc|c}
1&3&7\\
0&-5&-9
\end{array}
\right]
\]

Now solve from the bottom upward.

This is the same elimination process, organized into matrix form.

In practice, numerical linear algebra libraries (e.g., LAPACK, used by NumPy) solve these problems efficiently.

---

## 9. Inverse matrices

An **inverse matrix** reverses the transformation performed by another matrix.

If:

\[
AB=I
\]

then \(B\) is the inverse of \(A\), written:

\[
B=A^{-1}
\]

The matrix \(I\) is the **identity matrix**:

\[
I=
\begin{bmatrix}
1&0\\
0&1
\end{bmatrix}
\]

It leaves every vector unchanged.

### Why do we need an inverse?

The camera transforms world coordinates into screen coordinates.

But when a player clicks the screen, the game needs to convert that screen position back into world coordinates.

So the game needs to reverse the camera transformation.

If the camera:
1. Rotates.
2. Zooms.

Then the inverse:
1. Undoes the zoom.
2. Undoes the rotation.

The reverse operation must happen in reverse order.

### Inverse of a 2×2 matrix

For:

\[
A=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
\]

the inverse is:

\[
\boxed{
A^{-1}=
\frac{1}{ad-bc}
\begin{bmatrix}
d&-b\\
-c&a
\end{bmatrix}
}
\]

Notice that:

\[
ad-bc=\det(A)
\]

So the inverse requires dividing by the determinant.

### Example

\[
A=
\begin{bmatrix}
2&0\\
0&2
\end{bmatrix}
\]

Its determinant is:

\[
\det(A)=4
\]

Its inverse is:

\[
A^{-1}=
\frac14
\begin{bmatrix}
2&0\\
0&2
\end{bmatrix}
=
\begin{bmatrix}
0.5&0\\
0&0.5
\end{bmatrix}
\]

The original matrix doubles the size. The inverse halves it.

### Inverse of a sequence

If:

\[
M=AB
\]

then:

\[
\boxed{M^{-1}=B^{-1}A^{-1}}
\]

The order reverses.

This is essential when reversing:
- Camera transformations
- Object transformations
- Coordinate conversions
- Chains of graphics operations

### Solving a linear system using the inverse

We have:

\[
AX=B
\]

Multiply both sides by \(A^{-1}\):

\[
A^{-1}AX=A^{-1}B
\]

Since:

\[
A^{-1}A=I
\]

we get:

\[
\boxed{X=A^{-1}B}
\]

This gives another way to solve the docking problem.

**Important:** In practical numerical computing, dedicated solvers are generally preferred over explicitly calculating an inverse just to solve a system.

---

## 10. Rank

The **rank** of a matrix tells us how many independent directions survive its transformation.

For a 2D transformation:

- Rank 2: two independent directions survive.
- Rank 1: only one independent direction survives.
- Rank 0: no direction survives; everything maps to the origin.

### Example: normal 2D transformation

\[
A=
\begin{bmatrix}
1&0\\
0&1
\end{bmatrix}
\]

Both directions survive.

\[
rank(A)=2
\]

### Example: flattening

\[
A=
\begin{bmatrix}
1&0\\
0&0
\end{bmatrix}
\]

The vertical direction disappears.

Every point becomes:

\[
(x,y)\rightarrow(x,0)
\]

Only one direction survives.

\[
rank(A)=1
\]

### Example: everything becomes one point

\[
A=
\begin{bmatrix}
0&0\\
0&0
\end{bmatrix}
\]

Everything becomes:

\[
(0,0)
\]

\[
rank(A)=0
\]

### Rank and determinant

For a 2×2 matrix:

| Rank | Determinant |
|---|---|
| 2 | Nonzero |
| 1 | Zero |
| 0 | Zero |

A zero determinant means the transformation loses at least one dimension.

However, the determinant alone cannot distinguish rank 1 from rank 0.

Rank tells us how many independent directions remain.

### Rank and linear independence

The rank equals the number of independent columns (or rows) in a matrix.

For example:

\[
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
\]

The second column is twice the first.

The columns are dependent.

Only one independent direction exists:

\[
rank(A)=1
\]

### Why does rank matter?

A flattened screen (rank 1) loses information.

Two different enemy positions:

\[
(-1.5,1)
\]

and:

\[
(-1.5,-2)
\]

both become:

\[
(-1.5,0)
\]

After flattening, the game cannot know which original position produced the clicked screen point.

The transformation lost information, so it cannot be reversed.

**Connection:** A matrix with a zero determinant has no inverse.

---

# Part 4 — Eigenvectors and eigenvalues

## 11. Repeated transformations

What happens when the same matrix is applied repeatedly?

Example: a camera following a spaceship using a spring.

The camera has two state values:

- Offset: how far the camera is from the ship.
- Velocity: how fast the offset changes.

Every frame, the camera updates both values.

- Damping: reduces the velocity, acting like friction.
- Spring stiffness: pulls the camera toward the ship.

The camera state can be represented as:

\[
X=
\begin{bmatrix}
offset\\
velocity
\end{bmatrix}
\]

The update becomes:

\[
X_{new}=MX
\]

After several frames:

\[
X_1=MX_0
\]

\[
X_2=M(MX_0)=M^2X_0
\]

After \(n\) frames:

\[
\boxed{X_n=M^nX_0}
\]

The question is: will the camera settle, or will it move farther and farther away?

---

## 12. Eigenvectors

![Eigenvectors keep their direction; other vectors rotate](assets/eigenvectors.svg)

An **eigenvector** is a nonzero vector whose direction does not change when a matrix transforms it.

The matrix can stretch it, shrink it, or reverse its direction, but it stays on the same line.

Mathematically:

\[
\boxed{Mv=\lambda v}
\]

Where:
- \(M\) = matrix.
- \(v\) = eigenvector.
- \(\lambda\) = eigenvalue.

### Intuition

Imagine a matrix transforms many arrows.

Most arrows change direction.

But some special arrows remain along their original line.

Those special arrows are eigenvectors.

---

## 13. Eigenvalues

An **eigenvalue** tells us how much its corresponding eigenvector is scaled.

\[
Mv=\lambda v
\]

Examples:

| Eigenvalue | Effect |
|---|---|
| \(2\) | Doubles the vector |
| \(0.5\) | Halves the vector |
| \(1\) | Leaves it unchanged |
| \(-1\) | Reverses direction without changing length |
| \(-2\) | Reverses direction and doubles length |
| \(0\) | Sends the vector to zero |

Eigenvalues are especially useful when a matrix is applied repeatedly.

### Repeating an eigenvector transformation

If:

\[
Mv=\lambda v
\]

then:

\[
M^2v=\lambda^2v
\]

and:

\[
M^nv=\lambda^nv
\]

So we can predict what happens after many frames without performing every matrix multiplication individually.

---

## 14. Finding eigenvalues

Start with:

\[
Mv=\lambda v
\]

Move everything to one side:

\[
Mv-\lambda v=0
\]

Use the identity matrix \(I\):

\[
(M-\lambda I)v=0
\]

For a nonzero eigenvector to exist, the matrix must be singular.

Therefore:

\[
\boxed{\det(M-\lambda I)=0}
\]

This equation is called the **characteristic equation**.

Solving it gives the eigenvalues.

### Example

The camera's update matrix is:

\[
M=
\begin{bmatrix}
0.9&0.4\\
-0.1&0.4
\end{bmatrix}
\]

The characteristic equation is:

\[
\det(M-\lambda I)=0
\]

\[
\lambda^2-1.3\lambda+0.4=0
\]

Factor it:

\[
(\lambda-0.8)(\lambda-0.5)=0
\]

Therefore:

\[
\boxed{\lambda_1=0.8,\quad\lambda_2=0.5}
\]

Both eigenvalues have an absolute value smaller than one.

That means both corresponding directions shrink with each frame.

The camera settles.

### Finding eigenvectors

After finding an eigenvalue, substitute it into:

\[
(M-\lambda I)v=0
\]

For \(\lambda=0.8\), an eigenvector is:

\[
v_1=
\begin{bmatrix}
4\\-1
\end{bmatrix}
\]

For \(\lambda=0.5\):

\[
v_2=
\begin{bmatrix}
1\\-1
\end{bmatrix}
\]

These are the special directions that the camera's update matrix does not rotate.

---

## 15. Eigenvalues and stability

The size of the eigenvalues predicts what happens when a matrix is repeatedly applied.

The key is the absolute value of each eigenvalue.

![Eigenvalue magnitude controls stability over repeated frames](assets/eigenvalue-stability.svg)

### Case 1: All eigenvalues have absolute value below 1

\[
|\lambda|<1
\]

The corresponding components shrink over time.

The system settles.

### Case 2: At least one eigenvalue has absolute value greater than 1

\[
|\lambda|>1
\]

The corresponding component grows over time.

The system becomes unstable.

### Case 3: An eigenvalue has absolute value equal to 1

\[
|\lambda|=1
\]

That component does not decay.

It may remain constant or oscillate, depending on the eigenvalue and the system.

### Negative eigenvalues

A negative eigenvalue also reverses direction on each application.

For example:

\[
\lambda=-1.2
\]

The component changes sides every frame and grows by 20%.

This produces an increasingly large oscillation.

### The spectral radius

The **spectral radius** is the largest absolute value among a matrix's eigenvalues.

\[
\rho(M)=\max_i|\lambda_i|
\]

For a discrete-time system, if:

\[
\rho(M)<1
\]

the system's state approaches zero under repeated application.

If:

\[
\rho(M)>1
\]

the system is unstable.

This is the mathematical explanation for why the camera either settles or flies away.

---

## 16. Change of basis

The camera's initial state may not lie exactly along an eigenvector.

But if the two eigenvectors form a basis, we can express the starting state as a combination of them.

Example:

\[
X_0=
-100
\begin{bmatrix}
4\\-1
\end{bmatrix}
+
100
\begin{bmatrix}
1\\-1
\end{bmatrix}
\]

Instead of tracking the original offset and velocity directly, we can track the coefficients of the two eigenvectors.

Each frame:
- The first coefficient is multiplied by 0.8.
- The second coefficient is multiplied by 0.5.

This makes the transformation much easier to understand.

Changing to a basis where a matrix acts simply is called a **change of basis**.

When a matrix has a complete basis of eigenvectors, it can be represented in diagonal form in that basis.

---

## 17. Critically damped springs

Increasing the spring stiffness makes the camera catch up faster.

But making the spring too strong causes instability.

Example comparison:
- A stiffness of 0.1: stable, but slower.
- A stiffness of 3: unstable, with rapidly growing oscillations.
- A stiffness around 0.13: faster settling while the eigenvalues remain real and below one.

The selected behavior is called **critically damped**: the camera settles quickly without overshooting.

This is the practical connection between eigenvalues and game physics.

The exact stiffness thresholds are specific to the update equations and parameters, not universal constants.

---

# 18. Complete concept map

| Concept | What it answers | Example |
|---|---|---|
| Vector | Where and in which direction? | Spaceship movement |
| Magnitude | How long or fast? | Spaceship speed |
| Scalar multiplication | How much should it scale? | Boosting |
| Unit vector | Which direction only? | Aiming bullets |
| Dot product | How much do two directions agree? | Enemy warning light |
| Linear combination | How can we mix vectors? | Combining thrusters |
| Span | What can these vectors reach? | Docking port reachability |
| Linear independence | Does each vector add a new direction? | Broken thruster |
| Basis | What independent directions describe the space? | Standard 2D basis |
| Matrix | How do we transform points? | Rotating the ship |
| Matrix multiplication | How do we combine transformations? | Camera rotation and zoom |
| Determinant | How does a transformation change area? | Squashing and mirroring |
| Linear system | Which combination reaches a target? | Autopilot docking |
| Gaussian elimination | How do we solve a system? | Finding thruster times |
| Inverse | How do we undo a transformation? | Converting mouse coordinates |
| Rank | How many independent directions survive? | Flattened screen |
| Eigenvector | Which direction does not rotate? | Camera spring state |
| Eigenvalue | How much does that direction scale? | Camera stability |
| Spectral radius | Does the repeated transformation settle? | Stable or unstable camera |

---

# 19. Important formulas — quick reference

### Vectors

Magnitude:

\[
\|v\|=\sqrt{x^2+y^2}
\]

Unit vector:

\[
\hat{v}=\frac{v}{\|v\|}
\]

Vector addition:

\[
(a_x,a_y)+(b_x,b_y)
=(a_x+b_x,a_y+b_y)
\]

### Dot product

\[
a\cdot b=a_xb_x+a_yb_y
\]

\[
a\cdot b=\|a\|\|b\|\cos\theta
\]

### Matrices

Matrix-vector multiplication:

\[
\begin{bmatrix}
a&b\\c&d
\end{bmatrix}
\begin{bmatrix}
x\\y
\end{bmatrix}
=
\begin{bmatrix}
ax+by\\cx+dy
\end{bmatrix}
\]

Rotation:

\[
R(\theta)=
\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}
\]

### Determinant

\[
\det(A)=ad-bc
\]

### Linear systems

\[
AX=B
\]

\[
X=A^{-1}B
\]

### Inverse

\[
A^{-1}=
\frac{1}{ad-bc}
\begin{bmatrix}
d&-b\\-c&a
\end{bmatrix}
\]

### Eigenvectors and eigenvalues

\[
Av=\lambda v
\]

Characteristic equation:

\[
\det(A-\lambda I)=0
\]

Repeated transformation:

\[
A^nv=\lambda^nv
\]

Spectral radius:

\[
\rho(A)=\max_i|\lambda_i|
\]

---

# 20. Related next topics

- **Least squares:** Used when there is no exact solution, such as when there are more equations than unknowns.
- **Singular Value Decomposition (SVD):** Breaks a matrix into transformations that can be understood as rotations and stretches.
- **Principal Component Analysis (PCA):** Finds the directions in which data varies the most.

Both SVD and PCA build on ideas from eigenvectors and eigenvalues.

These concepts extend to 3D:
- Vectors have three components.
- Matrices have three columns for 3D transformations.
- The same underlying ideas continue to apply.

---

# 21. Math rendering check

These examples verify the math-rendering pipeline (inline `\( ... \)` and block `\[ ... \]`):

Inline: \(v=(12,5)\)

Block:
\[
\|v\|=\sqrt{12^2+5^2}=13
\]

---

# 22. Main takeaway

Linear algebra is not just a collection of formulas.

It gives us a way to describe how data, objects, and systems move and change.

The progression is:

1. Vectors describe positions and directions.
2. Dot products compare directions.
3. Span and independence describe which directions are available.
4. Matrices transform vectors and points.
5. Matrix multiplication combines transformations.
6. Determinants measure area changes and reveal lost dimensions.
7. Linear systems find the combinations needed to reach a target.
8. Inverses reverse transformations when possible.
9. Rank counts the independent directions that survive.
10. Eigenvectors and eigenvalues explain repeated transformations and stability.

The central idea: **a matrix is a transformation, and linear algebra helps us understand what that transformation does.**
