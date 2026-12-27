
def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.

    Example:
        price = 100
        discount_percent = 20
        expected result = 80
    """
    # BUG: This adds the discount instead of subtracting it.
    discount = price * (discount_percent / 100)
    return price + discount


def calculate_average(prices):
    """
    Calculate the average price of a list.
    """
    return sum(prices) / len(prices)
