# QA practice: test cases, bug reports, and Playwright tests

The test cases and Playwright tests use [Toolshop](https://practicesoftwaretesting.com), a demo shop for QA testers. The bug reports are from its [version with bugs](https://with-bugs.practicesoftwaretesting.com).

| Folder | What's inside |
|---|---|
| [test-cases](test-cases) | [TC-01](test-cases/TC-01.md): Product in the cart shows correct name, quantity, and price<br>[TC-02](test-cases/TC-02.md): Changing quantity in the cart updates quantity and total price<br>[TC-03](test-cases/TC-03.md): A guest customer can complete an order<br>[TC-04](test-cases/TC-04.md): Checkout can't continue when the house number is empty<br>[TC-05](test-cases/TC-05.md): Negative quantity is corrected to 1 after pressing Enter |
| [bug-reports](bug-reports) | [BUG-01](bug-reports/BUG-01.md): Product stays in the cart after clicking remove<br>[BUG-02](bug-reports/BUG-02.md): All sorting options show products in reverse order |
| [tests](tests) | [test_cart.py](tests/test_cart.py): TC-02 in Playwright<br>[test_checkout.py](tests/test_checkout.py): TC-03 in Playwright<br>[conftest.py](tests/conftest.py): shared setup, adds 1 Pliers product to the cart |

I based the expected results on how the normal site version works and what makes sense for a customer.

## Test design techniques

All done by hand on the normal site version.

### Equivalence partitioning: guest email

EP helped me split the possible email values into groups.

| Group | Email | Result |
|---|---|---|
| Valid | `test@example.com` | Continues as guest |
| Invalid format | `test.example.com` | `Email format is invalid` |
| Empty | | `Email is required` |

### Boundary value analysis: cart quantity

You can order 1 to 99 of a product, so I tried the values around both limits.

| Quantity | Result |
|---|---|
| `0` | Changed to `1`, but the customer isn't told why |
| `1` | Accepted |
| `99` | Accepted |
| `100` | Changed to `99`, with a message about the limit |

### State transitions: guest checkout

Cart → Continue as guest → Billing address → Payment → Order confirmed

TC-03 goes through every step. TC-04 checks a move that shouldn't work: from Billing address to Payment without a house number.

### Decision table: 15% discount

The shop gives 15% off when the cart has both a regular and a rental product.

| Regular product | Rental product | Discount |
|---|---|---|
| Yes | Yes | Yes |
| Yes | No | No |
| No | Yes | No |
| No | No | No (empty cart) |

## Run the Playwright tests

Setup on macOS or Linux (Python 3.10 or newer):

```shell
git clone https://github.com/devvyt/qa-testing-practice.git
cd qa-testing-practice
python3 -m venv .venv
source .venv/bin/activate
pip install pytest-playwright
playwright install chromium firefox webkit
```

Run the tests:

```shell
pytest --headed --slowmo 1000
# Or headless at full speed:
pytest

# TC-03 in three browsers
pytest tests/test_checkout.py --browser chromium --browser firefox --browser webkit
```

TC-03 is worth testing in all three because each engine (Blink, Gecko, WebKit) may handle the form fields and dropdowns in the checkout differently. It passed in all three on macOS on 2026-12-08.
