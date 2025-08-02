def good_function():
    import requests
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "API call failed"}

def bad_function_missing_status_check():
    import requests
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    return response.json()  # No error handling

def bad_function_wrong_method():
    import requests
    response = requests.post("https://jsonplaceholder.typicode.com/posts")
    return response.json()  # Should be GET
