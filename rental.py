# rental.py
DISCOUNT_DAYS = 7
DISCOUNT_RATE = 0.10

def rental_fee(days, daily_rate):
    if days < 1:
        raise ValueError("Rental must be at least one day")
    fee = days * daily_rate
    if days >= DISCOUNT_DAYS:
        fee *= 1 - DISCOUNT_RATE
    return fee