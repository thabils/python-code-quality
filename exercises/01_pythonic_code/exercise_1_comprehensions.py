"""
Exercise 1: List Comprehensions and Generator Expressions

Task: Refactor the following functions to use Pythonic list comprehensions
or generator expressions instead of traditional loops.

Difficulty: Beginner to Intermediate
"""

# ============================================================================
# Exercise 1.1: Basic List Comprehension
# ============================================================================

def get_squares_not_pythonic(numbers):
    """
    Given a list of numbers, return a list of their squares.
    This is the non-Pythonic version using a loop.
    """
    squares = []
    for num in numbers:
        squares.append(num ** 2)
    return squares


def get_squares(numbers):
    """
    TODO: Refactor the above function using a list comprehension.

    Example:
        get_squares([1, 2, 3, 4]) -> [1, 4, 9, 16]
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 1.2: List Comprehension with Filtering
# ============================================================================

def get_even_numbers_not_pythonic(numbers):
    """
    Given a list of numbers, return only the even numbers.
    This is the non-Pythonic version.
    """
    evens = []
    for num in numbers:
        if num % 2 == 0:
            evens.append(num)
    return evens


def get_even_numbers(numbers):
    """
    TODO: Refactor using a list comprehension with filtering.

    Example:
        get_even_numbers([1, 2, 3, 4, 5, 6]) -> [2, 4, 6]
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 1.3: Nested List Comprehension
# ============================================================================

def flatten_matrix_not_pythonic(matrix):
    """
    Given a 2D matrix, return a flattened list.
    This is the non-Pythonic version.
    """
    flattened = []
    for row in matrix:
        for item in row:
            flattened.append(item)
    return flattened


def flatten_matrix(matrix):
    """
    TODO: Refactor using a nested list comprehension.

    Example:
        flatten_matrix([[1, 2], [3, 4], [5, 6]]) -> [1, 2, 3, 4, 5, 6]

    Hint: The syntax is [item for row in matrix for item in row]
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 1.4: Dictionary Comprehension
# ============================================================================

def create_word_length_dict_not_pythonic(words):
    """
    Given a list of words, create a dictionary mapping each word to its length.
    This is the non-Pythonic version.
    """
    word_lengths = {}
    for word in words:
        word_lengths[word] = len(word)
    return word_lengths


def create_word_length_dict(words):
    """
    TODO: Refactor using a dictionary comprehension.

    Example:
        create_word_length_dict(['hi', 'hello', 'world'])
        -> {'hi': 2, 'hello': 5, 'world': 5}
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 1.5: Generator Expression for Memory Efficiency
# ============================================================================

def sum_of_squares_not_pythonic(n):
    """
    Calculate the sum of squares from 0 to n-1.
    This version creates a full list in memory (inefficient for large n).
    """
    squares = [x**2 for x in range(n)]
    return sum(squares)


def sum_of_squares(n):
    """
    TODO: Refactor using a generator expression instead of a list comprehension.

    Example:
        sum_of_squares(5) -> 0 + 1 + 4 + 9 + 16 = 30

    Hint: Use parentheses () instead of brackets []
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 1.6: Set Comprehension
# ============================================================================

def get_unique_lengths_not_pythonic(words):
    """
    Given a list of words, return a set of unique word lengths.
    This is the non-Pythonic version.
    """
    lengths = set()
    for word in words:
        lengths.add(len(word))
    return lengths


def get_unique_lengths(words):
    """
    TODO: Refactor using a set comprehension.

    Example:
        get_unique_lengths(['hi', 'hello', 'hey', 'world'])
        -> {2, 3, 5}
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 1.7: Advanced - Conditional Expression in Comprehension
# ============================================================================

def categorize_numbers_not_pythonic(numbers):
    """
    Categorize numbers as 'even' or 'odd'.
    This is the non-Pythonic version.
    """
    categories = []
    for num in numbers:
        if num % 2 == 0:
            categories.append('even')
        else:
            categories.append('odd')
    return categories


def categorize_numbers(numbers):
    """
    TODO: Refactor using a list comprehension with conditional expression.

    Example:
        categorize_numbers([1, 2, 3, 4]) -> ['odd', 'even', 'odd', 'even']

    Hint: Use the ternary operator: 'even' if num % 2 == 0 else 'odd'
    """
    pass  # Replace this with your solution


# ============================================================================
# Test your solutions
# ============================================================================

if __name__ == '__main__':
    print("Testing your solutions...")
    print("=" * 70)

    # Test 1.1
    print("\nTest 1.1: get_squares")
    try:
        result = get_squares([1, 2, 3, 4])
        expected = [1, 4, 9, 16]
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.2
    print("\nTest 1.2: get_even_numbers")
    try:
        result = get_even_numbers([1, 2, 3, 4, 5, 6])
        expected = [2, 4, 6]
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.3
    print("\nTest 1.3: flatten_matrix")
    try:
        result = flatten_matrix([[1, 2], [3, 4], [5, 6]])
        expected = [1, 2, 3, 4, 5, 6]
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.4
    print("\nTest 1.4: create_word_length_dict")
    try:
        result = create_word_length_dict(['hi', 'hello', 'world'])
        expected = {'hi': 2, 'hello': 5, 'world': 5}
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.5
    print("\nTest 1.5: sum_of_squares")
    try:
        result = sum_of_squares(5)
        expected = 30
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.6
    print("\nTest 1.6: get_unique_lengths")
    try:
        result = get_unique_lengths(['hi', 'hello', 'hey', 'world'])
        expected = {2, 3, 5}
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 1.7
    print("\nTest 1.7: categorize_numbers")
    try:
        result = categorize_numbers([1, 2, 3, 4])
        expected = ['odd', 'even', 'odd', 'even']
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    print("\n" + "=" * 70)
    print("Testing complete!")
