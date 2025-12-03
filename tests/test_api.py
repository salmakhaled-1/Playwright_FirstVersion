def test_api(playwright):
    request= playwright.request.new_context()
    response = request.get("https://jsonplaceholder.typicode.com/posts/1")
    
    assert response.status == 200
    json_response = response.json()
    assert json_response["id"] == 1
    
    
    request.despose()
    print("API test completed successfully.")
    