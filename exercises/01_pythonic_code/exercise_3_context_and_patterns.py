"""
Exercise 3: Context Managers, EAFP, and Python Patterns

Task: Refactor these functions to use Pythonic patterns like context managers,
EAFP principle, and built-in methods.

Difficulty: Intermediate
"""

import tempfile
import os

# ============================================================================
# Exercise 3.1: Using Context Managers for File Handling
# ============================================================================

def read_file_not_pythonic(filename):
    """
    Read contents of a file.
    This is the non-Pythonic version without context manager.
    """
    file = open(filename, 'r')
    try:
        content = file.read()
        return content
    finally:
        file.close()


def read_file(filename):
    """
    TODO: Refactor using a context manager (with statement).

    Example:
        read_file('data.txt') -> contents of file

    Hint: with open(filename, 'r') as f:
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.2: EAFP vs LBYL - Dictionary Access
# ============================================================================

def get_value_lbyl(dictionary, key, default='N/A'):
    """
    Get value from dictionary using LBYL (Look Before You Leap).
    This is NOT the Pythonic way.
    """
    if key in dictionary:
        return dictionary[key]
    else:
        return default


def get_value_eafp(dictionary, key, default='N/A'):
    """
    TODO: Refactor using EAFP (Easier to Ask for Forgiveness than Permission).

    Example:
        get_value_eafp({'a': 1}, 'a', 'N/A') -> 1
        get_value_eafp({'a': 1}, 'b', 'N/A') -> 'N/A'

    Hint: Use try/except KeyError
    OR even better: Use dictionary.get() method
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.3: Using defaultdict
# ============================================================================

def count_words_not_pythonic(words):
    """
    Count word occurrences using manual dictionary management.
    This is the non-Pythonic version.
    """
    word_count = {}
    for word in words:
        if word not in word_count:
            word_count[word] = 0
        word_count[word] += 1
    return word_count


def count_words_with_defaultdict(words):
    """
    TODO: Refactor using collections.defaultdict.

    Example:
        count_words_with_defaultdict(['apple', 'banana', 'apple'])
        -> {'apple': 2, 'banana': 1}

    Hint: from collections import defaultdict
          word_count = defaultdict(int)
    """
    pass  # Replace this with your solution


def count_words_with_counter(words):
    """
    TODO: Refactor using collections.Counter (even better!).

    Example:
        count_words_with_counter(['apple', 'banana', 'apple'])
        -> Counter({'apple': 2, 'banana': 1})

    Hint: from collections import Counter
          return Counter(words)
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.4: String Formatting with f-strings
# ============================================================================

def format_user_info_not_pythonic(name, age, city):
    """
    Format user information using string concatenation.
    This is the non-Pythonic version.
    """
    return "Name: " + name + ", Age: " + str(age) + ", City: " + city


def format_user_info(name, age, city):
    """
    TODO: Refactor using f-strings (Python 3.6+).

    Example:
        format_user_info('Alice', 25, 'Sydney')
        -> 'Name: Alice, Age: 25, City: Sydney'

    Hint: f"Name: {name}, Age: {age}, City: {city}"
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.5: Chaining Comparisons
# ============================================================================

def is_valid_score_not_pythonic(score):
    """
    Check if score is between 0 and 100 (inclusive).
    This is the non-Pythonic version.
    """
    return score >= 0 and score <= 100


def is_valid_score(score):
    """
    TODO: Refactor using chained comparison.

    Example:
        is_valid_score(50) -> True
        is_valid_score(150) -> False

    Hint: 0 <= score <= 100
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.6: Using get() with Default Values
# ============================================================================

def get_setting_not_pythonic(settings, key):
    """
    Get a setting value or return 'default' if not found.
    This is the non-Pythonic version.
    """
    if key in settings:
        return settings[key]
    else:
        return 'default'


def get_setting(settings, key):
    """
    TODO: Refactor using the dict.get() method.

    Example:
        get_setting({'theme': 'dark'}, 'theme') -> 'dark'
        get_setting({'theme': 'dark'}, 'lang') -> 'default'

    Hint: settings.get(key, 'default')
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.7: Swapping Variables
# ============================================================================

def swap_not_pythonic(a, b):
    """
    Swap two variables using a temporary variable.
    This is the non-Pythonic version.
    """
    temp = a
    a = b
    b = temp
    return a, b


def swap(a, b):
    """
    TODO: Refactor using tuple unpacking (no temp variable).

    Example:
        swap(5, 10) -> (10, 5)

    Hint: a, b = b, a
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.8: Using join() for String Building
# ============================================================================

def create_csv_not_pythonic(values):
    """
    Create CSV string from list of values.
    This is the non-Pythonic version using concatenation.
    """
    result = ""
    for i, value in enumerate(values):
        result += str(value)
        if i < len(values) - 1:
            result += ","
    return result


def create_csv(values):
    """
    TODO: Refactor using str.join().

    Example:
        create_csv([1, 2, 3, 4]) -> '1,2,3,4'

    Hint: ','.join(str(v) for v in values)
    or: ','.join(map(str, values))
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.9: Multiple Context Managers
# ============================================================================

def copy_file_not_pythonic(source, destination):
    """
    Copy contents from source to destination file.
    This is the non-Pythonic version.
    """
    src = open(source, 'r')
    try:
        dst = open(destination, 'w')
        try:
            content = src.read()
            dst.write(content)
        finally:
            dst.close()
    finally:
        src.close()


def copy_file(source, destination):
    """
    TODO: Refactor using multiple context managers.

    Example:
        copy_file('input.txt', 'output.txt')

    Hint: with open(source, 'r') as src, open(destination, 'w') as dst:
    """
    pass  # Replace this with your solution


# ============================================================================
# Exercise 3.10: Using isinstance() Instead of type()
# ============================================================================

def is_string_not_pythonic(obj):
    """
    Check if object is a string.
    This is the non-Pythonic version using type().
    """
    return type(obj) == str


def is_string(obj):
    """
    TODO: Refactor using isinstance().

    Example:
        is_string('hello') -> True
        is_string(123) -> False

    Hint: isinstance(obj, str)
    Note: isinstance() respects inheritance, type() doesn't
    """
    pass  # Replace this with your solution


# ============================================================================
# Test your solutions
# ============================================================================

if __name__ == '__main__':
    print("Testing your solutions...")
    print("=" * 70)

    # Test 3.1
    print("\nTest 3.1: read_file")
    try:
        # Create a temporary file for testing
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            temp_file = f.name
            f.write("Hello, Python!")

        result = read_file(temp_file)
        expected = "Hello, Python!"
        assert result == expected, f"Expected '{expected}', got '{result}'"
        print(f"  ✓ PASS: Read '{result}'")

        # Cleanup
        os.unlink(temp_file)
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.2
    print("\nTest 3.2: get_value_eafp")
    try:
        result1 = get_value_eafp({'a': 1}, 'a', 'N/A')
        result2 = get_value_eafp({'a': 1}, 'b', 'N/A')
        assert result1 == 1, f"Expected 1, got {result1}"
        assert result2 == 'N/A', f"Expected 'N/A', got {result2}"
        print(f"  ✓ PASS: get_value_eafp({{'a': 1}}, 'a') = {result1}")
        print(f"  ✓ PASS: get_value_eafp({{'a': 1}}, 'b') = {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.3
    print("\nTest 3.3: count_words")
    try:
        from collections import Counter, defaultdict

        words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']

        result1 = count_words_with_defaultdict(words)
        expected1 = {'apple': 3, 'banana': 2, 'cherry': 1}
        assert dict(result1) == expected1, f"Expected {expected1}, got {dict(result1)}"
        print(f"  ✓ PASS (defaultdict): {dict(result1)}")

        result2 = count_words_with_counter(words)
        expected2 = Counter({'apple': 3, 'banana': 2, 'cherry': 1})
        assert result2 == expected2, f"Expected {expected2}, got {result2}"
        print(f"  ✓ PASS (Counter): {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.4
    print("\nTest 3.4: format_user_info")
    try:
        result = format_user_info('Alice', 25, 'Sydney')
        expected = 'Name: Alice, Age: 25, City: Sydney'
        assert result == expected, f"Expected '{expected}', got '{result}'"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.5
    print("\nTest 3.5: is_valid_score")
    try:
        result1 = is_valid_score(50)
        result2 = is_valid_score(150)
        result3 = is_valid_score(-10)
        assert result1 == True, f"Expected True, got {result1}"
        assert result2 == False, f"Expected False, got {result2}"
        assert result3 == False, f"Expected False, got {result3}"
        print(f"  ✓ PASS: is_valid_score(50) = {result1}")
        print(f"  ✓ PASS: is_valid_score(150) = {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.6
    print("\nTest 3.6: get_setting")
    try:
        result1 = get_setting({'theme': 'dark'}, 'theme')
        result2 = get_setting({'theme': 'dark'}, 'lang')
        assert result1 == 'dark', f"Expected 'dark', got {result1}"
        assert result2 == 'default', f"Expected 'default', got {result2}"
        print(f"  ✓ PASS: get_setting({{'theme': 'dark'}}, 'theme') = {result1}")
        print(f"  ✓ PASS: get_setting({{'theme': 'dark'}}, 'lang') = {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.7
    print("\nTest 3.7: swap")
    try:
        result = swap(5, 10)
        expected = (10, 5)
        assert result == expected, f"Expected {expected}, got {result}"
        print(f"  ✓ PASS: swap(5, 10) = {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.8
    print("\nTest 3.8: create_csv")
    try:
        result = create_csv([1, 2, 3, 4])
        expected = '1,2,3,4'
        assert result == expected, f"Expected '{expected}', got '{result}'"
        print(f"  ✓ PASS: {result}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.9
    print("\nTest 3.9: copy_file")
    try:
        # Create source file
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as src:
            src_file = src.name
            src.write("Test content for copy")

        # Create destination file path
        dst_file = tempfile.mktemp()

        copy_file(src_file, dst_file)

        with open(dst_file, 'r') as f:
            result = f.read()

        expected = "Test content for copy"
        assert result == expected, f"Expected '{expected}', got '{result}'"
        print(f"  ✓ PASS: File copied successfully")

        # Cleanup
        os.unlink(src_file)
        os.unlink(dst_file)
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    # Test 3.10
    print("\nTest 3.10: is_string")
    try:
        result1 = is_string('hello')
        result2 = is_string(123)
        assert result1 == True, f"Expected True, got {result1}"
        assert result2 == False, f"Expected False, got {result2}"
        print(f"  ✓ PASS: is_string('hello') = {result1}")
        print(f"  ✓ PASS: is_string(123) = {result2}")
    except (AssertionError, Exception) as e:
        print(f"  ✗ FAIL: {e}")

    print("\n" + "=" * 70)
    print("Testing complete!")
