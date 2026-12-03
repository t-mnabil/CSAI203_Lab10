import pytest
from repositories.repository_factory import RepositoryFactory
from repositories.user_repository import UserRepository
from repositories.product_repository import ProductRepository
 
def test_factory_returns_user_repo():
    repo = RepositoryFactory.get_repository("user")
    assert isinstance(repo, UserRepository)

def test_factory_returns_product_repo():
    repo = RepositoryFactory.get_repository("product")
    assert isinstance(repo, ProductRepository)

def test_factory_invalid_type():
    with pytest.raises(ValueError):     # MUST raise ValueError
        RepositoryFactory.get_repository("unknown")
