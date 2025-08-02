import inspect

def get_source(func):
    return inspect.getsource(func)

def check_rest_method(code: str):
    if "requests.get" in code:
        return "GET"
    elif "requests.post" in code:
        return "POST"
    elif "requests.put" in code:
        return "PUT"
    elif "requests.delete" in code:
        return "DELETE"
    return "UNKNOWN"

def contains_status_check(code: str):
    return "status_code" in code and "if" in code
