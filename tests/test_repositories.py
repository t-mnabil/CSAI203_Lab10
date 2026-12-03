from unittest.mock import patch
from repositories.user_repository import UserRepository
from repositories.product_repository import ProductRepository
 
@patch("core.file_singleton.FileManager.read_csv")
def test_get_all_users_csv(mock_read):
    mock_read.return_value = [
        {"id": "1", "name": "Sara", "email": "s@s.com"}
    ]
    repo = UserRepository()
    users = repo.get_all()
    assert users[0].name == "Sara"

@patch("core.file_singleton.FileManager.read_csv")
def test_get_all_products_csv(mock_read):
    mock_read.return_value = [
        {"id": "1", "name": "Laptop", "price": "1000.0"}
    ]
    repo = ProductRepository()
    products = repo.get_all()
    assert products[0].name == "Laptop"


@patch("core.file_singleton.FileManager.read_csv")
def test_get_by_id_found(mock_read):
    mock_read.return_value = [
        {"id": "1", "name": "Sara", "email": "s@s.com"},
        {"id": "2", "name": "Omar", "email": "o@o.com"},
    ]
    user = UserRepository().get_by_id(2)
 
    assert user.name == "Omar"
    mock_read.assert_called_once()
