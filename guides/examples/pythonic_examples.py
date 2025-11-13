"""
Pythonic Code Examples

This file demonstrates Pythonic patterns and best practices.
Study the comparisons between non-Pythonic and Pythonic approaches.
"""

from collections import Counter, defaultdict
from typing import List, Dict, Optional


# ============================================================================
# Example 1: List Comprehensions
# ============================================================================

def example_list_comprehensions():
    """Demonstrate Pythonic list transformations."""

    # NOT Pythonic
    squares_bad = []
    for i in range(10):
        squares_bad.append(i ** 2)

    # Pythonic
    squares_good = [i ** 2 for i in range(10)]

    # With filtering
    even_squares = [i ** 2 for i in range(10) if i % 2 == 0]

    # Nested comprehension (use sparingly - readability matters!)
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [num for row in matrix for num in row]

    print(f"Squares: {squares_good}")
    print(f"Even squares: {even_squares}")
    print(f"Flattened matrix: {flattened}")


# ============================================================================
# Example 2: Dictionary Operations
# ============================================================================

def example_dict_operations():
    """Demonstrate Pythonic dictionary usage."""

    data = {'name': 'Alice', 'age': 25, 'city': 'Sydney'}

    # NOT Pythonic
    if 'name' in data.keys():  # .keys() is redundant
        name_bad = data['name']

    # Pythonic
    name_good = data.get('name', 'Unknown')
    country = data.get('country', 'Australia')  # With default

    # Iterating over items
    print("\nUser Information:")
    for key, value in data.items():
        print(f"  {key}: {value}")

    # Dictionary comprehension
    uppercase_data = {key: value.upper() if isinstance(value, str) else value
                      for key, value in data.items()}
    print(f"\nUppercase data: {uppercase_data}")


# ============================================================================
# Example 3: Context Managers
# ============================================================================

def example_context_managers():
    """Demonstrate the with statement for resource management."""

    # Create a sample file
    with open('temp_example.txt', 'w') as f:
        f.write('Hello, Python!')

    # Read it back (file is automatically closed)
    with open('temp_example.txt', 'r') as f:
        content = f.read()
        print(f"\nFile content: {content}")

    # Multiple context managers (Python 3.1+)
    with open('temp_example.txt', 'r') as input_file, \
         open('temp_output.txt', 'w') as output_file:
        content = input_file.read()
        output_file.write(content.upper())


# ============================================================================
# Example 4: Enumerate and Zip
# ============================================================================

def example_enumerate_zip():
    """Demonstrate enumerate and zip for iteration."""

    fruits = ['apple', 'banana', 'cherry']

    # Using enumerate
    print("\nFruits with indices:")
    for index, fruit in enumerate(fruits, start=1):  # start parameter
        print(f"  {index}. {fruit}")

    # Using zip
    prices = [0.50, 0.30, 1.00]
    print("\nFruit prices:")
    for fruit, price in zip(fruits, prices):
        print(f"  {fruit}: ${price:.2f}")

    # Unzipping
    pairs = [('a', 1), ('b', 2), ('c', 3)]
    letters, numbers = zip(*pairs)
    print(f"\nLetters: {letters}, Numbers: {numbers}")


# ============================================================================
# Example 5: Generator Expressions
# ============================================================================

def example_generators():
    """Demonstrate memory-efficient generators."""

    # List comprehension - creates full list in memory
    squares_list = [x**2 for x in range(1000000)]

    # Generator expression - lazy evaluation
    squares_gen = (x**2 for x in range(1000000))

    # Generators are perfect for sum, any, all, etc.
    sum_of_squares = sum(x**2 for x in range(1000))
    has_large_number = any(x > 500 for x in range(1000))

    print(f"\nSum of squares: {sum_of_squares}")
    print(f"Has number > 500: {has_large_number}")


# ============================================================================
# Example 6: Unpacking and Multiple Assignment
# ============================================================================

def example_unpacking():
    """Demonstrate Pythonic unpacking patterns."""

    # Basic unpacking
    coordinates = (10, 20)
    x, y = coordinates

    # Extended unpacking
    numbers = [1, 2, 3, 4, 5]
    first, *middle, last = numbers
    print(f"\nFirst: {first}, Middle: {middle}, Last: {last}")

    # Swapping without temp variable
    a, b = 5, 10
    a, b = b, a
    print(f"After swap: a={a}, b={b}")

    # Function returning multiple values
    def get_user_info():
        return "Alice", 25, "Engineer"

    name, age, job = get_user_info()
    print(f"User: {name}, {age}, {job}")

    # Ignoring values
    name, _, job = get_user_info()  # Ignore age
    print(f"User: {name}, {job}")


# ============================================================================
# Example 7: EAFP vs LBYL
# ============================================================================

def example_eafp_vs_lbyl():
    """Demonstrate EAFP (Easier to Ask Forgiveness than Permission)."""

    data = {'name': 'Alice', 'age': 25}

    # LBYL - Look Before You Leap (NOT Pythonic)
    if 'email' in data:
        email_bad = data['email']
    else:
        email_bad = 'no-email@example.com'

    # EAFP - Pythonic approach
    try:
        email_good = data['email']
    except KeyError:
        email_good = 'no-email@example.com'

    # Best - use built-in methods
    email_best = data.get('email', 'no-email@example.com')

    print(f"\nEmail: {email_best}")


# ============================================================================
# Example 8: Collections Module
# ============================================================================

def example_collections():
    """Demonstrate useful collections module features."""

    # Counter for counting
    words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
    word_counts = Counter(words)
    print(f"\nWord counts: {word_counts}")
    print(f"Most common: {word_counts.most_common(2)}")

    # defaultdict to avoid key checks
    groups = defaultdict(list)
    data = [('fruit', 'apple'), ('veggie', 'carrot'), ('fruit', 'banana')]

    for category, item in data:
        groups[category].append(item)

    print(f"Groups: {dict(groups)}")


# ============================================================================
# Example 9: String Operations
# ============================================================================

def example_string_operations():
    """Demonstrate Pythonic string handling."""

    name = "Alice"
    age = 25
    city = "Sydney"

    # NOT Pythonic
    message_bad = "Hello, " + name + ". You are " + str(age) + " years old."

    # Pythonic - f-strings (Python 3.6+)
    message_good = f"Hello, {name}. You are {age} years old."

    # Multi-line f-strings
    message_multiline = (
        f"User Information:\n"
        f"  Name: {name}\n"
        f"  Age: {age}\n"
        f"  City: {city}"
    )

    # Joining strings (NOT using + in loops)
    words = ['Python', 'is', 'awesome']
    sentence = ' '.join(words)

    # Expressions in f-strings
    print(f"\n{name} will be {age + 5} in 5 years")
    print(f"Sentence: {sentence}")


# ============================================================================
# Example 10: Properties Instead of Getters/Setters
# ============================================================================

class BankAccount:
    """Demonstrate Pythonic properties."""

    def __init__(self, initial_balance: float = 0):
        self._balance = initial_balance

    @property
    def balance(self) -> float:
        """Get current balance."""
        return self._balance

    @balance.setter
    def balance(self, amount: float):
        """Set balance with validation."""
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount

    def deposit(self, amount: float):
        """Deposit money."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float):
        """Withdraw money."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount


def example_properties():
    """Demonstrate property usage."""

    account = BankAccount(100)

    # Property acts like an attribute
    print(f"\nInitial balance: ${account.balance:.2f}")

    account.deposit(50)
    print(f"After deposit: ${account.balance:.2f}")

    account.withdraw(30)
    print(f"After withdrawal: ${account.balance:.2f}")

    # Property setter with validation
    try:
        account.balance = -50  # This will raise an error
    except ValueError as e:
        print(f"Error: {e}")


# ============================================================================
# Example 11: Chaining Comparisons
# ============================================================================

def example_chained_comparisons():
    """Demonstrate Pythonic comparison chaining."""

    score = 75

    # NOT Pythonic
    if score >= 0 and score <= 100:
        print(f"\n{score} is a valid score")

    # Pythonic
    if 0 <= score <= 100:
        print(f"{score} is a valid score")

    # Works with different operators
    x, y, z = 1, 5, 10
    if x < y < z:
        print(f"{x} < {y} < {z}")


# ============================================================================
# Example 12: Argument Unpacking
# ============================================================================

def create_profile(name: str, age: int, city: str, country: str = "Australia"):
    """Create a user profile."""
    return {
        'name': name,
        'age': age,
        'city': city,
        'country': country
    }


def example_argument_unpacking():
    """Demonstrate argument unpacking."""

    # Using positional arguments
    user_data_list = ['Bob', 30, 'Melbourne']
    profile1 = create_profile(*user_data_list)

    # Using keyword arguments
    user_data_dict = {
        'name': 'Charlie',
        'age': 35,
        'city': 'Brisbane',
        'country': 'Australia'
    }
    profile2 = create_profile(**user_data_dict)

    print(f"\nProfile 1: {profile1}")
    print(f"Profile 2: {profile2}")


# ============================================================================
# Main execution
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("PYTHONIC CODE EXAMPLES")
    print("=" * 70)

    example_list_comprehensions()
    example_dict_operations()
    example_context_managers()
    example_enumerate_zip()
    example_generators()
    example_unpacking()
    example_eafp_vs_lbyl()
    example_collections()
    example_string_operations()
    example_properties()
    example_chained_comparisons()
    example_argument_unpacking()

    print("\n" + "=" * 70)
    print("All examples completed! Review the code to learn Pythonic patterns.")
    print("=" * 70)
