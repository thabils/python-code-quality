"""
Exercise 2: Pythonic Iteration Patterns

Task: Refactor these functions to use Pythonic iteration patterns like
enumerate, zip, and dict methods.

Difficulty: Beginner to Intermediate
"""

# ============================================================================
# Exercise 2.1: Using enumerate() Instead of range(len())
# ============================================================================

def print_with_index_not_pythonic(items):
    """
    Print items with their indices.
    This is the non-Pythonic version.
    """
    for i in range(len(items)):
        print(f"{i}: {items[i]}")


def print_with_index(items):
    """
    TODO: Refactor using enumerate().

    Example:
        print_with_index(['apple', 'banana', 'cherry'])
        Output:
            0: apple
            1: banana
            2: cherry

    Hint: for index, item in enumerate(items):
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.2: Using enumerate() with Custom Start
# ============================================================================

def number_lines_not_pythonic(lines):
    """
    Return lines with line numbers starting from 1.
    This is the non-Pythonic version.
    """
    numbered = []
    for i in range(len(lines)):
        numbered.append(f"{i + 1}. {lines[i]}")
    return numbered


def number_lines(lines):
    """
    TODO: Refactor using enumerate() with start parameter.

    Example:
        number_lines(['First', 'Second', 'Third'])
        -> ['1. First', '2. Second', '3. Third']

    Hint: enumerate(lines, start=1)
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.3: Using zip() for Parallel Iteration
# ============================================================================

def combine_lists_not_pythonic(names, ages, cities):
    """
    Combine three lists into a list of tuples.
    This is the non-Pythonic version.
    """
    combined = []
    for i in range(len(names)):
        combined.append((names[i], ages[i], cities[i]))
    return combined


def combine_lists(names, ages, cities):
    """
    TODO: Refactor using zip().

    Example:
        combine_lists(['Alice', 'Bob'], [25, 30], ['NYC', 'LA'])
        -> [('Alice', 25, 'NYC'), ('Bob', 30, 'LA')]

    Hint: Use zip(names, ages, cities)
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.4: Dictionary Iteration
# ============================================================================

def print_dict_not_pythonic(data):
    """
    Print dictionary key-value pairs.
    This is the non-Pythonic version.
    """
    for key in data.keys():  # .keys() is redundant
        print(f"{key}: {data[key]}")


def print_dict(data):
    """
    TODO: Refactor using .items() method.

    Example:
        print_dict({'name': 'Alice', 'age': 25})
        Output:
            name: Alice
            age: 25

    Hint: for key, value in data.items():
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.5: Unpacking in Loops
# ============================================================================

def process_coordinates_not_pythonic(points):
    """
    Process a list of coordinate tuples.
    This is the non-Pythonic version.
    """
    results = []
    for point in points:
        x = point[0]
        y = point[1]
        results.append(x + y)
    return results


def process_coordinates(points):
    """
    TODO: Refactor using tuple unpacking in the loop.

    Example:
        process_coordinates([(1, 2), (3, 4), (5, 6)])
        -> [3, 7, 11]

    Hint: for x, y in points:
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.6: Using any() for Existence Checks
# ============================================================================

def has_negative_not_pythonic(numbers):
    """
    Check if list contains any negative numbers.
    This is the non-Pythonic version.
    """
    for num in numbers:
        if num < 0:
            return True
    return False


def has_negative(numbers):
    """
    TODO: Refactor using any().

    Example:
        has_negative([1, 2, -3, 4]) -> True
        has_negative([1, 2, 3, 4]) -> False

    Hint: any(num < 0 for num in numbers)
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.7: Using all() for Universal Checks
# ============================================================================

def all_positive_not_pythonic(numbers):
    """
    Check if all numbers are positive.
    This is the non-Pythonic version.
    """
    for num in numbers:
        if num <= 0:
            return False
    return True


def all_positive(numbers):
    """
    TODO: Refactor using all().

    Example:
        all_positive([1, 2, 3, 4]) -> True
        all_positive([1, 2, -3, 4]) -> False

    Hint: all(num > 0 for num in numbers)
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.8: Loop else Clause
# ============================================================================

def find_item_not_pythonic(items, target):
    """
    Find an item in list, return its index or -1.
    This is the non-Pythonic version.
    """
    found = False
    result = -1
    for i, item in enumerate(items):
        if item == target:
            result = i
            found = True
            break

    if not found:
        return -1
    return result


def find_item(items, target):
    """
    TODO: Refactor using for-else clause.

    Example:
        find_item(['a', 'b', 'c'], 'b') -> 1
        find_item(['a', 'b', 'c'], 'd') -> -1

    Hint: The else clause after a for loop runs if break was NOT called
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 2.9: Chaining zip with enumerate
# ============================================================================

def combine_with_index_not_pythonic(list1, list2):
    """
    Combine two lists with indices.
    This is the non-Pythonic version.
    """
    result = []
    for i in range(len(list1)):
        result.append((i, list1[i], list2[i]))
    return result


def combine_with_index(list1, list2):
    """
    TODO: Refactor using enumerate() and zip().

    Example:
        combine_with_index(['a', 'b'], [1, 2])
        -> [(0, 'a', 1), (1, 'b', 2)]

    Hint: enumerate(zip(list1, list2))
    """
    pass  # Replace this with your solution


# ============================================================================
# Test your solutions
# ============================================================================

if __name__ == '__main__':
    print("Testing your solutions...")
    print("=" * 70)

    # Test 2.1
    print("\nTest 2.1: print_with_index")
    print("  Expected output:")
    print("    0: apple")
    print("    1: banana")
    print("    2: cherry")
    print("  Your output:")
    try:
        print_with_index(['apple', 'banana', 'cherry'])
        print("  (Manually verify the output above)")
    except Exception as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.2
    print("\nTest 2.2: number_lines")
    try:
        result = number_lines(['First', 'Second', 'Third'])
        expected = ['1. First', '2. Second', '3. Third']
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.3
    print("\nTest 2.3: combine_lists")
    try:
        result = combine_lists(['Alice', 'Bob'], [25, 30], ['NYC', 'LA'])
        expected = [('Alice', 25, 'NYC'), ('Bob', 30, 'LA')]
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.4
    print("\nTest 2.4: print_dict")
    print("  Expected output:")
    print("    name: Alice")
    print("    age: 25")
    print("  Your output:")
    try:
        print_dict({'name': 'Alice', 'age': 25})
        print("  (Manually verify the output above)")
    except Exception as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.5
    print("\nTest 2.5: process_coordinates")
    try:
        result = process_coordinates([(1, 2), (3, 4), (5, 6)])
        expected = [3, 7, 11]
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.6
    print("\nTest 2.6: has_negative")
    try:
        result1 = has_negative([1, 2, -3, 4])
        result2 = has_negative([1, 2, 3, 4])
        assert result1 == True, f"Expected True, got {result1}"
        assert result2 == False, f"Expected False, got {result2}"
        print(f"  ✓ PASS: has_negative([1, 2, -3, 4]) = {result1}")
        print(f"  ✓ PASS: has_negative([1, 2, 3, 4]) = {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.7
    print("\nTest 2.7: all_positive")
    try:
        result1 = all_positive([1, 2, 3, 4])
        result2 = all_positive([1, 2, -3, 4])
        assert result1 == True, f"Expected True, got {result1}"
        assert result2 == False, f"Expected False, got {result2}"
        print(f"  ✓ PASS: all_positive([1, 2, 3, 4]) = {result1}")
        print(f"  ✓ PASS: all_positive([1, 2, -3, 4]) = {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.8
    print("\nTest 2.8: find_item")
    try:
        result1 = find_item(['a', 'b', 'c'], 'b')
        result2 = find_item(['a', 'b', 'c'], 'd')
        assert result1 == 1, f"Expected 1, got {result1}"
        assert result2 == -1, f"Expected -1, got {result2}"
        print(f"  ✓ PASS: find_item(['a', 'b', 'c'], 'b') = {result1}")
        print(f"  ✓ PASS: find_item(['a', 'b', 'c'], 'd') = {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 2.9
    print("\nTest 2.9: combine_with_index")
    try:
        result = combine_with_index(['a', 'b'], [1, 2])
        expected = [(0, 'a', 1), (1, 'b', 2)]
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    print("\n" + "=" * 70)
    print("Testing complete!")
