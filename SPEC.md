# Nool shipping fee calculator

## What it does
Returns the shipping fee in EGP for a parcel, and prints the fee for every order in a CSV file.

## Interface
- Function: `shipping_fee(governorate: str, weight_kg: Decimal, order_total: Decimal) -> Decimal` in `shipping.py`
- Errors: raises `ShippingError`; its `code` attribute holds the error code
- Command: `python shipping.py orders.csv`
- Input columns: `order_id, customer, governorate, weight_kg, order_total` (UTF-8, with or without BOM)
- Output: one line per order, `order_id: 60.00 EGP` or `order_id: ERROR <code>`

## Rules
- Zone 1, 50 EGP: Cairo, Giza
- Zone 2, 65 EGP: Alexandria, Qalyubia, Sharqia, Gharbia, Dakahlia, Beheira, Monufia
- Zone 3, 85 EGP: Aswan, Luxor, Qena, Sohag, Assiut, Minya, Red Sea, Matrouh
- Names ignore case and surrounding spaces
- The base fee covers up to 2 kg; each extra kg or part of a kg adds 10 EGP
- Shipping is free when the order total is 1500.00 EGP or more

## Errors and edge cases
- Unknown governorate: `UNKNOWN_GOVERNORATE`
- Weight 0 or below: `INVALID_WEIGHT`
- Weight or total that is not a finite number: `INVALID_NUMBER`
- Errors apply even when the total qualifies for free shipping
- A bad row does not stop the run; the command exits with code 1 at the end

## Checks (governorate, kg, total -> result)
1. Giza, 2.01, 300.00 -> 60.00
2. Cairo, 2.0, 300.00 -> 50.00
3. Alexandria, 3.01, 300.00 -> 85.00
4. Aswan, 5, 1499.99 -> 115.00
5. Aswan, 5, 1500.00 -> 0.00
6. "  gIzA ", 1, 100.00 -> 50.00
7. Paris, 1, 100.00 -> UNKNOWN_GOVERNORATE
8. Cairo, 0, 100.00 -> INVALID_WEIGHT
9. Cairo, 0, 2000.00 -> INVALID_WEIGHT
