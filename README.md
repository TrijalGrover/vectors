# Vector Class

A Python program that uses object-oriented programming to implement a vector class.

## Overview

This project implements a vector class in Python using object-oriented programming. It supports operations for basic vector arithmetic such as addition, subtraction, scalar multiplication, dot and cross products, and vector projections.

It also supports calculating the magnitude of a vector, normalization to obtain a unit vector, determining the angle between two vectors and checking orthogonality.

## Features

This class supports the following operations:

- Vector addition and subtraction
- Scalar multiplication
- Calculation of vector magnitude
- Normalization to obtain unit vectors
- Dot product
- Cross product
- Scalar and vector projection

## Mathematical Theory

### Vector Addition and Subtraction

Two vectors, $\vec{A}$ and $\vec{B}$, can be added or subtracted by combining their corresponding components. This is represented in the following equations:

$$
\vec{A} + \vec{B} = (x_1 + x_2)\hat{i} + (y_1 + y_2)\hat{j} + (z_1 + z_2)\hat{k}
$$

$$
\vec{A} - \vec{B} = (x_1 - x_2)\hat{i} + (y_1 - y_2)\hat{j} + (z_1 - z_2)\hat{k}
$$

where $x_1$, $y_1$ and $z_1$ are the individual components of $\vec{A}$, while $x_2$, $y_2$ and $z_2$ are the individual components of $\vec{B}$.

### Magnitudes

The magnitude of a vector $\vec{A}$ is calculated using the following formula:

$$
\left|\vec{A}\right|\ = \sqrt{x^{2}+y^{2}+z^{2}}
$$

where $x$, $y$ and $z$ are the individual components of $\vec{A}$.

### Unit Vectors (Normalization)

The unit vector of a vector $\vec{A}$ is obtained by dividing it by its magnitude, $|\vec{A}|$. This is represented in the following equation:

$$
\hat{\vec{A}} = \frac{\vec{A}}{|\vec{A}|}
$$

where $\hat{\mathbf{A}}$ is the unit vector of $\vec{A}$.

#### Note: The unit vector of a zero vector is undefined due to division by zero.

### Vector Projection

The scalar projection of a vector $\vec{A}$ onto a vector $\vec{B}$ is calculated using the following formula:

$$
P_{scalar} = \frac{\vec{A}\cdot \vec{B}}{|\vec{B}|}
$$

Additionally, the vector projection can be determined by multiplying the projection with the unit vector of $\mathbf{B}$. This is represented in the following equation:

$$
\vec{P} = \mathbf{P_{scalar}}\cdot \hat{\mathbf{B}} = \frac{\vec{A}\cdot \vec{B}}{|\vec{B}|}\cdot \hat{\mathbf{B}}
$$
