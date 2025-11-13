"""
Exercise 1: Refactor Bad Names

Task: This file contains code with poor naming conventions. Your job is to
refactor all variable names, function names, and class names to follow
Python naming conventions and best practices.

Difficulty: Beginner to Intermediate

Instructions:
1. Identify all poorly named variables, functions, and classes
2. Rename them following PEP 8 and naming best practices
3. Make names descriptive and intention-revealing
4. Run the tests to verify your refactoring works correctly
"""

# ============================================================================
# Exercise 1.1: Refactor Variable Names
# ============================================================================

def calculate_salary():
    """
    TODO: Refactor all variable names in this function.

    Problems to fix:
    - Single letter variables (b, h, t, s)
    - Non-descriptive names
    - Abbreviations
    """
    b = 50000  # What is b?
    h = 40  # What is h?
    t = 0.25  # What is t?

    s = b + (h * 100) - (b * t)  # What does this calculate?
    return s


# ============================================================================
# Exercise 1.2: Refactor Function Names
# ============================================================================

def calc(x, y):
    """
    TODO: Rename this function and its parameters.

    Problems:
    - Abbreviated function name
    - Non-descriptive parameter names
    """
    return x * y * 0.1


def proc(usr):
    """
    TODO: Rename this function and parameter.

    Problems:
    - Abbreviated names
    - Unclear what "proc" means
    """
    return f"Processing user: {usr}"


# ============================================================================
# Exercise 1.3: Refactor Boolean Variable Names
# ============================================================================

def check_user_status():
    """
    TODO: Refactor boolean variable names to use proper prefixes.

    Problems:
    - Boolean variables don't use is_/has_/can_ prefixes
    - Unclear what these booleans represent
    """
    active = True  # Should be: is_active
    premium = False  # Should be: has_premium or has_premium_subscription
    access = True  # Should be: has_access or can_access

    return active, premium, access


# ============================================================================
# Exercise 1.4: Refactor Class Names
# ============================================================================

class user:  # TODO: Fix class name (should be PascalCase)
    """
    TODO: Fix class name and attribute names.

    Problems:
    - Class name not in PascalCase
    - Abbreviated attribute names
    """

    def __init__(self, n, e, a):  # TODO: Fix parameter names
        self.n = n  # TODO: Fix attribute name
        self.e = e  # TODO: Fix attribute name
        self.a = a  # TODO: Fix attribute name


class process_orders:  # TODO: Fix class name
    """
    TODO: Fix this class name.

    Problems:
    - Sounds like a function (verb phrase)
    - Not using PascalCase
    """

    def __init__(self):
        self.ord_list = []  # TODO: Fix attribute name


# ============================================================================
# Exercise 1.5: Refactor Collection Names
# ============================================================================

def get_data():
    """
    TODO: Refactor collection variable names.

    Problems:
    - Singular names for collections
    - Non-descriptive names
    - Unclear what type of collection
    """
    user = []  # Should be plural and descriptive
    order = {}  # Should indicate it's a mapping (e.g., order_by_id)
    data = set()  # Too generic

    return user, order, data


# ============================================================================
# Exercise 1.6: Refactor Constants
# ============================================================================

# TODO: Fix constant names (should be UPPERCASE_WITH_UNDERSCORES)
max_retries = 3
default_timeout = 30
api_url = "https://api.example.com"


def use_constants():
    """Function using the constants above."""
    return max_retries, default_timeout, api_url


# ============================================================================
# Exercise 1.7: Refactor Magic Numbers
# ============================================================================

def calculate_discount(price):
    """
    TODO: Replace magic numbers with named constants.

    Problems:
    - Magic number 0.1 (what does it represent?)
    - Magic number 100 (what threshold?)
    """
    if price > 100:
        return price * 0.1
    return 0


# ============================================================================
# Exercise 1.8: Refactor Complex Function
# ============================================================================

def proc_usr_ord(u, o, p):
    """
    TODO: Refactor this entire function with proper naming.

    Problems:
    - Everything! Function name, parameters, variables
    - Abbreviations everywhere
    - Unclear logic due to poor names
    """
    t = 0  # What is t?
    for i in o:  # What is i?
        t += i * p  # What calculation is this?

    if t > 50:
        d = t * 0.1  # What is d?
        t = t - d

    return f"User {u} total: ${t}"


# ============================================================================
# Exercise 1.9: Refactor Boolean Function Names
# ============================================================================

def check_valid(email):
    """
    TODO: Rename to follow boolean function conventions.

    Should be: is_valid_email() or validate_email()
    """
    return '@' in email and '.' in email


def check(age):
    """
    TODO: Rename to be descriptive.

    What does this check? Make it clear in the name.
    """
    return age >= 18


# ============================================================================
# Exercise 1.10: Refactor with Context
# ============================================================================

class BankAccount:
    """Bank account with poorly named methods and attributes."""

    def __init__(self, n, b):
        """
        TODO: Fix parameter names.
        """
        self.n = n  # TODO: Fix attribute name
        self.b = b  # TODO: Fix attribute name

    def do(self, x):
        """
        TODO: Fix method name and parameter.

        What does 'do' mean? What does 'x' represent?
        """
        self.b += x

    def check(self):
        """
        TODO: Fix method name.

        Check what? Make it clear.
        """
        return self.b >= 0


# ============================================================================
# Tests (Don't modify these - update your code to pass the tests)
# ============================================================================

if __name__ == '__main__':
    print("Testing your refactored code...")
    print("=" * 70)

    print("\nTest 1.1: calculate_salary")
    print("  Run this function and check if variable names are clear")
    try:
        result = calculate_salary()
        print(f"  Result: ${result}")
        print("  Manually verify variable names are descriptive")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.2: Function names")
    print("  Check if function names are descriptive")
    try:
        result1 = calc(100, 5)
        result2 = proc("Alice")
        print(f"  calc result: {result1}")
        print(f"  proc result: {result2}")
        print("  Manually verify function names are descriptive")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.3: Boolean names")
    try:
        active, premium, access = check_user_status()
        print(f"  active: {active}, premium: {premium}, access: {access}")
        print("  Manually verify boolean names use is_/has_/can_ prefixes")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.4: Class names")
    print("  Verify class names use PascalCase")
    try:
        u = user("Alice", "alice@example.com", 25)
        print(f"  User created: {u.n}")
        print("  Manually verify class and attribute names are correct")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.5: Collection names")
    try:
        user_data, order_data, generic_data = get_data()
        print(f"  Collections: {type(user_data)}, {type(order_data)}, {type(generic_data)}")
        print("  Manually verify collection names are plural and descriptive")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.6: Constants")
    try:
        r, t, u = use_constants()
        print(f"  Constants: {r}, {t}, {u}")
        print("  Manually verify constant names are UPPERCASE")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.7: Magic numbers")
    try:
        result = calculate_discount(150)
        print(f"  Discount: ${result}")
        print("  Manually verify magic numbers are replaced with constants")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.8: Complex function")
    try:
        result = proc_usr_ord("Alice", [10, 20, 30], 1.5)
        print(f"  Result: {result}")
        print("  Manually verify all names are descriptive")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.9: Boolean functions")
    try:
        result1 = check_valid("user@example.com")
        result2 = check(25)
        print(f"  check_valid: {result1}")
        print(f"  check: {result2}")
        print("  Manually verify function names are descriptive")
    except Exception as e:
        print(f"  Error: {e}")

    print("\nTest 1.10: Bank account")
    try:
        account = BankAccount("Alice", 100)
        account.do(50)
        is_positive = account.check()
        print(f"  Account: {account.n}, Balance: {account.b}")
        print(f"  Check: {is_positive}")
        print("  Manually verify all names are descriptive")
    except Exception as e:
        print(f"  Error: {e}")

    print("\n" + "=" * 70)
    print("Manual review complete!")
    print("\nChecklist for your refactoring:")
    print("  [ ] All variables have descriptive names")
    print("  [ ] No single-letter variables (except in narrow scope)")
    print("  [ ] Booleans use is_/has_/can_ prefixes")
    print("  [ ] Functions use verb phrases")
    print("  [ ] Classes use PascalCase nouns")
    print("  [ ] Collections have plural names")
    print("  [ ] Constants are UPPERCASE")
    print("  [ ] No magic numbers")
    print("  [ ] Names reveal intent")
