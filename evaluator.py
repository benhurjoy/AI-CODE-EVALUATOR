import importlib
from ai_functions import good_function, bad_function_missing_status_check, bad_function_wrong_method
from utils import get_source, check_rest_method, contains_status_check

def evaluate_function(func):
    print("="*60)
    print(f"🧪 Evaluating: {func.__name__}")
    print("-"*60)

    code = get_source(func)
    print("📄 Source Code:\n")
    print(code)

    # Check REST method
    method = check_rest_method(code)
    print(f"\n🔍 REST Method Detected: {method}")

    # Check if status_code is verified
    if contains_status_check(code):
        print(" Has status_code check (Good Practice)")
    else:
        print(" Missing status_code validation (Can lead to crashes)")

    # Try running the function
    print("\n▶️ Executing function...")
    try:
        output = func()
        print("Executed without exception.")
        if isinstance(output, list):
            print(" Output is a list (as expected for GET)")
        elif isinstance(output, dict) and "error" in output:
            print("Output contains error key:", output["error"])
        else:
            print(" Unexpected Output Format:", output)
    except Exception as e:
        print(" Runtime Error:", str(e))

    print("="*60 + "\n")

if __name__ == "__main__":
    evaluate_function(good_function)
    evaluate_function(bad_function_missing_status_check)
    evaluate_function(bad_function_wrong_method)
