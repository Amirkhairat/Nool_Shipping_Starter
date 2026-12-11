from decimal import Decimal

from shipping import shipping_fee


def test_check_1_part_of_a_kg_rounds_up():
    assert shipping_fee("Giza", Decimal("2.01"), Decimal("300.00")) == Decimal("60.00")


# Write checks 2-9 from SPEC.md yourself, before generating shipping.py.
