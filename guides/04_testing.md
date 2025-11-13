# Guide 4: Testing in Python

**[← Previous: OOP & Classes](03_oop_and_classes.md)** | **[Back to README](../README.md)**

---

## Why Testing Matters

> "Code without tests is broken by design." - Jacob Kaplan-Moss

Testing is not optional—it's a critical part of professional software development. Good tests:
- Catch bugs before they reach production
- Enable confident refactoring
- Serve as documentation
- Improve code design
- Save time in the long run

## Testing Fundamentals

### The Testing Pyramid

```
        /\
       /  \      E2E Tests (Few)
      /____\
     /      \    Integration Tests (Some)
    /________\
   /          \  Unit Tests (Many)
  /____________\
```

**Unit Tests**: Test individual functions/methods in isolation
**Integration Tests**: Test how components work together
**End-to-End Tests**: Test complete user workflows

Focus: We'll primarily cover unit testing, which should form the foundation.

## pytest: Python's Best Testing Framework

### Why pytest over unittest?

**✅ pytest:**
- Simple, Pythonic syntax
- Better assertions (no self.assertEqual)
- Powerful fixtures
- Great output
- Plugin ecosystem

**❌ unittest:**
- Verbose (requires classes)
- Java-like assertions
- More boilerplate

### Installation

```bash
pip install pytest pytest-cov
```

## Writing Your First Test

### Basic Test Structure

```python
# test_calculator.py

def add(a, b):
    """Add two numbers."""
    return a + b


def test_add():
    """Test the add function."""
    # Arrange - Set up test data
    x = 2
    y = 3

    # Act - Execute the function
    result = add(x, y)

    # Assert - Verify the result
    assert result == 5
```

Run with:
```bash
pytest test_calculator.py
```

### Naming Conventions

**Test files**: `test_*.py` or `*_test.py`
**Test functions**: `test_*`
**Test classes**: `Test*` (capitalized)

pytest will automatically discover these!

## The AAA Pattern: Arrange, Act, Assert

```python
def test_shopping_cart_total():
    # Arrange - Set up the test scenario
    cart = ShoppingCart()
    cart.add_item("Apple", 1.50)
    cart.add_item("Banana", 0.80)

    # Act - Perform the action being tested
    total = cart.get_total()

    # Assert - Verify the expected outcome
    assert total == 2.30
```

This pattern makes tests clear and easy to understand.

## Assertions in pytest

### Basic Assertions

```python
# Equality
assert result == 5
assert user.name == "Alice"

# Truthiness
assert is_valid
assert not is_expired

# Membership
assert "error" in response
assert user in active_users

# Comparisons
assert age >= 18
assert price < 100

# Type checks
assert isinstance(result, dict)
```

### pytest's Magic: Better Error Messages

When an assertion fails, pytest shows exactly what went wrong:

```python
def test_user_age():
    user = User("Alice", 25)
    assert user.age == 30  # This fails

# Output:
# AssertionError: assert 25 == 30
#  +  where 25 = User('Alice', 25).age
```

No need for `self.assertEqual(user.age, 30)` - just use `assert`!

### Asserting Exceptions

```python
import pytest

def test_divide_by_zero():
    """Test that division by zero raises an error."""
    with pytest.raises(ZeroDivisionError):
        result = 10 / 0

def test_invalid_email():
    """Test that invalid email raises ValueError."""
    with pytest.raises(ValueError, match="Invalid email"):
        validate_email("not-an-email")
```

### Floating Point Comparisons

```python
def test_price_calculation():
    """Use pytest.approx for float comparisons."""
    price = calculate_price(10, 0.1)

    # BAD: May fail due to floating point precision
    assert price == 11.0

    # GOOD: Use pytest.approx
    assert price == pytest.approx(11.0)
    assert price == pytest.approx(11.0, abs=0.01)  # Custom tolerance
```

## Fixtures: Setup and Teardown

### Basic Fixtures

```python
import pytest

@pytest.fixture
def sample_user():
    """Provide a sample user for tests."""
    return User("Alice", "alice@example.com", 25)


def test_user_name(sample_user):
    """Test that uses the fixture."""
    assert sample_user.name == "Alice"


def test_user_email(sample_user):
    """Another test using the same fixture."""
    assert "@" in sample_user.email
```

### Fixtures with Setup and Teardown

```python
@pytest.fixture
def database_connection():
    """Provide a database connection."""
    # Setup
    conn = Database.connect()

    # Yield the resource
    yield conn

    # Teardown (runs after test)
    conn.close()


def test_user_save(database_connection):
    user = User("Bob", "bob@example.com")
    user.save(database_connection)
    assert user.id is not None
```

### Fixture Scopes

```python
@pytest.fixture(scope="function")  # Default: runs for each test
def user():
    return User("Alice")

@pytest.fixture(scope="module")  # Runs once per module
def database():
    db = Database.connect()
    yield db
    db.close()

@pytest.fixture(scope="session")  # Runs once per test session
def app_config():
    return load_config()
```

### conftest.py: Shared Fixtures

Create `conftest.py` in your test directory:

```python
# conftest.py
import pytest

@pytest.fixture
def sample_user():
    """Available to all tests in this directory."""
    return User("Alice", "alice@example.com")

@pytest.fixture
def sample_product():
    """Another shared fixture."""
    return Product("Python Book", 29.99)
```

All test files in the same directory can use these fixtures automatically!

## Parametrized Tests

### Testing Multiple Inputs

```python
import pytest

@pytest.mark.parametrize("input_value,expected", [
    (2, 4),
    (3, 9),
    (4, 16),
    (5, 25),
])
def test_square(input_value, expected):
    """Test square function with multiple inputs."""
    assert square(input_value) == expected
```

### Multiple Parameters

```python
@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (10, 5, 15),
    (-1, 1, 0),
    (0, 0, 0),
])
def test_add(a, b, expected):
    assert add(a, b) == expected
```

### Parametrize with IDs

```python
@pytest.mark.parametrize("email,is_valid", [
    ("user@example.com", True),
    ("invalid", False),
    ("user@domain", False),
    ("@example.com", False),
], ids=["valid", "no_at", "no_extension", "no_username"])
def test_email_validation(email, is_valid):
    assert validate_email(email) == is_valid
```

## Mocking and Patching

### Why Mock?

- Test in isolation (don't depend on external systems)
- Test error conditions (simulate failures)
- Speed up tests (no real API calls, database queries)

### Using unittest.mock

```python
from unittest.mock import Mock, patch

def test_send_email():
    """Test email sending without actually sending emails."""
    # Create a mock email service
    mock_service = Mock()

    # Test the function
    send_welcome_email(mock_service, "user@example.com")

    # Verify the mock was called correctly
    mock_service.send.assert_called_once_with(
        to="user@example.com",
        subject="Welcome"
    )
```

### Patching Functions

```python
from unittest.mock import patch

@patch('requests.get')
def test_fetch_user_data(mock_get):
    """Test API call without making real HTTP request."""
    # Configure mock response
    mock_get.return_value.json.return_value = {'name': 'Alice'}
    mock_get.return_value.status_code = 200

    # Test the function
    user_data = fetch_user_from_api(123)

    # Verify
    assert user_data['name'] == 'Alice'
    mock_get.assert_called_once_with('https://api.example.com/users/123')
```

### Patching Methods

```python
def test_user_repository():
    """Test repository without database."""
    with patch.object(Database, 'query') as mock_query:
        mock_query.return_value = [{'id': 1, 'name': 'Alice'}]

        repo = UserRepository()
        users = repo.get_all_users()

        assert len(users) == 1
        assert users[0]['name'] == 'Alice'
```

### Mock Return Values

```python
# Simple return value
mock_func = Mock(return_value=42)
assert mock_func() == 42

# Side effects (different returns on each call)
mock_func = Mock(side_effect=[1, 2, 3])
assert mock_func() == 1
assert mock_func() == 2
assert mock_func() == 3

# Raise exceptions
mock_func = Mock(side_effect=ValueError("Error"))
with pytest.raises(ValueError):
    mock_func()
```

## Test Organization

### Directory Structure

```
project/
├── src/
│   ├── calculator.py
│   ├── user.py
│   └── order.py
└── tests/
    ├── conftest.py
    ├── test_calculator.py
    ├── test_user.py
    └── test_order.py
```

### Test Class Organization

```python
class TestUserAuthentication:
    """Group related tests in classes."""

    def test_successful_login(self):
        user = User("alice", "password123")
        assert user.authenticate("password123")

    def test_failed_login(self):
        user = User("alice", "password123")
        assert not user.authenticate("wrongpassword")

    def test_account_lockout(self):
        user = User("alice", "password123")
        for _ in range(5):
            user.authenticate("wrong")
        assert user.is_locked
```

## Test Coverage

### Measuring Coverage

```bash
# Run tests with coverage
pytest --cov=src tests/

# Generate HTML report
pytest --cov=src --cov-report=html tests/

# View report
open htmlcov/index.html
```

### Coverage Goals

- **Aim for 80-90% coverage** (100% is often not practical)
- **Focus on critical paths** first
- **Don't chase 100%** - some code is hard to test (UI, external APIs)

### What to Test

**✅ DO test:**
- Business logic
- Edge cases
- Error handling
- Public APIs
- Complex algorithms

**❌ DON'T test:**
- Third-party libraries
- Simple getters/setters
- Framework code
- Trivial code

## Testing Best Practices

### 1. Tests Should Be FIRST

**F**ast: Run quickly (milliseconds)
**I**ndependent: No dependencies between tests
**R**epeatable: Same results every time
**S**elf-validating: Pass or fail, no manual checking
**T**imely: Written alongside production code

### 2. One Assertion Per Test (Generally)

**❌ Bad:**
```python
def test_user():
    user = User("Alice", 25)
    assert user.name == "Alice"
    assert user.age == 25
    assert user.is_adult()
    assert user.can_vote()
```

**✅ Good:**
```python
def test_user_name():
    user = User("Alice", 25)
    assert user.name == "Alice"

def test_user_age():
    user = User("Alice", 25)
    assert user.age == 25

def test_user_is_adult():
    user = User("Alice", 25)
    assert user.is_adult()
```

### 3. Use Descriptive Test Names

**❌ Bad:**
```python
def test_1():
    assert add(2, 3) == 5
```

**✅ Good:**
```python
def test_add_positive_numbers_returns_sum():
    assert add(2, 3) == 5

def test_add_negative_numbers_returns_sum():
    assert add(-2, -3) == -5
```

### 4. Test the Interface, Not Implementation

**❌ Bad (testing implementation):**
```python
def test_user_save():
    user = User("Alice")
    assert user._validate_name() == True  # Testing private method
    assert user._db_connection is not None
```

**✅ Good (testing behavior):**
```python
def test_user_save_stores_user_in_database():
    user = User("Alice")
    user.save()
    retrieved = User.find_by_name("Alice")
    assert retrieved.name == "Alice"
```

### 5. Don't Test the Framework

**❌ Bad:**
```python
def test_list_append():
    """Don't test built-in Python features."""
    items = []
    items.append(1)
    assert len(items) == 1
```

**✅ Good:**
```python
def test_shopping_cart_adds_item():
    """Test YOUR code, not Python's list."""
    cart = ShoppingCart()
    cart.add_item(Product("Apple", 1.50))
    assert cart.item_count == 1
```

### 6. Keep Tests Simple

Tests should be easier to understand than the code they test!

**❌ Bad:**
```python
def test_complex():
    users = [User(f"user{i}") for i in range(10)]
    for user in users:
        if user.id % 2 == 0:
            user.activate()
    active_count = sum(1 for u in users if u.is_active)
    assert active_count == 5  # What are we testing?
```

**✅ Good:**
```python
def test_activate_sets_user_to_active():
    user = User("Alice")
    user.activate()
    assert user.is_active == True
```

## Test-Driven Development (TDD)

### The Red-Green-Refactor Cycle

1. **Red**: Write a failing test
2. **Green**: Write minimal code to make it pass
3. **Refactor**: Improve the code while keeping tests green

### Example TDD Session

```python
# Step 1: RED - Write failing test
def test_calculate_discount():
    assert calculate_discount(100, 10) == 90

# This fails because calculate_discount doesn't exist!

# Step 2: GREEN - Make it pass
def calculate_discount(price, discount_percent):
    return price - (price * discount_percent / 100)

# Test passes!

# Step 3: REFACTOR - Improve code
def calculate_discount(price, discount_percent):
    """Calculate price after discount."""
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    discount_amount = price * discount_percent / 100
    return price - discount_amount

# Add test for validation
def test_calculate_discount_validates_percentage():
    with pytest.raises(ValueError):
        calculate_discount(100, 150)
```

## Common Testing Pitfalls

### 1. Testing Too Much Implementation

**❌ Brittle:**
```python
def test_process_order():
    order = Order()
    assert order._validate() == True  # Don't test private methods
    assert order._calculate_tax() == 10
    assert order._apply_discount() == 5
```

**✅ Robust:**
```python
def test_process_order():
    order = Order()
    order.process()
    assert order.total == 95  # Test the outcome
```

### 2. Slow Tests

**❌ Slow:**
```python
def test_user_creation():
    time.sleep(1)  # Don't use sleep in tests!
    user = create_user_in_real_database()  # Don't use real DB
```

**✅ Fast:**
```python
def test_user_creation():
    user = User("Alice")  # Use in-memory objects
    assert user.name == "Alice"
```

### 3. Test Interdependence

**❌ Dependent:**
```python
shared_cart = ShoppingCart()

def test_add_item():
    shared_cart.add_item("Apple")

def test_remove_item():
    shared_cart.remove_item("Apple")  # Depends on previous test!
```

**✅ Independent:**
```python
@pytest.fixture
def cart():
    return ShoppingCart()

def test_add_item(cart):
    cart.add_item("Apple")
    assert cart.item_count == 1

def test_remove_item(cart):
    cart.add_item("Apple")
    cart.remove_item("Apple")
    assert cart.item_count == 0
```

## Running Tests

### Basic Commands

```bash
# Run all tests
pytest

# Run specific file
pytest tests/test_user.py

# Run specific test
pytest tests/test_user.py::test_user_creation

# Run tests matching pattern
pytest -k "user"

# Verbose output
pytest -v

# Show print statements
pytest -s

# Stop on first failure
pytest -x

# Run last failed tests
pytest --lf
```

### Useful Options

```bash
# Coverage with missing lines
pytest --cov=src --cov-report=term-missing

# Parallel execution (install pytest-xdist)
pytest -n 4

# Show slowest tests
pytest --durations=10
```

## Quick Reference

| Concept | Example |
|---------|---------|
| Basic test | `def test_something(): assert True` |
| Fixture | `@pytest.fixture` |
| Parametrize | `@pytest.mark.parametrize("x,y", [(1,2)])` |
| Exception | `with pytest.raises(ValueError):` |
| Mock | `from unittest.mock import Mock` |
| Patch | `@patch('module.function')` |
| Approx | `assert x == pytest.approx(1.1)` |

## Next Steps

1. Read through `guides/examples/testing_examples.py`
2. Complete exercises in `exercises/04_testing/`
3. Practice TDD on a small project
4. Aim for 80%+ coverage on new code
5. Write tests before fixing bugs

Remember: **Good tests enable confident development!**

---

## 📚 Navigation

**Learning Resources:**
- 📖 [View Runnable Examples](examples/testing_examples.py)
- 💻 [Exercise 1: Basic Testing](../exercises/04_testing/exercise_1_basic_testing.py)
- 💻 [Exercise 2: Fixtures & Mocking](../exercises/04_testing/exercise_2_fixtures_and_mocking.py)
- 📘 [Testing Quick Start Guide](../MODULE_4_TESTING_GUIDE.md)
- ✅ [View Solutions](../solutions/04_testing/)

**Navigate:**
- [← Previous Guide: OOP & Classes](03_oop_and_classes.md)
- [Back to README](../README.md)
- [Start from Guide 1: Pythonic Code](01_pythonic_code.md)

---

**Module Progress:** 4 of 4 complete | **Congratulations!** 🎉 You've completed all modules!

**What's Next?**
- Apply these concepts in real projects
- Review the [Best Practices Checklist](../README.md#-best-practices-checklist)
- Share your knowledge with other junior engineers
