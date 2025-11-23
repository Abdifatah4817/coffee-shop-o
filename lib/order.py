class Order:
    all = []

    def __init__(self, customer, coffee, price):
        # Local imports to avoid circular import issues
        from lib.customer import Customer
        from lib.coffee import Coffee

        # Validation
        if not isinstance(customer, Customer):
            raise Exception("Customer must be a Customer object.")
        if not isinstance(coffee, Coffee):
            raise Exception("Coffee must be a Coffee object.")
        if not isinstance(price, (int, float)):
            raise Exception("Price must be a number.")
        if price <= 0:
            raise Exception("Price must be greater than 0.")

        # Assign attributes
        self.customer = customer
        self.coffee = coffee
        self._price = price

        # Add to class-level list
        Order.all.append(self)

    @property
    def price(self):
        return self._price
