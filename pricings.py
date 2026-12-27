def calculate_discount(price, discount_percent):
    discount = price * (discount_percent / 100)
    return price + discount  # Bug: should subtract


def calculate_average(prices):
    return sum(prices) / len(prices)  # Bug: empty list
