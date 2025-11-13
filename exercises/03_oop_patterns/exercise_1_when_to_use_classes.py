"""
Exercise 1: When to Use Classes vs Functions

Task: Analyze the following code and determine whether a class is appropriate
or if a simple function would be better. Refactor accordingly.

Difficulty: Intermediate

Learning Objectives:
- Understand when classes add value vs when they're over-engineering
- Practice converting between functions and classes appropriately
"""

# ============================================================================
# Exercise 1.1: Over-engineered Class
# ============================================================================

class MathOperations:
    """
    This class only has static methods - it shouldn't be a class!

    TODO: Refactor this to use simple functions instead.
    """

    @staticmethod
    def add(a: float, b: float) -> float:
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        return a * b


# TODO: Write your solution here as simple functions
# def add(a: float, b: float) -> float:
#     ...


# ============================================================================
# Exercise 1.2: Should Be a Class
# ============================================================================

# Current implementation uses functions with shared state (bad!)
_shopping_cart_items = []
_shopping_cart_total = 0


def add_item_to_cart(item_name: str, price: float):
    """Add item to cart."""
    global _shopping_cart_items, _shopping_cart_total
    _shopping_cart_items.append({'name': item_name, 'price': price})
    _shopping_cart_total += price


def remove_item_from_cart(item_name: str):
    """Remove item from cart."""
    global _shopping_cart_items, _shopping_cart_total
    for item in _shopping_cart_items:
        if item['name'] == item_name:
            _shopping_cart_total -= item['price']
            _shopping_cart_items.remove(item)
            break


def get_cart_total():
    """Get total price of cart."""
    return _shopping_cart_total


def clear_cart():
    """Clear the cart."""
    global _shopping_cart_items, _shopping_cart_total
    _shopping_cart_items = []
    _shopping_cart_total = 0


"""
TODO: The above code uses global state and related functions.
This is a perfect candidate for a class! Refactor it.

Create a ShoppingCart class with:
- __init__ method
- add_item method
- remove_item method
- get_total method
- clear method
- Items stored as instance attributes

Example usage:
    cart = ShoppingCart()
    cart.add_item("Apple", 1.50)
    cart.add_item("Banana", 0.80)
    print(cart.get_total())  # 2.30
"""

# TODO: Write your ShoppingCart class here
# class ShoppingCart:
#     ...


# ============================================================================
# Exercise 1.3: Class with Only __init__ and One Method
# ============================================================================

class EmailSender:
    """
    This class only has __init__ and one method.
    It doesn't maintain state or have behavior across multiple methods.

    TODO: Refactor this to a simple function.
    """

    def __init__(self, recipient: str, subject: str, body: str):
        self.recipient = recipient
        self.subject = subject
        self.body = body

    def send(self):
        """Send the email."""
        return f"Sending email to {self.recipient}: {self.subject}"


# TODO: Write your solution as a simple function
# def send_email(recipient: str, subject: str, body: str) -> str:
#     ...


# ============================================================================
# Exercise 1.4: Should Be a Class with State
# ============================================================================

# Current: Functions without proper state management
def validate_password(password: str) -> bool:
    """Check if password meets requirements."""
    return (len(password) >= 8 and
            any(c.isupper() for c in password) and
            any(c.isdigit() for c in password))


def hash_password(password: str) -> str:
    """Hash a password."""
    return f"hashed_{password}"


def create_user(username: str, password: str) -> dict:
    """Create a user."""
    if not validate_password(password):
        raise ValueError("Password doesn't meet requirements")

    hashed = hash_password(password)
    return {
        'username': username,
        'password_hash': hashed,
        'is_active': True
    }


"""
TODO: The above functions work with related data (user data).
This would be better as a User class with validation.

Create a User class with:
- __init__ that validates password
- username and password_hash attributes
- is_active attribute (default True)
- A method to deactivate user
- Static method for password validation
- Private method for hashing

Example:
    user = User("alice", "SecurePass123")
    user.deactivate()
"""

# TODO: Write your User class here
# class User:
#     ...


# ============================================================================
# Exercise 1.5: Analysis Challenge
# ============================================================================

print("\n" + "=" * 70)
print("ANALYSIS CHALLENGE")
print("=" * 70)

print("""
For each scenario below, decide: Function or Class?

Scenario A: You need to calculate the area of a rectangle.

Scenario B: You need to manage a bank account with balance, deposits,
            withdrawals, and transaction history.

Scenario C: You need to format a date string in different formats.

Scenario D: You need to represent a temperature that can be converted
            between Celsius, Fahrenheit, and Kelvin.

Scenario E: You need to validate an email address format.

TODO: Write your answers here as comments:
# A: Function or Class? Why?
# B: Function or Class? Why?
# C: Function or Class? Why?
# D: Function or Class? Why?
# E: Function or Class? Why?
""")

# Your answers:
# A:
# B:
# C:
# D:
# E:


# ============================================================================
# Tests
# ============================================================================

if __name__ == '__main__':
    print("\n" + "=" * 70)
    print("TESTING YOUR SOLUTIONS")
    print("=" * 70)

    # Test 1.1
    print("\nTest 1.1: Math operations as functions")
    try:
        # Uncomment when you implement the functions
        # result = add(5, 3)
        # assert result == 8, f"Expected 8, got {result}"
        # print(f"  ✓ PASS: add(5, 3) = {result}")
        print("  TODO: Implement simple math functions")
    except Exception as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.2
    print("\nTest 1.2: ShoppingCart class")
    try:
        # Uncomment when you implement the class
        # cart = ShoppingCart()
        # cart.add_item("Apple", 1.50)
        # cart.add_item("Banana", 0.80)
        # total = cart.get_total()
        # assert abs(total - 2.30) < 0.01, f"Expected 2.30, got {total}"
        # print(f"  ✓ PASS: Cart total = ${total:.2f}")
        print("  TODO: Implement ShoppingCart class")
    except Exception as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.3
    print("\nTest 1.3: send_email function")
    try:
        # Uncomment when you implement the function
        # result = send_email("user@example.com", "Hello", "Hi there")
        # assert "user@example.com" in result
        # print(f"  ✓ PASS: {result}")
        print("  TODO: Implement send_email function")
    except Exception as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.4
    print("\nTest 1.4: User class")
    try:
        # Uncomment when you implement the class
        # user = User("alice", "SecurePass123")
        # assert user.username == "alice"
        # assert user.is_active == True
        # user.deactivate()
        # assert user.is_active == False
        # print(f"  ✓ PASS: User created and deactivated")
        print("  TODO: Implement User class")
    except Exception as e:
        print(f"  ✗ FAIL: {e}")

    print("\n" + "=" * 70)
    print("Guidelines for when to use classes:")
    print("=" * 70)
    print("""
Use a CLASS when:
  ✓ You need to maintain state across multiple methods
  ✓ You have data and behavior that belong together
  ✓ You need multiple instances with similar behavior
  ✓ You're modeling a real-world entity
  ✓ You need inheritance or polymorphism

Use a FUNCTION when:
  ✓ The operation is stateless
  ✓ You only need to transform input to output
  ✓ The logic is simple and standalone
  ✓ You don't need multiple instances
  ✓ It's a utility operation

AVOID classes with:
  ✗ Only static methods (use functions instead)
  ✗ Only __init__ and one method (use a function)
  ✗ No shared state between methods (use functions)
""")
