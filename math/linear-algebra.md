# Linear Algebra — Complete Knowledge Notes

**Topic:** Linear Algebra fundamentals (vectors, matrices, transformations, systems, eigenvalues)
**Context:** Concepts explained through a 2D spaceship game (movement, aiming, thrusters, camera, docking, stability)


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

> v=⎡ x ⎤
>   ⎣ y ⎦

For example:

> v=⎡ 3 ⎤
>   ⎣ 4 ⎦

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

> O = (0,0)

If the spaceship is at:

> P = (2,1)

it is 2 units right and 1 unit up from the origin.

### Vector addition

To move an object, add its velocity to its position.

Suppose:

> P = (2,1)

and its velocity is:

> v = (3,4)

After one time unit:

> P + v = (2+3, 1+4) = (5,5)

After another time unit:


(5,5) + (3,4) = (8,9)


**Important:** Vector addition is component-by-component.

### Vector length (magnitude)

The length of a vector tells us how large it is.

Using Pythagoras:

> ‖v‖ = √(x² + y²)

For:

> v = (3,4)

we get:

> ‖v‖ = √(3² + 4²)
> =√25=5

So the spaceship moves at 5 units per second.

### Scalar multiplication (scaling)

A **scalar** is an ordinary number used to multiply a vector.


2[3; 4]
=
> ⎡ 6 ⎤
> ⎣ 8 ⎦

The vector becomes twice as long, but its direction stays the same.

- Positive scalar: same direction.
- Negative scalar: opposite direction.
- Scalar between 0 and 1: shorter vector.

### Unit vectors

A **unit vector** has a length of exactly 1.

It represents direction without carrying a particular distance or speed.

To normalize a vector, divide it by its length:

> v̂ = v / ‖v‖

For:

> v = (12,5)

its length is:

> √(12² + 5²) = 13

Therefore:

> v̂ = (12/13, 5/13)

Approximately:

> v̂ = (0.92, 0.38)

If a bullet should travel at 26 units per second:

> vᵇᵘˡˡᵉᵗ = 26v̂

The unit vector gives the direction; the scalar 26 gives the speed.

### Finding the direction from one point to another

Suppose the spaceship is at:

> S = (2,1)

and the enemy is at:

> E = (14,6)

The vector from the spaceship to the enemy is:


E − S = (14−2, 6−1) = (12,5)


**Remember:** To get the direction from point A to point B, subtract A from B.

---

## 3. Dot product

The **dot product** takes two vectors and produces one number.

For two 2D vectors:

> a=(aₓ,aᵧ), b=(bₓ,bᵧ)

the dot product is:

> a · b = aₓbₓ + aᵧbᵧ

Example:


a = (0.6,0.8)

> b = (12,5)

Then:

> a · b = (0.6)(12) + (0.8)(5)

= 7.2 + 4 = 11.2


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

> a· b=‖a‖‖b‖cosθ

Where θ is the angle between the vectors.

When the first vector is a unit vector:

> ‖a‖=1

So:

> a· b=‖b‖cosθ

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

> a· b=cosθ

Since:


cos(60^circ)=0.5


the condition is:

> a · b > 0.5

This checks the angle without calculating the angle itself.

**Why normalize first?**

Without normalization, a distant enemy could produce a large dot product simply because its position vector is long.

Normalizing removes the distance effect, leaving the cosine of the angle.

### Lighting in computer graphics

The dot product also helps calculate surface brightness.

A surface has a **normal vector**: a unit vector pointing straight out of the surface.

The light has a direction vector.

The basic diffuse-lighting calculation is:

> brightness = max(0, n · l)

Where:
- n = surface normal
- l = light direction (as a unit vector)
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

> A = (1,2)

Thruster B moves it:

> B = (3,1)

The player can control how long each thruster fires.

### Linear combination

A **linear combination** is a mixture of vectors using scalar multiplication and addition.


xA + yB


For example, firing A for 2 seconds and B for 1 second:


2A + B


= 2(1,2) + (3,1)


= (2,4) + (3,1) = (5,5)


The spaceship moves by 5 units right and 5 units up.

The values x and y can also be fractions or negative numbers.

### Span

![Span: independent vectors cover the plane, dependent vectors collapse to a line](assets/span-independence.svg)

The **span** of a set of vectors is every vector you can create by taking their linear combinations.

> Span(A,B) = { xA + yB }

In the example, the two thrusters point in different directions. Their combinations can reach every point in the 2D plane.

But suppose B is changed to:

> B = (2,4)

Notice:

> B = 2A

The second thruster points in exactly the same direction as the first.

Now every combination stays on one line. The spaceship cannot reach the entire plane.

### Linear independence

Vectors are **linearly independent** when none of them can be made by combining the others.

Vectors are **linearly dependent** when at least one vector can be made from the others.

In the example:

> A = (1,2), B = (3,1)

are independent.

But:

> A = (1,2), B = (2,4)

are dependent because:

> B = 2A

**Intuition:** An independent vector contributes a new direction.

### Basis

A **basis** is a set of linearly independent vectors that can span the entire space.

For a 2D plane, a basis contains two independent vectors.

The standard basis is:

> e₁ = (1,0)

> e₂ = (0,1)

Every 2D vector can be expressed using these two vectors.

For example:


(7,5) = 7(1,0) + 5(0,1)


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

> M = ⎡ a  b ⎤
>     ⎣ c  d ⎦

A matrix can describe a transformation: a rule that moves points and vectors.

### The important idea: columns describe where basis vectors go

The standard basis vectors are:

> e₁ = (1,0), e₂ = (0,1)

Suppose a transformation sends them to:

> e₁ → (0,1)

> e₂ → (−1,0)

Put the resulting vectors into the matrix as columns:


M=
> ⎡ 0  -1 ⎤
> ⎣ 1  0 ⎦

This matrix rotates the plane 90 degrees counterclockwise.

### Matrix-vector multiplication

![A 90° rotation matrix transforms basis vectors and a point](assets/matrix-rotation.svg)

A matrix transforms a vector.


M
> ⎡ x ⎤
> ⎣ y ⎦
=
> ⎡ ax+by ⎤
> ⎣ cx+dy ⎦

Example:


M=
> ⎡ 0  -1 ⎤
> ⎣ 1  0 ⎦

and:

> v=⎡ 2 ⎤
>   ⎣ 0 ⎦

Then:

> Mv=
> ⎡ 02+(-1)0 ⎤
> ⎣ 12+00 ⎦
=
> ⎡ 0 ⎤
> ⎣ 2 ⎦

The point moves from 2 units right to 2 units up.

### Common transformations

**Scaling:**

> ⎡ 2  0 ⎤
> ⎣ 0  2 ⎦

Doubles both dimensions.

**Horizontal reflection:**

> ⎡ -1  0 ⎤
> ⎣ 0   1 ⎦

Flips the horizontal direction.

**Rotation:**

> Rθ=
> ⎡ cosθ  -sinθ ⎤
> ⎣ sinθ  cosθ ⎦

Rotates every point by angle θ.

For 30 degrees:


R(30^circ)=
> ⎡ 0.866  -0.5 ⎤
> ⎣ 0.5    0.866 ⎦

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


R=
> ⎡ 0  -1 ⎤
> ⎣ 1  0 ⎦

The zoom matrix is:


S=
> ⎡ 0.5  0 ⎤
> ⎣ 0    0.5 ⎦

To rotate first and zoom second:

> M = SR

M=
> ⎡ 0    -0.5 ⎤
> ⎣ 0.5  0 ⎦

Now one multiplication performs both operations.

### Order matters

In general:


AB≠ BA


Matrix multiplication is not commutative.

The matrix nearest to the vector acts first:


ABv


means:
1. Apply B to v.
2. Apply A to the result.

This is especially important in:
- Camera systems
- Game engines
- 3D graphics
- Animation pipelines

### Translation and camera movement

A camera can move the world relative to the camera by subtracting the camera position.

If:

> Enemy = (12,7)

and:

> Camera = (10,4)

then the enemy relative to the camera is:


(12,7) − (10,4) = (2,3)


Then the camera rotates and zooms the result.

A translation cannot be represented by an ordinary 2×2 linear transformation alone. This step is kept separate.

In graphics, a larger matrix representation called a homogeneous transformation matrix can combine translation and linear transformations.

---

## 7. Determinants

The **determinant** is a single number calculated from a square matrix.

For a 2×2 matrix:

> M = ⎡ a  b ⎤
>     ⎣ c  d ⎦

the determinant is:

> detM=ad-bc

### What does it tell us?

![Determinant as area scaling](assets/determinant-area.svg)

The determinant tells us how a transformation changes area.

For example:


M=
> ⎡ 2  0 ⎤
> ⎣ 0  0.5 ⎦

Then:


detM=20.5-0=1


The shape becomes twice as wide and half as tall.

Its area remains unchanged.

### More examples

**Zoom by 0.5 in both directions:**


M=
> ⎡ 0.5  0 ⎤
> ⎣ 0    0.5 ⎦

detM=0.25


Every area becomes one quarter of its original size.

**Reflection:**


M=
> ⎡ -1  0 ⎤
> ⎣ 0   1 ⎦

> detM=-1

The area stays the same size, but the orientation flips.

**Flattening:**


M=
> ⎡ 1  0 ⎤
> ⎣ 0  0 ⎦

> detM=0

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

> A = (1,2)

Thruster B:

> B = (3,1)

Target:

> P = (7,5)

We want to find how long to fire each thruster.

Let:
- x = firing time for A.
- y = firing time for B.

The equations are:


x + 3y = 7


2x + y = 5


### Matrix form

These equations can be written as:

> ⎡ 1  3 ⎤
> ⎣ 2  1 ⎦
> ⎡ x ⎤
> ⎣ y ⎦
=
> ⎡ 7 ⎤
> ⎣ 5 ⎦

In general:

> AX = B

Where:
- A = coefficient matrix.
- X = unknown variables.
- B = target values.

### Solving using elimination

Start with:


x + 3y = 7


2x + y = 5


Double the first equation:


2x + 6y = 14


Subtract the second equation:


(2x + 6y) − (2x + y) = 14 − 5


5y = 9


y = 1.8


Substitute into the first equation:


x+31.8=7


x = 1.6


The solution is:


x = 1.6, y = 1.8


The two thrusters reach the target exactly.

### Gaussian elimination

**Gaussian elimination** is a systematic method for solving systems of linear equations.

Instead of working with equations individually, we organize their coefficients into a matrix.

The augmented matrix is:


[
> ⎡ 1  3  7 ⎤
> ⎣ 2  1  5 ⎦
]


Subtract twice the first row from the second:


[
> ⎡ 1  3   7 ⎤
> ⎣ 0  -5  -9 ⎦
]


Now solve from the bottom upward.

This is the same elimination process, organized into matrix form.

In practice, numerical linear algebra libraries (e.g., LAPACK, used by NumPy) solve these problems efficiently.

---

## 9. Inverse matrices

An **inverse matrix** reverses the transformation performed by another matrix.

If:

> AB = I

then B is the inverse of A, written:

> B = A⁻¹

The matrix I is the **identity matrix**:


I=
> ⎡ 1  0 ⎤
> ⎣ 0  1 ⎦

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


A=
> ⎡ a  b ⎤
> ⎣ c  d ⎦

the inverse is:


A-1=
1/(ad-bc)
> ⎡ d   -b ⎤
> ⎣ -c  a ⎦

Notice that:


ad-bc=detA


So the inverse requires dividing by the determinant.

### Example


A=
> ⎡ 2  0 ⎤
> ⎣ 0  2 ⎦

Its determinant is:

> detA=4

Its inverse is:

> A⁻¹ =
frac14
> ⎡ 2  0 ⎤
> ⎣ 0  2 ⎦
=
> ⎡ 0.5  0 ⎤
> ⎣ 0    0.5 ⎦

The original matrix doubles the size. The inverse halves it.

### Inverse of a sequence

If:

> M = AB

then:

> M^-1=B⁻¹A⁻¹

The order reverses.

This is essential when reversing:
- Camera transformations
- Object transformations
- Coordinate conversions
- Chains of graphics operations

### Solving a linear system using the inverse

We have:

> AX = B

Multiply both sides by A⁻¹:

> A⁻¹AX = A⁻¹B

Since:

> A⁻¹A = I

we get:

> X=A-1B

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


A=
> ⎡ 1  0 ⎤
> ⎣ 0  1 ⎦

Both directions survive.

> rankA=2

### Example: flattening


A=
> ⎡ 1  0 ⎤
> ⎣ 0  0 ⎦

The vertical direction disappears.

Every point becomes:

> (x,y) → (x,0)

Only one direction survives.

> rankA=1

### Example: everything becomes one point


A=
> ⎡ 0  0 ⎤
> ⎣ 0  0 ⎦

Everything becomes:


(0,0)

> rankA=0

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


A=
> ⎡ 1  2 ⎤
> ⎣ 2  4 ⎦

The second column is twice the first.

The columns are dependent.

Only one independent direction exists:

> rankA=1

### Why does rank matter?

A flattened screen (rank 1) loses information.

Two different enemy positions:


(-1.5,1)


and:


(-1.5,-2)


both become:


(-1.5,0)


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


X=
> ⎡ offset ⎤
> ⎣ velocity ⎦

The update becomes:

> Xnew=MX

After several frames:

> X₁ = M X₀

> X₂ = M(MX₀) = M²X₀

After n frames:

> Xₙ = MⁿX₀

The question is: will the camera settle, or will it move farther and farther away?

---

## 12. Eigenvectors

![Eigenvectors keep their direction; other vectors rotate](assets/eigenvectors.svg)

An **eigenvector** is a nonzero vector whose direction does not change when a matrix transforms it.

The matrix can stretch it, shrink it, or reverse its direction, but it stays on the same line.

Mathematically:

> Mv=λ v

Where:
- M = matrix.
- v = eigenvector.
- λ = eigenvalue.

### Intuition

Imagine a matrix transforms many arrows.

Most arrows change direction.

But some special arrows remain along their original line.

Those special arrows are eigenvectors.

---

## 13. Eigenvalues

An **eigenvalue** tells us how much its corresponding eigenvector is scaled.

> Mv=λ v

Examples:

| Eigenvalue | Effect |
|---|---|
| 2 | Doubles the vector |
| 0.5 | Halves the vector |
| 1 | Leaves it unchanged |
| -1 | Reverses direction without changing length |
| -2 | Reverses direction and doubles length |
| 0 | Sends the vector to zero |

Eigenvalues are especially useful when a matrix is applied repeatedly.

### Repeating an eigenvector transformation

If:

> Mv=λ v

then:

> M²v = λ²v

and:

> Mⁿv = λⁿv

So we can predict what happens after many frames without performing every matrix multiplication individually.

---

## 14. Finding eigenvalues

Start with:

> Mv=λ v

Move everything to one side:

> Mv-λ v=0

Use the identity matrix I:

> (M-λ I)v=0

For a nonzero eigenvector to exist, the matrix must be singular.

Therefore:

> det(M-λ I)=0

This equation is called the **characteristic equation**.

Solving it gives the eigenvalues.

### Example

The camera's update matrix is:


M=
> ⎡ 0.9   0.4 ⎤
> ⎣ -0.1  0.4 ⎦

The characteristic equation is:

> det(M-λ I)=0

> λ² − 1.3λ + 0.4 = 0

Factor it:

> (λ − 0.8)(λ − 0.5) = 0

Therefore:

> λ₁ = 0.8,  λ₂ = 0.5

Both eigenvalues have an absolute value smaller than one.

That means both corresponding directions shrink with each frame.

The camera settles.

### Finding eigenvectors

After finding an eigenvalue, substitute it into:

> (M-λ I)v=0

> For λ=0.8, an eigenvector is:

> v₁=
> ⎡ 4 ⎤
> ⎣ -1 ⎦

> For λ=0.5:

> v₂=
> ⎡ 1 ⎤
> ⎣ -1 ⎦

These are the special directions that the camera's update matrix does not rotate.

---

## 15. Eigenvalues and stability

The size of the eigenvalues predicts what happens when a matrix is repeatedly applied.

The key is the absolute value of each eigenvalue.

![Eigenvalue magnitude controls stability over repeated frames](assets/eigenvalue-stability.svg)

### Case 1: All eigenvalues have absolute value below 1


|λ| < 1


The corresponding components shrink over time.

The system settles.

### Case 2: At least one eigenvalue has absolute value greater than 1


|λ| > 1

The corresponding component grows over time.

The system becomes unstable.

### Case 3: An eigenvalue has absolute value equal to 1


|λ| = 1


That component does not decay.

It may remain constant or oscillate, depending on the eigenvalue and the system.

### Negative eigenvalues

A negative eigenvalue also reverses direction on each application.

For example:

> λ = −1.2

The component changes sides every frame and grows by 20%.

This produces an increasingly large oscillation.

### The spectral radius

The **spectral radius** is the largest absolute value among a matrix's eigenvalues.

> ρM=maxᵢ|λᵢ|

For a discrete-time system, if:

> ρM<1

the system's state approaches zero under repeated application.

If:

> ρM>1

the system is unstable.

This is the mathematical explanation for why the camera either settles or flies away.

---

## 16. Change of basis

The camera's initial state may not lie exactly along an eigenvector.

But if the two eigenvectors form a basis, we can express the starting state as a combination of them.

Example:

> X₀=
-100
> ⎡ 4 ⎤
> ⎣ -1 ⎦
+
100
> ⎡ 1 ⎤
> ⎣ -1 ⎦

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

> ‖v‖ = √(x² + y²)

Unit vector:

> v̂ = v / ‖v‖

Vector addition:


(aₓ,aᵧ)+(bₓ,bᵧ)
> =(aₓ+bₓ,aᵧ+bᵧ)

### Dot product

> a · b = aₓbₓ + aᵧbᵧ

> a· b=‖a‖‖b‖cosθ

### Matrices

Matrix-vector multiplication:

> ⎡ a  b ⎤
> ⎣ c  d ⎦
> ⎡ x ⎤
> ⎣ y ⎦
=
> ⎡ ax+by ⎤
> ⎣ cx+dy ⎦

Rotation:

> Rθ=
> ⎡ cosθ  -sinθ ⎤
> ⎣ sinθ  cosθ ⎦

### Determinant

> detA=ad-bc

### Linear systems

> AX = B

> X = A⁻¹B

### Inverse

> A⁻¹ =
1/(ad-bc)
> ⎡ d   -b ⎤
> ⎣ -c  a ⎦

### Eigenvectors and eigenvalues

> Av=λ v

Characteristic equation:

> det(A-λ I)=0

Repeated transformation:

> Aⁿv = λⁿv

Spectral radius:

> ρA=maxᵢ|λᵢ|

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

# 21. Main takeaway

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
