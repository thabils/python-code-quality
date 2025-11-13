"""
SOLUTION: Exercise 1 - List Comprehensions and Generator Expressions

This file contains the solutions for the comprehensions exercise.
Compare your solutions with these to learn from any differences.
"""

# ============================================================================
# Solution 1.1: Basic List Comprehension
# ============================================================================

def get_squares(numbers):
    """Return a list of squared numbers using list comprehension."""
    return [num ** 2 for num in numbers]


# ============================================================================
# Solution 1.2: List Comprehension with Filtering
# ============================================================================

def get_even_numbers(numbers):
    """Return only even numbers using list comprehension with filter."""
    return [num for num in numbers if num % 2 == 0]


# ============================================================================
# Solution 1.3: Nested List Comprehension
# ============================================================================

def flatten_matrix(matrix):
    """Flatten a 2D matrix using nested list comprehension."""
    return [item for row in matrix for item in row]


# ============================================================================
# Solution 1.4: Dictionary Comprehension
# ============================================================================

def create_word_length_dict(words):
    """Create a dictionary mapping words to their lengths."""
    return {word: len(word) for word in words}


# ============================================================================
# Solution 1.5: Generator Expression for Memory Efficiency
# ============================================================================

def sum_of_squares(n):
    """Calculate sum of squares using a generator expression."""
    return sum(x**2 for x in range(n))


# ============================================================================
# Solution 1.6: Set Comprehension
# ============================================================================

def get_unique_lengths(words):
    """Get unique word lengths using set comprehension."""
    return {len(word) for word in words}


# ============================================================================
# Solution 1.7: Conditional Expression in Comprehension
# ============================================================================

def categorize_numbers(numbers):
    """Categorize numbers as 'even' or 'odd' using comprehension."""
    return ['even' if num % 2 == 0 else 'odd' for num in numbers]


# ============================================================================
# Test the solutions
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("SOLUTION TESTS")
    print("=" * 70)

    # Test 1.1
    print("\n1.1: get_squares([1, 2, 3, 4])")
    result = get_squares([1, 2, 3, 4])
    print(f"  Result: {result}")
    print(f"  Expected: [1, 4, 9, 16]")
    print(f"  ✓ PASS" if result == [1, 4, 9, 16] else "  ✗ FAIL")

    # Test 1.2
    print("\n1.2: get_even_numbers([1, 2, 3, 4, 5, 6])")
    result = get_even_numbers([1, 2, 3, 4, 5, 6])
    print(f"  Result: {result}")
    print(f"  Expected: [2, 4, 6]")
    print(f"  ✓ PASS" if result == [2, 4, 6] else "  ✗ FAIL")

    # Test 1.3
    print("\n1.3: flatten_matrix([[1, 2], [3, 4], [5, 6]])")
    result = flatten_matrix([[1, 2], [3, 4], [5, 6]])
    print(f"  Result: {result}")
    print(f"  Expected: [1, 2, 3, 4, 5, 6]")
    print(f"  ✓ PASS" if result == [1, 2, 3, 4, 5, 6] else "  ✗ FAIL")

    # Test 1.4
    print("\n1.4: create_word_length_dict(['hi', 'hello', 'world'])")
    result = create_word_length_dict(['hi', 'hello', 'world'])
    print(f"  Result: {result}")
    print(f"  Expected: {{'hi': 2, 'hello': 5, 'world': 5}}")
    expected = {'hi': 2, 'hello': 5, 'world': 5}
    print(f"  ✓ PASS" if result == expected else "  ✗ FAIL")

    # Test 1.5
    print("\n1.5: sum_of_squares(5)")
    result = sum_of_squares(5)
    print(f"  Result: {result}")
    print(f"  Expected: 30 (0 + 1 + 4 + 9 + 16)")
    print(f"  ✓ PASS" if result == 30 else "  ✗ FAIL")

    # Test 1.6
    print("\n1.6: get_unique_lengths(['hi', 'hello', 'hey', 'world'])")
    result = get_unique_lengths(['hi', 'hello', 'hey', 'world'])
    print(f"  Result: {result}")
    print(f"  Expected: {{2, 3, 5}}")
    print(f"  ✓ PASS" if result == {2, 3, 5} else "  ✗ FAIL")

    # Test 1.7
    print("\n1.7: categorize_numbers([1, 2, 3, 4])")
    result = categorize_numbers([1, 2, 3, 4])
    print(f"  Result: {result}")
    print(f"  Expected: ['odd', 'even', 'odd', 'even']")
    expected = ['odd', 'even', 'odd', 'even']
    print(f"  ✓ PASS" if result == expected else "  ✗ FAIL")

    print("\n" + "=" * 70)
    print("KEY LEARNING POINTS")
    print("=" * 70)
    print("""
1. List Comprehensions:
   - Syntax: [expression for item in iterable]
   - With filter: [expression for item in iterable if condition]
   - More readable and faster than loops

2. Generator Expressions:
   - Syntax: (expression for item in iterable)
   - Use parentheses instead of brackets
   - Memory efficient for large datasets

3. Dictionary Comprehensions:
   - Syntax: {key: value for item in iterable}
   - Great for transforming dictionaries

4. Set Comprehensions:
   - Syntax: {expression for item in iterable}
   - Automatically handles uniqueness

5. Conditional Expressions:
   - Syntax: true_value if condition else false_value
   - Can be used inside comprehensions

6. Nested Comprehensions:
   - Read from left to right
   - [item for row in matrix for item in row]
   - Be careful not to make them too complex!
""")
