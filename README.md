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

Two vectors, $\mathbf{A}$ and $\mathbf{B}$, can be added or subtracted by combining their corresponding components. This is represented in the following equations:

$$
\mathbf{A} + \mathbf{B} = (x_1 + x_2)\hat{i} + (y_1 + y_2)\hat{j} + (z_1 + z_2)\hat{k}
$$

$$
\mathbf{A} - \mathbf{B} = (x_1 - x_2)\hat{i} + (y_1 - y_2)\hat{j} + (z_1 - z_2)\hat{k}
$$

where $x_1$, $y_1$ and $z_1$ are the individual components of $\mathbf{A}$, while $x_2$, $y_2$ and $z_2$ are the individual components of $\mathbf{B}$.

### Magnitudes

The magnitude of a vector $\mathbf{A}$ is calculated using the following formula:

$$
\left|\mathbf{A}\right|\ =\ \sqrt{x^{2}+y^{2}+z^{2}}
$$

where $x$, $y$ and $z$ are the individual components of $\mathbf{A}$.

### Unit Vectors (Normalization)

The unit vector of a vector $\mathbf{A}$ is obtained by dividing it by its magnitude, $|\mathbf{A}|$. This is represented in the following equation:

$$
\hat{\mathbf{A}} = \frac{\mathbf{A}}{|\mathbf{A}|}
$$

where $\hat{\mathbf{A}}$ is the unit vector of $\mathbf{A}$.

#### Note: The unit vector of a zero vector is undefined due to division by zero.

### Vector Projection

The scalar projection of a vector $\mathbf{A}$ onto a vector $\mathbf{B}$ is calculated using the following formula:

$$
P_{scalar} = \frac{\mathbf{A}\cdot \mathbf{B}}{|\mathbf{B}|}
$$

Additionally, the vector projection can be determined by multiplying the projection with the unit vector of $\mathbf{B}$. This is represented in the following equation:

$$
\mathbf{P} = |\mathbf{P_{scalar}}|\cdot \hat{\mathbf{B}} = \frac{\mathbf{A}\cdot \mathbf{B}}{|\mathbf{B}|}\cdot \hat{\mathbf{B}}
$$
