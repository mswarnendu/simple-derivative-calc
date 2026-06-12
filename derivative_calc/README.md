# Simple Numerical Derivative Calculator

A lightweight Python tool that calculates the instantaneous rate of change (derivative) of any mathematical function at a given point using numerical differentiation.

## How It Works

Instead of relying on algebraic shortcuts (like the Power Rule), this calculator applies the fundamental definition of a derivative. It zooms in microscopically on a curve to calculate a micro-scale rise over run:

$$\frac{dy}{dx} \approx \frac{f(x + h) - f(x)}{h}$$

By setting the step-size ($h$) to an infinitesimally small value like `0.00001`, the script approximates the exact slope of a curve at a single point.

## Features

- **Pass Functions as Parameters:** The calculator accepts Python functions as arguments. This means the calculator engine is completely dynamic and can evaluate any equation you pass into it without rewriting the core logic.
- **Configurable Precision:** The step-size ($h$) can be adjusted to experiment with mathematical accuracy.
- **Pure Python:** Built entirely using standard library features with zero external dependencies.
