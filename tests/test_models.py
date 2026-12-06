from models.user import User
from models.product import Product
 
def test_user_creation():
    u = User(1, "Ahmed", "a@x.com")
    assert u.id == 1
    assert u.name == "Ahmed"
    assert u.email == "a@x.com"

def test_product_creation():
    p = Product(1, "Laptop", 1000.0)
    assert p.id == 1
    assert p.name == "Laptop"
    assert p.price == 1000.0