import os
import tempfile
from core.file_singleton import FileManager
 
def test_integration_product_list_route(client):
    # Create a temporary CSV for the integration test
    fd, path = tempfile.mkstemp()
    os.close(fd)
    with open(path, 'w') as f:
        f.write("id,name,price\n")
        f.write("1,Laptop,1200\n")
    # Force FileManager to use this file
    fm = FileManager()
    fm.file_path = path
 
    response = client.get('/products/')
 
    assert response.status_code == 200
    assert b"Laptop" in response.data
    os.remove(path)

def test_integration_with_tmp_path(client, tmp_path):
    csv_file = tmp_path / "products.csv"
    csv_file.write_text(
        "id,name,price\n1,Laptop,1200\n")
    FileManager().file_path = str(csv_file)
 
    response = client.get("/products/1")
 
    assert response.status_code == 200
    assert b"Laptop" in response.data
