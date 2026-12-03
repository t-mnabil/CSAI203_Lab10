from unittest.mock import MagicMock, patch
 
@patch("controllers.user_controller.RepositoryFactory")
def test_user_not_found_returns_404(
        mock_factory, client):
    mock_repo = MagicMock()
    mock_repo.get_by_id.return_value = None
    mock_factory.get_repository.return_value = mock_repo
 
    response = client.get("/users/999")
 
    assert response.status_code == 404
    assert b"User not found" in response.data

@patch("controllers.product_controller.RepositoryFactory")
def test_product_not_found_returns_404(
        mock_factory, client):
    mock_repo = MagicMock()
    mock_repo.get_by_id.return_value = None
    mock_factory.get_repository.return_value = mock_repo
 
    response = client.get("/products/999")
 
    assert response.status_code == 404
    assert b"Product not found" in response.data

@patch("controllers.user_controller.RepositoryFactory")
def test_user_repository_exception_handled(
        mock_factory, client):
    mock_repo = MagicMock()
    mock_repo.get_all.side_effect = Exception(
        "Database failed")
    mock_factory.get_repository.return_value = mock_repo
 
    response = client.get("/users/")
 
    assert response.status_code == 500
    assert b"Internal Server Error" in response.data

@patch("controllers.product_controller.RepositoryFactory")
def test_product_repository_exception_handled(
        mock_factory, client):
    mock_repo = MagicMock()
    mock_repo.get_all.side_effect = Exception(
        "Database failed")
    mock_factory.get_repository.return_value = mock_repo
 
    response = client.get("/products/")
 
    assert response.status_code == 500
    assert b"Internal Server Error" in response.data

# def test_create_user_invalid_input(client):
#     response = client.post("/users/create", data={
#         "name": "",
#         "email": "test@test.com"
#     })
#     assert response.status_code == 400
#     assert b"Invalid name" in response.data

def test_unexpected_behavior_users(client):
    response = client.get(
        "/users/something-invalid")
    assert response.status_code in (400, 404)

def test_unexpected_behavior_products(client):
    response = client.get(
        "/products/something-invalid")
    assert response.status_code in (400, 404)

# def test_create_user_invalid_email(client):
#     response = client.post("/users/create", data={
#         "name": "Sara", "email": "sara.zewail"})
#     assert response.status_code == 400
#     assert b"Invalid email" in response.data
