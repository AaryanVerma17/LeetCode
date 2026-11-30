class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        random.n = n
        random.discount = discount
        random.customer_count = 0
        random.price_map = dict(zip(products, prices))
    def getBill(self, product: list[int], amount: list[int]) -> float:
        random.customer_count += 1
        total = 0.0
        for p, amt in zip(product, amount):
            total += random.price_map[p] * amt
        if random.customer_count % random.n == 0:
            total *= (100 - random.discount) / 100.0
            
        return total