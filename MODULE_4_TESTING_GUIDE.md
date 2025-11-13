# Module 4: Testing - Quick Start Guide

## 🎉 What's New

A comprehensive testing module has been added to the Python Code Quality Training Repository! This module teaches you how to write effective tests using pytest.

## 📦 New Files Added

### Guides
- **`guides/04_testing.md`** - Complete testing guide covering:
  - pytest fundamentals
  - Writing tests with AAA pattern
  - Fixtures and setup/teardown
  - Mocking and patching
  - Parametrized tests
  - Test coverage
  - TDD basics
  - Best practices

- **`guides/examples/testing_examples.py`** - Runnable examples demonstrating:
  - Basic test structure
  - Exception testing
  - Fixtures usage
  - Parametrized tests
  - Mocking patterns
  - Complex scenarios

### Exercises
- **`exercises/04_testing/exercise_1_basic_testing.py`** - Learn:
  - Writing tests with AAA pattern
  - Testing exceptions with pytest.raises
  - Using pytest.approx for floats
  - Parametrized tests
  - Testing classes

- **`exercises/04_testing/exercise_2_fixtures_and_mocking.py`** - Learn:
  - Creating fixtures
  - Setup and teardown
  - Mocking with unittest.mock
  - Using @patch decorator
  - Complex mocking scenarios

- **`exercises/04_testing/conftest.py`** - Shared fixtures example

### Solutions
- **`solutions/04_testing/solution_1_basic_testing.py`** - Complete solutions for Exercise 1
- **`solutions/04_testing/solution_2_fixtures_and_mocking.py`** - Complete solutions for Exercise 2

## 🚀 Getting Started with Testing

### Step 1: Install pytest

```bash
pip install pytest pytest-cov
```

### Step 2: Read the Testing Guide

```bash
# Open and read
cat guides/04_testing.md
# Or open in your editor
```

### Step 3: Run the Examples

```bash
# See pytest in action
pytest guides/examples/testing_examples.py -v
```

### Step 4: Complete the Exercises

```bash
# Work through Exercise 1
pytest exercises/04_testing/exercise_1_basic_testing.py -v

# Work through Exercise 2
pytest exercises/04_testing/exercise_2_fixtures_and_mocking.py -v
```

### Step 5: Check Solutions

```bash
# After attempting the exercises
pytest solutions/04_testing/solution_1_basic_testing.py -v
pytest solutions/04_testing/solution_2_fixtures_and_mocking.py -v
```

## 📖 Learning Path

### Week 6: Basic Testing
**Days 1-2: Study**
- Read `guides/04_testing.md` (sections on basics, AAA pattern, assertions)
- Run `testing_examples.py` to see concepts in action
- Practice writing simple tests

**Days 3-4: Practice**
- Complete `exercise_1_basic_testing.py`
- Focus on AAA pattern
- Master pytest.raises and pytest.approx

**Day 5: Review**
- Compare with solutions
- Refactor your tests
- Write tests for your own code

### Week 7: Fixtures and Mocking
**Days 1-2: Study**
- Read `guides/04_testing.md` (sections on fixtures and mocking)
- Study fixture examples
- Understand mocking concepts

**Days 3-4: Practice**
- Complete `exercise_2_fixtures_and_mocking.py`
- Practice with fixtures
- Learn to mock external dependencies

**Day 5: Apply**
- Write tests for a real project
- Aim for 80% coverage
- Get feedback from senior engineers

## 🎯 Key Concepts

### 1. AAA Pattern
```python
def test_something():
    # Arrange - Set up test data
    user = User("Alice", 25)

    # Act - Execute the code
    result = user.get_display_name()

    # Assert - Verify the result
    assert result == "Alice"
```

### 2. Fixtures
```python
@pytest.fixture
def sample_user():
    return User("Alice", 25)

def test_user_name(sample_user):
    assert sample_user.name == "Alice"
```

### 3. Mocking
```python
from unittest.mock import Mock

def test_email_service():
    mock_email = Mock()
    mock_email.send.return_value = True

    # Use mock instead of real service
    result = mock_email.send("user@example.com")
    assert result is True

    # Verify it was called
    mock_email.send.assert_called_once()
```

### 4. Parametrized Tests
```python
@pytest.mark.parametrize("input,expected", [
    (2, 4),
    (3, 9),
    (4, 16),
])
def test_square(input, expected):
    assert square(input) == expected
```

## 💡 Quick Tips

### Running Tests

```bash
# Run all tests
pytest

# Run specific file
pytest tests/test_user.py

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=src tests/

# Run specific test
pytest tests/test_user.py::test_user_creation

# Stop on first failure
pytest -x

# Show print statements
pytest -s
```

### Writing Good Tests

✅ **DO:**
- Write descriptive test names
- Follow the AAA pattern
- Test one thing per test
- Make tests independent
- Use fixtures for common setup
- Mock external dependencies

❌ **DON'T:**
- Test the framework
- Make tests depend on each other
- Use time.sleep() or real databases
- Test implementation details
- Write complex logic in tests

## 🎓 Testing Checklist

Before considering your testing complete:

- [ ] All functions have at least one test
- [ ] Edge cases are tested
- [ ] Exceptions are tested
- [ ] Tests follow AAA pattern
- [ ] Tests have descriptive names
- [ ] Fixtures are used for common setup
- [ ] External dependencies are mocked
- [ ] Tests are independent
- [ ] Coverage is above 80%
- [ ] All tests pass

## 📚 Additional Testing Resources

- [pytest Documentation](https://docs.pytest.org/)
- [pytest-cov Plugin](https://pytest-cov.readthedocs.io/)
- [unittest.mock Documentation](https://docs.python.org/3/library/unittest.mock.html)
- [Python Testing with pytest (Book)](https://pragprog.com/titles/bopytest/)
- [Test-Driven Development with Python](https://www.obeythetestinggoat.com/)

## 🔍 Example Test Session

Here's what a typical test session looks like:

```bash
$ pytest tests/ -v --cov=src

========================= test session starts ==========================
collected 15 items

tests/test_calculator.py::test_add PASSED                        [  6%]
tests/test_calculator.py::test_divide PASSED                     [ 13%]
tests/test_calculator.py::test_divide_by_zero PASSED            [ 20%]
tests/test_user.py::test_user_creation PASSED                    [ 26%]
tests/test_user.py::test_user_authentication PASSED              [ 33%]
tests/test_order.py::test_order_total PASSED                     [ 40%]
...

----------- coverage: platform darwin, python 3.9.7 --------------
Name                 Stmts   Miss  Cover
----------------------------------------
src/calculator.py       15      1    93%
src/user.py             25      2    92%
src/order.py            30      3    90%
----------------------------------------
TOTAL                   70      6    91%

======================== 15 passed in 0.42s ========================
```

## 💬 Common Questions

**Q: Do I need to test everything?**
A: Focus on business logic, edge cases, and error handling. Don't test trivial code or third-party libraries.

**Q: What's a good coverage percentage?**
A: Aim for 80-90%. 100% coverage doesn't guarantee bug-free code.

**Q: Should I write tests before or after code?**
A: Try TDD (test-first) for complex logic. For simple code, writing tests after is fine.

**Q: How do I test code that calls external APIs?**
A: Use mocking! Mock the API calls to avoid real network requests.

**Q: My tests are slow, what should I do?**
A: Use mocks to avoid slow operations (database, network). Use fixtures with appropriate scopes.

## 🎯 Next Steps

1. **Complete the exercises** in `exercises/04_testing/`
2. **Write tests for existing code** - Start with a simple function
3. **Practice TDD** - Write the test first for your next feature
4. **Achieve good coverage** - Aim for 80%+ on new code
5. **Get code reviews** - Have seniors review your tests
6. **Share knowledge** - Help other juniors with testing

---

Remember: **Good tests enable confident development!** With solid tests, you can refactor fearlessly, catch bugs early, and ship with confidence. 🧪✨
