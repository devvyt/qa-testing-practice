## `BUG-01`: [Cart] Product stays in the cart after clicking remove

**Environment**:
- URL: https://with-bugs.practicesoftwaretesting.com/#/
- Browser: Mozilla Firefox 161.0 (64-bit)
- OS: macOS Tahoe 26.6.2
- Account: Not signed in
- Date: 2026-12-08

**Preconditions**:
- Cart contains 1 `Pliers`

**Steps**:
1. Open the cart.
2. Click the `X` to remove the product.
3. Refresh the page.

**Expected**:
- After step 2, the product disappears from the cart
- After step 3, the cart is still empty

**Actual**:
- After step 2, nothing happens and the product stays in the cart
- After step 3, the product is still in the cart

**Frequency**: 5 out of 5 attempts

**Impact**: Customers can't remove a product they don't want, so they may abandon the whole order. I found no workaround.

**Notes**:
- Setting the quantity to `0` or leaving it `empty` doesn't remove the product either. It stays in the cart after a refresh, after leaving the cart, and after adding another product.
- A separate bug: after setting the quantity to `0`, the cart icon disappears. From the homepage, the cart only opens through the direct link: https://with-bugs.practicesoftwaretesting.com/#/checkout
- A separate bug: adding the product shows `Oeps, something went wrong.`, but the product is still added.