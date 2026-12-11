# Nool shipping fee calculator

Needs Python 3.11+. The tests also need pytest (`pip install pytest`).

    python make_data.py             # generate orders.csv
    python shipping.py orders.csv   # print the fee for each order
    python -m pytest                # run the tests
