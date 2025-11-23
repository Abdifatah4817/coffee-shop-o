import pytest
from lib.customer import Customer
from lib.coffee import Coffee
from lib.order import Order

def test_customer_create_order():
    customer = Customer("Alice")
    coffee = Coffee("Latte")
    order = customer.create_order(coffee, 5.0)
    assert order in customer.orders()
    assert order.coffee is coffee
