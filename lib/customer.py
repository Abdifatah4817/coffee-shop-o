from .coffee import Coffee


class Customer:
    all = []

    def __init__(self, name):
        self.name = name
        Customer.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Name must be a string.")
        if len(value.strip()) < 2:
            raise Exception("Name must be at least 2 characters.")
        self._name = value.strip()

    def orders(self):
        from lib.order import Order
        return [order for order in Order.all if order.customer is self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    def num_orders(self):
        return len(self.orders())

    def create_order(self, coffee, price):
        from lib.order import Order
        return Order(self, coffee, price)
