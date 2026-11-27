# Sales Analysis - Week 1-2 Practice
# Analysing six months of sales data for a NZ retail company

import pandas as pd

# create the dataset
data = {
    "Month": ["January", "February", "March", "April", "May", "June"],
    "Revenue": [80000, 85000, 82000, 95000, 110000, 130000],
    "Products Sold": [400, 420, 410, 450, 500, 550]
}

df = pd.DataFrame(data)
print(df)
print()


# ---------------- Part A ----------------

# 1. total revenue
total_revenue = df["Revenue"].sum()
print("Total revenue:", total_revenue)

# 2. average monthly revenue
average_revenue = df["Revenue"].mean()
print("Average monthly revenue:", average_revenue)

# 3. month with highest revenue
highest_month = df.loc[df["Revenue"].idxmax(), "Month"]
print("Highest revenue month:", highest_month)

# 4. month with lowest revenue
lowest_month = df.loc[df["Revenue"].idxmin(), "Month"]
print("Lowest revenue month:", lowest_month)

# 5. total products sold
total_products = df["Products Sold"].sum()
print("Total products sold:", total_products)

# 6. average revenue per product for each month
df["Revenue per Product"] = round(df["Revenue"] / df["Products Sold"], 2)
print("\nRevenue per product:")
print(df[["Month", "Revenue per Product"]])

# 7. percentage increase from January to June
jan = df["Revenue"][0]
jun = df["Revenue"][5]
percent_increase = (jun - jan) / jan * 100
print("\nIncrease from Jan to Jun:", percent_increase, "%")
print()


# ---------------- Part B ----------------

# monthly change in revenue
df["Change"] = df["Revenue"].diff()
print(df[["Month", "Revenue", "Change"]])
print()

# 1. did revenue increase every month?
# No - March went down compared to February

# 2. month with a decline
decline = df[df["Change"] < 0]
print("Month with a decline:", list(decline["Month"]))

# 3. change between February and March
feb = df["Revenue"][1]
mar = df["Revenue"][2]
change = mar - feb
change_percent = round(change / feb * 100, 2)
print("Feb to Mar change: $", change, "(", change_percent, "% )")

# 4. did products sold increase from Jan to Jun?
print("Products sold Jan:", df["Products Sold"][0], " Jun:", df["Products Sold"][5])
# Yes - went up from 400 to 550

# 5. did revenue per product increase from Jan to Jun?
print("Revenue per product Jan:", df["Revenue per Product"][0], " Jun:", df["Revenue per Product"][5])
# Yes - went up from $200 to $236.36


# ---------------- Part C ----------------

# Key findings:
# 1. Revenue grew a lot over the six months, from $80,000 in January
#    to $130,000 in June (62.5% increase). Total revenue was $582,000.
# 2. Revenue dropped slightly in March ($3,000 less than February) but
#    after that it went up every month, with the biggest jump in June.
# 3. The company sold more products (400 to 550) and also earned more
#    per product ($200 to about $236).

# Is growth from more sales or higher revenue per product?
# Both. Products sold went up by 37.5% and revenue per product went up
# by about 18%. More sales volume was the bigger reason, but customers
# also spent more per item in the later months.

# Recommendations:
# 1. Look at what worked well in May and June (products, promotions etc.)
#    and keep doing more of it, like promoting higher priced products.
# 2. Find out why sales were low in March and plan promotions or
#    marketing for the slower months early in the year.
