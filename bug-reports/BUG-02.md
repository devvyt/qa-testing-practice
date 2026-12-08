## `BUG-02`: [Product list] All sorting options show products in reverse order

**Environment**:
- URL: https://with-bugs.practicesoftwaretesting.com/#/
- Browser: Mozilla Firefox 161.0 (64-bit)
- OS: macOS Tahoe 26.6.2
- Account: Not signed in
- Date: 2026-12-08

**Preconditions**: None

**Steps**:
1. Open the homepage.
2. Select each sorting option from the table below and check the first product.

**Expected and actual**:

| Sorting option | Expected first product | Actual first product |
|---|---|---|
| `Name (A - Z)` | First alphabetically | Wood Saw |
| `Name (Z - A)` | Last alphabetically | Adjustable Wrench |
| `Price (High - Low)` | Most expensive | Phillips Screwdriver, $4.92 |
| `Price (Low - High)` | Cheapest | Cordless Drill 20V, $125.23 |
| `CO₂ Rating (Best First)` | Best rating | Random Orbit Sander, rated E |
| `CO₂ Rating (Worst First)` | Worst rating | Wood Saw, rated B |

**Frequency**: 5 out of 5 attempts

**Impact**: Customers looking for the cheapest products see the most expensive ones first, and those looking for the best CO₂ rating see the worst-rated ones. They can still get the right order by choosing the opposite option.

**Notes**:
- Selecting `Price (Low - High)` sends a GET request with `sort=price,desc`. It should be `sort=price,asc`: https://api-with-bugs.practicesoftwaretesting.com/products?sort=price,desc&between=price,1&page=0.
- The other options also send the opposite direction.
- The sort menu is labelled "Sorth" instead of "Sort".