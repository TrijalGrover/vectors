# Vector Class

A Python program that uses object-oriented programming to implement a vector class.

## Overview

This project implements a vector class in Python using object-oriented programming. It supports operations for basic vector arithmetic such as addition, subtraction and scalar multiplication. 

It also supports operations such as dot and cross products, vector projections, calculating the magnitude of a vector, normalization to obtain a unit vector, determining the angle between two vectors, checking orthogonality and creating vectors from direction cosines.

## Features

This class supports the following operations:

- Vector addition and subtraction
- Scalar multiplication
- Calculation of vector magnitude
- Normalization to obtain unit vectors
- Dot product
- Cross product
- Scalar and vector projection
- Calculating the angle between two vectors
- Checking vector orthogonality
- Creating vectors from direction cosines

## Mathematical Theory

### Vector Addition and Subtraction

Two vectors, $\vec{A}$ and $\vec{B}$, can be added or subtracted by combining their corresponding components. This operation is represented in the following equations:

$$
\vec{A} + \vec{B} = (x_1 + x_2)\hat{i} + (y_1 + y_2)\hat{j} + (z_1 + z_2)\hat{k}
$$

$$
\vec{A} - \vec{B} = (x_1 - x_2)\hat{i} + (y_1 - y_2)\hat{j} + (z_1 - z_2)\hat{k}
$$

where $x_1$, $y_1$ and $z_1$ are the individual components of $\vec{A}$, while $x_2$, $y_2$ and $z_2$ are the individual components of $\vec{B}$.

---

### Scalar Multiplication

A vector $\vec{A}$ can be multiplied by some scalar $k$ to obtain a new vector whose components are each multiplied by $k$. This operation is represented in the following equation:

$$
k\vec{A} = k(x\hat{i} + y\hat{j} + z\hat{k}) = (k\cdot x)\hat{i} + (k\cdot y)\hat{j} + (k\cdot z)\hat{k}
$$

where $x$, $y$ and $z$ are the individual components of $\vec{A}$.

---

### Magnitudes

The magnitude of a vector $\vec{A}$ is calculated using the following formula:

$$
\left|\vec{A}\right|\ = \sqrt{x^{2}+y^{2}+z^{2}}
$$

where $x$, $y$ and $z$ are the individual components of $\vec{A}$.

---

### Unit Vectors (Normalization)

The unit vector of a vector $\vec{A}$ is obtained by dividing it by its magnitude, $|\vec{A}|$. This is represented in the following equation:

$$
\hat{A} = \frac{\vec{A}}{|\vec{A}|}
$$

where $\hat{A}$ is the unit vector of $\vec{A}$.

> [!NOTE]
> The unit vector of a zero vector is undefined due to division by zero.

---

### Dot Product

The dot product of vectors $\vec{A}$ and $\vec{B}$ is calculated by using the following formula:

$$
\vec{A}\cdot \vec{B} = |\vec{A}||\vec{B}|\cos\theta
$$

where $\theta$ is the angle between $\vec{A}$ and $\vec{B}$.

> [!NOTE]
> When $\theta = 90^\circ$, the dot product is $0$ as $\cos90^\circ = 0$. Conversely, when $\theta = 0^\circ$, the dot product is simply the product of the magnitudes of $\vec{A}$ and $\vec{B}$ as $\cos0^\circ = 1$.

---

### Cross Product

The cross product of two vectors $\vec{A}$ and $\vec{B}$ gives a vector which is perpendicular to the plane that these vectors lie in.

#### Determinant Form

The cross product of $\vec{A}$ and $\vec{B}$ is calculated by using the following formula:

$$
\vec{A}\times \vec{B} = \begin{vmatrix}
\hat{i} & \hat{j} & \hat{k} \\
x_1 & y_1 & z_1 \\
x_2 & y_2 & z_2
\end{vmatrix} = (y_1z_2 - z_1y_2)\hat{i} - (x_1z_2 - z_1x_2)\hat{j} + (x_1y_2 - y_1x_2)\hat{k} = |\vec{A}||\vec{B}|\sin\theta\hat{n}
$$

where $x_1$, $y_1$ and $z_1$ are the individual components of $\vec{A}$, while $x_2$, $y_2$ and $z_2$ are the individual components of $\vec{B}$, and $\hat{n}$ is a unit vector pointing along a direction perpendicular to the plane of $\vec{A}$ and $\vec{B}$.

> [!NOTE]
> There are two possible perpendicular directions. If one of them is $\hat{n}$ then the other is $-\hat{n}$.

#### Magnitude Form

The magnitude of the cross product of $\vec{A}$ and $\vec{B}$ is calculated by using the following formula:

$$
|\vec{A}\times \vec{B}| = |\vec{A}||\vec{B}|\sin\theta
$$

> [!NOTE]
> When $\theta = 0^\circ$, the cross product is a zero vector, i.e., $\vec{0}$.<br>
> If $\vec{A}$ and $\vec{B}$ are collinear vectors, i.e., $\vec{A} = \lambda\vec{B}$, then the cross product is always a zero vector $\vec{0}$.<br>
> The cross product operation is not commutative, i.e., $\vec{A}\times \vec{B} \neq \vec{B}\times \vec{A}$. Instead, $\vec{A}\times \vec{B} = -(\vec{B}\times \vec{A})$.

---

### Vector Projection

The scalar projection of a vector $\vec{A}$ onto a vector $\vec{B}$ is calculated using the following formula:

$$
P_{scalar} = \frac{\vec{A}\cdot \vec{B}}{|\vec{B}|}
$$

The vector projection can then be obtained by multiplying the scalar projection with the unit vector of $\vec{B}$.

$$
\vec{P} = P_{scalar}\cdot \hat{B} = \frac{\vec{A}\cdot \vec{B}}{|\vec{B}|}\cdot \hat{{B}}
$$

---

### Angle Between Two Vectors

The angle between two vectors can be calculated by using the properties of their dot product. From the following formula:

$$
\vec{A}\cdot \vec{B} = |\vec{A}||\vec{B}|\cos\theta
$$

Rearranging, we can obtain:

$$
\theta = \cos^{-1}\left(\frac{\vec{A}\cdot \vec{B}}{|\vec{A}||\vec{B}|}\right)
$$

Alternatively, it can also be calculated by using the properties of their cross product. From the following formula:

$$
|\vec{A}\times \vec{B}| = |\vec{A}||\vec{B}|\sin\theta
$$

Rearranging, we can obtain:

$$
\theta = \sin^{-1}\left(\frac{|\vec{A}\times \vec{B}|}{|\vec{A}||\vec{B}|}\right)
$$

### Orthogonality of Two Vectors

Two vectors are orthogonal if they are perpendicular to each other. It is possible to determine whether two vectors are orthogonal by checking the value of their dot product, provided both vectors are non-zero.

$$
\vec{A}\cdot \vec{B} = 0   \Leftrightarrow   \theta = 90^\circ
$$

This is because the $\cos\theta$ term in the dot product formula can only equal 0 if $\theta = 90^\circ$.

### Determining Vectors from Direction Cosines

It is possible to determine a vector from its direction cosines, due to the following relationship:

$$
\vec{A} = |\vec{A}|\cos\alpha\hat{i} + |\vec{A}|\cos\beta\hat{j} + |\vec{A}|\cos\gamma\hat{k}
$$

where $\alpha$, $\beta$ and $\gamma$ are the angles the vector makes with the $x$, $y$ and $z$ axes respectively.

> [!NOTE]
> The angles $\alpha$, $\beta$ and $\gamma$ must satisfy the following relationship: $\boxed{\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1}$ <br>
> This is because the direction cosines are the components of a unit vector, whose magnitude must always equal 1.

## Usage

### Creating Vectors

Vectors can be created by passing their three components into the `vector` class.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)
B = vector(4, 5, 6)
print(A, B)
```

#### Output

```text
(1 2 3) (4 5 6)
```

---

### Adding and Subtracting Vectors

Vectors can be added and subtracted by simply using the `+` and `-` operators in Python.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)
B = vector(4, 5, 6)

# addition

C = A + B
print("Added result:", C)

# subtraction

D = A - B
print("Subtracted result:", D)
```

#### Output

```text
Added result: (5 7 9)
Subtracted result: (-3 -3 -3)
```

---

### Scalar Multiplication

Vectors can be multiplied by a scalar by simply using the `*` operator in Python.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)
B = vector(4, 5, 6)

print(2 * A)
print(B * -3) # scalars can be multiplied on either side of a vector
```

#### Output

```text
(2 4 6)
(-12 -15 -18)
```

---

### Magnitude

The magnitude of a vector can be obtained by using the `magnitude()` method.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)

print(A.magnitude())
```

#### Output

```text
3.7416573867739413
```

---

### Normalization to Unit Vector

A vector can be normalized (to obtain the unit vector) by using the `unit()` method.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)
B = vector(-4, -5, 6)
C = vector(0, 0, 0)

print(A.unit())
print(B.unit())
print(C.unit())
```

#### Output

```text
(0.2672612419124244 0.5345224838248488 0.8017837257372732)
(-0.4558423058385518 -0.5698028822981898 0.6837634587578276)
No unit vector exists for a zero vector, division by zero.
(0 0 0)
```

> [!NOTE]
> The method will print a warning when `unit()` is used on a zero vector. In this case, a zero vector `(0 0 0)` will always be returned.

---

### Dot and Cross Products

The dot and cross products for a pair of vectors can be obtained by using the `dot()` and `cross()` methods.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)
B = vector(4, 5, 6)

D = A.dot(B)
X1 = A.cross(B)
X2 = B.cross(A)

print(D)
print(X1)
print(X2)
```

#### Output

```text
32
(-3 6 -3)
(3 -6 3)
```

> [!NOTE]
> For two vectors `A` and `B`, `A.cross(B)` is equivalent to $\vec{A}\times \vec{B}$, whereas `B.cross(A)` is equivalent to $\vec{B}\times \vec{A}$.

---

### Vector Projections

The projection of a vector onto another can be obtained by using the `project()` method. The second argument is optional. If it is set to `True`, the method will return the projection in vector form.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)
B = vector(4, 5, 6)

P1 = A.project(B)
P2 = B.project(A, True)

print(P1)
print(P2)
```

#### Output

```text
3.6467384467084143
(2.285714285714286 4.571428571428572 6.857142857142858)
```

> [!NOTE]
> For two vectors `A` and `B`, `A.project(B)` is the projection of A onto B, whereas `B.project(A)` is the projection of B onto A. <br>
> If the vector used in the `project()` argument is a zero vector, either `0` (if the second argument is `False`) or a zero vector `(0 0 0)` (if the second argument is `True`) will be returned.

---

### Angle Between Two Vectors

The angle between two vectors can be obtained by using the `getAngleWith()` method.

#### Example

```python
from vector import vector

A = vector(1, 2, 3)
B = vector(4, 5, 6)
C = vector(0, 0, 0)

print(A.getAngleWith(B))
print(B.getAngleWith(C))
```

#### Output

```text
12.933154491899135
No angle exists for this pair of vectors, division by zero.
0
```

> [!NOTE]
> The method will print a warning when `getAngleWith()` is used if either vector is a zero vector. In this case, a `0` will always be returned.

---

### Vector Orthogonality

The orthogonality of a pair of vectors can be checked by using the `isOrthogonalTo()` method.

#### Example

```python
from vector import vector

A = vector(1, 0, 0)
B = vector(0, 2, 0)
C = vector(3, 4, 6)

print(A.isOrthogonalTo(B))
print(B.isOrthogonalTo(C))
```

#### Output

```text
True
False
```

---

### Creating Vectors from Direction Cosines

Vectors can be created from direction cosines using the `fromDirectionCosines()` function. It takes four arguments: the angles **(in degrees)** with the $x$, $y$ and $z$ axes as well as the magnitude of the vector.

#### Example

```python
from vector import fromDirectionCosines

A = fromDirectionCosines(60, 60, 45, 3)
print(A)

B = fromDirectionCosines(30, 45, 60, 5)
print(B)
```

#### Output

```text
(1.5000000000000004 1.5000000000000004 2.121320343559643)
Invalid direction cosines.
(0 0 0)
```

> [!NOTE]
> When the `fromDirectionCosines()` function is given angles which do not satisfy the direction cosine relationship, it will print a warning and always return a zero vector `(0 0 0)`. Additionally, if a negative value for magnitude is used as an argument, the absolute value will be taken.
