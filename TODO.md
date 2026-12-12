# To do

## Make what exists readable
- [X] The numerical result and the analytic curve are both visible in the plot (neither hides the other).
- [X] The difference between them is shown on its own, with its maximum value reported.
- [ ] Show that the error shrinks when the step Δ shrinks, with a few Δ values and the resulting errors side by side.

## See the mechanism (the main goal)
- [ ] For one chosen t, a view with f(τ), the flipped and shifted g(t − τ), and their product, with the area under the product visibly marked and its value printed.
- [ ] The value of t can be changed (or animated), so the area changes as t moves.
- [ ] The output curve (f * g)(t) builds up alongside, with the current t marked on it.
- [ ] Make the point visible that the flip is the "age" t − τ: the part of g that meets the newest part of f is g's early part.

## Test other cases against known answers
- [ ] Box with box: the expected shape appears.
- [ ] Gaussian with Gaussian: the result is a Gaussian, and the width follows the expected rule for combining the two widths.
- [ ] A very narrow pulse as one function: the other function is reproduced (the δ-as-identity check).
- [ ] Swapping f and g gives the same result (symmetry).
- [ ] The area of the result equals the product of the areas of f and g.

## Convolution theorem (connects to Riley §13.1)
- [ ] Compute the same convolution through the transform domain (transform both, multiply, transform back) and compare with the direct result, reporting the maximum difference.
- [ ] Explain, in the README, where the two results disagree and why (edges, finite window).
- [ ] After you do Exercise 5 by hand: compare the numerical transform of a Gaussian with the analytic result from the exercise.

## Housekeeping
- [ ] The τ grid covers the full extent of both functions, or the limitation is documented.
- [ ] README says what the project demonstrates and how to run it, in place of the template text.
- [ ] Remove unused dependencies; use the standard name for the operation.
