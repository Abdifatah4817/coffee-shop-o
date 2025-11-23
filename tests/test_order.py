import pytest
from lib.customer import Customer
from lib.coffee import Coffee
from lib.order import Order

def test_order_validation():
    customer = Customer("Bob")
    coffee = Coffee("Mocha")
    order = Order(customer, coffee, 6.5)
    assert order.customer is customer
    assert order.coffee is coffee
    assert order.price == 6.5
