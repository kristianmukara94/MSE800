MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
SALES_K = [80, 85, 82, 95, 110, 130]


def calculate_total(price, quantity):
    return price * quantity


def analyze_sales(products_sold):
    if len(products_sold) != len(MONTHS):
        raise ValueError("Provide product counts for all six months.")
    if any(not isinstance(count, int) or count <= 0 for count in products_sold):
        raise ValueError("Product counts must be positive integers.")

    sales = [
        {
            "month": month,
            "sales_k": sales_k,
            "products_sold": count,
            "average_price": sales_k * 1000 / count,
        }
        for month, sales_k, count in zip(MONTHS, SALES_K, products_sold)
    ]
    least_sale = min(sales, key=lambda month: month["sales_k"])
    total_sales_k = sum(month["sales_k"] for month in sales)
    return sales, least_sale, total_sales_k


def main():
    products_sold = []
    for month in MONTHS:
        while True:
            try:
                count = int(input(f"Number of products sold in {month}: "))
            except ValueError:
                print("Enter a whole number greater than zero.")
                continue
            if count <= 0:
                print("Enter a whole number greater than zero.")
                continue
            products_sold.append(count)
            break

    sales, least_sale, total_sales_k = analyze_sales(products_sold)
    print(
        f"\nMonth with least sales: {least_sale['month']} "
        f"(${least_sale['sales_k'] * 1000:,.0f})"
    )
    print(f"Total sales for six months: ${total_sales_k * 1000:,.0f}")
    print("Average sale price per product:")
    for month in sales:
        print(f"{month['month']}: ${month['average_price']:,.2f}")


if __name__ == "__main__":
    main()
