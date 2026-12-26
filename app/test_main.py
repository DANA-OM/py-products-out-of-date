import datetime
from unittest.mock import patch

import pytest

from app.main import Product, get_outdated_products


@pytest.mark.parametrize(
    "products,expected",
    [
        ([], []),
        (
            [Product("Milk", datetime.date(2022, 2, 1))],
            ["Milk"],
        ),
        (
            [Product("Milk", datetime.date(2022, 2, 2))],
            [],
        ),
        (
            [Product("Milk", datetime.date(2022, 2, 3))],
            [],
        ),
        (
            [
                Product("Milk", datetime.date(2022, 1, 31)),
                Product("Bread", datetime.date(2022, 2, 2)),
                Product("Eggs", datetime.date(2022, 2, 5)),
                Product("Cheese", datetime.date(2021, 12, 31)),
            ],
            ["Milk", "Cheese"],
        ),
    ],
)
def test_get_outdated_products(
    products: list, expected: list
) -> None:
    with patch("app.main.datetime") as mock_datetime:
        mock_datetime.date.today.return_value = datetime.date(
            2022, 2, 2
        )
        assert get_outdated_products(products) == expected
        mock_datetime.date.today.assert_called_once_with()
