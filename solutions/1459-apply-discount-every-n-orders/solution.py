class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.multiplier=(100-discount)/100
        self.catalog=dict(zip(products,prices))
        self.cust_count=0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cust_count+=1
        total=sum(self.catalog[prod]*qty for prod,qty in zip(product,amount))
        if self.cust_count%self.n==0:
            return total * self.multiplier
        return float(total)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
