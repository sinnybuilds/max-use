# Regression Playground

Click to place training points (shift-click for test points), then move the sliders:
- **Polynomial order** builds the design matrix P = [1, x, x², …].
- **Ridge λ** adds λI to PᵀP (the bias term is not penalised).

It solves w = (PᵀP + λI)⁻¹Pᵀy with Gaussian elimination, draws the fit, and shows train vs test MSE and the weights. Good for seeing overfitting: crank the order up with few points and watch test MSE explode, then raise λ.

## Deploy
Single HTML file, no dependencies. Use the repo-level GitHub Pages workflow, or drag the folder onto Netlify Drop.

## Ideas to extend
- Add classification (one-hot targets + argmax) to match the EE2211 classification lectures.
- Add k-fold cross-validation to choose the order automatically.
