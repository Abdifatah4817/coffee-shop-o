class Coffee:
    all = []

    def __init__(self, name):
        self.name = name
        Coffee.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Coffee name must be a string.")
        if len(value.strip()) < 3:
            raise Exception("Coffee name must be at least 3 characters.")
        self._name = value.strip()

    def orders(self):
        from lib.order import Order
        return [order for order in Order.all if order.coffee is self]

    def customers(self):
        return list({order.customer for order in self.orders()})

    def average_price(self):
        orders_list = self.orders()
        if not orders_list:
            return 0
        return sum(order.price for order in orders_list) / len(orders_list)

    def most_aficionado(self):
        orders_list = self.orders()
        if not orders_list:
            return None
        spending = {}
        for order in orders_list:
            spending[order.customer] = spending.get(order.customer, 0) + order.price
        return max(spending, key=spending.get)
