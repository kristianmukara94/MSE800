import pytest

from shop import analyze_sales, calculate_total

def test_calculate_total():
    assert calculate_total(10, 3) == 30


def test_analyze_sales_calculates_least_month_total_and_average_prices():
    sales, least_sale, total_sales_k = analyze_sales([400, 425, 410, 475, 550, 650])

    assert least_sale["month"] == "Jan"
    assert total_sales_k == 582
    assert [month["average_price"] for month in sales] == [200] * 6


def test_analyze_sales_rejects_missing_months():
    with pytest.raises(ValueError, match="all six months"):
        analyze_sales([400, 425])
