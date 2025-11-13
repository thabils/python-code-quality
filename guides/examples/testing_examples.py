"""
Testing Examples

This file demonstrates testing patterns and best practices using pytest.
Study these examples to understand how to write effective tests.

To run these tests:
    pip install pytest
    pytest guides/examples/testing_examples.py -v
"""

import pytest
from unittest.mock import Mock, patch
from dataclasses import dataclass
from typing import List, Optional


# ============================================================================
# Example Classes to Test
# ============================================================================

class Calculator:
    """Simple calculator for demonstration."""

    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        return a + b

    def divide(self, a: float, b: float) -> float:
        """Divide two numbers."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def is_even(self, number: int) -> bool:
        """Check if number is even."""
        return number % 2 == 0


@dataclass
class Product:
    """Product for e-commerce examples."""
    name: str
    price: float
    stock: int = 0

    def is_available(self) -> bool:
        """Check if product is in stock."""
        return self.stock > 0


class ShoppingCart:
    """Shopping cart for testing."""

    def __init__(self):
        self.items: List[Product] = []

    def add_item(self, product: Product, quantity: int = 1):
        """Add item to cart."""
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if not product.is_available():
            raise ValueError("Product not in stock")
        self.items.append(product)

    def get_total(self) -> float:
        """Calculate total price."""
        return sum(item.price for item in self.items)

    def item_count(self) -> int:
        """Get number of items."""
        return len(self.items)

    def clear(self):
        """Remove all items."""
        self.items.clear()


class User:
    """User for authentication examples."""

    def __init__(self, username: str, password: str):
        self.username = username
        self._password = password
        self.is_locked = False
        self.failed_attempts = 0

    def authenticate(self, password: str) -> bool:
        """Authenticate user."""
        if self.is_locked:
            return False

        if password == self._password:
            self.failed_attempts = 0
            return True

        self.failed_attempts += 1
        if self.failed_attempts >= 3:
            self.is_locked = True
        return False


class EmailService:
    """Email service for mocking examples."""

    def send(self, to: str, subject: str, body: str) -> bool:
        """Send email (would actually send in real implementation)."""
        print(f"Sending email to {to}: {subject}")
        return True


# ============================================================================
# Example 1: Basic Tests
# ============================================================================

class TestCalculatorBasics:
    """Basic test examples using Calculator."""

    def test_add_positive_numbers(self):
        """Test adding positive numbers."""
        calc = Calculator()
        result = calc.add(2, 3)
        assert result == 5

    def test_add_negative_numbers(self):
        """Test adding negative numbers."""
        calc = Calculator()
        result = calc.add(-2, -3)
        assert result == -5

    def test_add_mixed_signs(self):
        """Test adding positive and negative."""
        calc = Calculator()
        result = calc.add(5, -3)
        assert result == 2

    def test_is_even_with_even_number(self):
        """Test is_even with even number."""
        calc = Calculator()
        assert calc.is_even(4) is True

    def test_is_even_with_odd_number(self):
        """Test is_even with odd number."""
        calc = Calculator()
        assert calc.is_even(5) is False


# ============================================================================
# Example 2: Testing Exceptions
# ============================================================================

class TestCalculatorExceptions:
    """Testing exception handling."""

    def test_divide_by_zero_raises_error(self):
        """Test that dividing by zero raises ZeroDivisionError."""
        calc = Calculator()
        with pytest.raises(ZeroDivisionError):
            calc.divide(10, 0)

    def test_divide_by_zero_error_message(self):
        """Test exception message."""
        calc = Calculator()
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            calc.divide(10, 0)

    def test_shopping_cart_invalid_quantity(self):
        """Test that invalid quantity raises ValueError."""
        cart = ShoppingCart()
        product = Product("Apple", 1.50, stock=10)

        with pytest.raises(ValueError, match="Quantity must be positive"):
            cart.add_item(product, quantity=-1)


# ============================================================================
# Example 3: Fixtures
# ============================================================================

@pytest.fixture
def calculator():
    """Provide a calculator instance."""
    return Calculator()


@pytest.fixture
def sample_product():
    """Provide a sample product."""
    return Product("Python Book", 29.99, stock=10)


@pytest.fixture
def empty_cart():
    """Provide an empty shopping cart."""
    return ShoppingCart()


@pytest.fixture
def cart_with_items():
    """Provide a cart with some items."""
    cart = ShoppingCart()
    cart.items = [
        Product("Apple", 1.50, stock=10),
        Product("Banana", 0.80, stock=10),
    ]
    return cart


class TestWithFixtures:
    """Tests using fixtures."""

    def test_calculator_add(self, calculator):
        """Test using calculator fixture."""
        assert calculator.add(2, 3) == 5

    def test_product_availability(self, sample_product):
        """Test using product fixture."""
        assert sample_product.is_available() is True

    def test_empty_cart_has_no_items(self, empty_cart):
        """Test empty cart."""
        assert empty_cart.item_count() == 0

    def test_cart_total(self, cart_with_items):
        """Test cart total calculation."""
        total = cart_with_items.get_total()
        assert total == pytest.approx(2.30)


# ============================================================================
# Example 4: Parametrized Tests
# ============================================================================

class TestParametrized:
    """Examples of parametrized tests."""

    @pytest.mark.parametrize("a,b,expected", [
        (2, 3, 5),
        (10, 5, 15),
        (-1, 1, 0),
        (0, 0, 0),
        (-5, -5, -10),
    ])
    def test_add_multiple_cases(self, calculator, a, b, expected):
        """Test add with multiple input combinations."""
        assert calculator.add(a, b) == expected

    @pytest.mark.parametrize("number,is_even", [
        (2, True),
        (3, False),
        (0, True),
        (-2, True),
        (-3, False),
    ], ids=["two", "three", "zero", "negative_even", "negative_odd"])
    def test_is_even_multiple_cases(self, calculator, number, is_even):
        """Test is_even with multiple cases."""
        assert calculator.is_even(number) == is_even

    @pytest.mark.parametrize("price,stock,should_be_available", [
        (10.0, 5, True),
        (10.0, 0, False),
        (10.0, -1, False),
    ])
    def test_product_availability(self, price, stock, should_be_available):
        """Test product availability with different stock levels."""
        product = Product("Test", price, stock)
        assert product.is_available() == should_be_available


# ============================================================================
# Example 5: Testing with Setup and Teardown
# ============================================================================

@pytest.fixture
def user_with_cleanup():
    """Fixture with setup and teardown."""
    # Setup
    user = User("testuser", "password123")
    print("\nSetting up user")

    yield user  # Provide the user to the test

    # Teardown
    print("\nCleaning up user")
    # In real scenario: delete from database, close connections, etc.


class TestSetupTeardown:
    """Tests demonstrating setup and teardown."""

    def test_user_authentication(self, user_with_cleanup):
        """Test user authentication."""
        assert user_with_cleanup.authenticate("password123") is True

    def test_user_wrong_password(self, user_with_cleanup):
        """Test authentication with wrong password."""
        assert user_with_cleanup.authenticate("wrong") is False


# ============================================================================
# Example 6: Mocking
# ============================================================================

class TestMocking:
    """Examples of mocking and patching."""

    def test_email_service_with_mock(self):
        """Test using a mock email service."""
        # Create a mock
        mock_email_service = Mock()

        # Configure the mock's return value
        mock_email_service.send.return_value = True

        # Use the mock
        result = mock_email_service.send(
            to="user@example.com",
            subject="Test",
            body="Hello"
        )

        # Assert the result
        assert result is True

        # Verify the mock was called correctly
        mock_email_service.send.assert_called_once_with(
            to="user@example.com",
            subject="Test",
            body="Hello"
        )

    def test_mock_side_effects(self):
        """Test mock with different return values."""
        mock_service = Mock()

        # Different return values for each call
        mock_service.get_data.side_effect = [
            {"status": "pending"},
            {"status": "processing"},
            {"status": "complete"},
        ]

        assert mock_service.get_data()["status"] == "pending"
        assert mock_service.get_data()["status"] == "processing"
        assert mock_service.get_data()["status"] == "complete"

    def test_mock_raising_exception(self):
        """Test mock that raises an exception."""
        mock_service = Mock()
        mock_service.connect.side_effect = ConnectionError("Network error")

        with pytest.raises(ConnectionError):
            mock_service.connect()


# ============================================================================
# Example 7: Patching
# ============================================================================

def fetch_user_from_api(user_id: int) -> dict:
    """Fetch user from external API (simplified)."""
    import requests
    response = requests.get(f"https://api.example.com/users/{user_id}")
    return response.json()


class TestPatching:
    """Examples of patching external dependencies."""

    @patch('requests.get')
    def test_fetch_user_from_api(self, mock_get):
        """Test API call without making real HTTP request."""
        # Configure mock response
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': 123,
            'name': 'Alice',
            'email': 'alice@example.com'
        }
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        # Call the function
        user_data = fetch_user_from_api(123)

        # Verify results
        assert user_data['name'] == 'Alice'
        assert user_data['email'] == 'alice@example.com'

        # Verify the mock was called correctly
        mock_get.assert_called_once_with('https://api.example.com/users/123')


# ============================================================================
# Example 8: Testing User Authentication Flow
# ============================================================================

class TestUserAuthentication:
    """Comprehensive tests for user authentication."""

    def test_successful_login(self):
        """Test successful authentication."""
        user = User("alice", "secret123")
        assert user.authenticate("secret123") is True
        assert user.failed_attempts == 0

    def test_failed_login(self):
        """Test failed authentication."""
        user = User("alice", "secret123")
        assert user.authenticate("wrong") is False
        assert user.failed_attempts == 1

    def test_account_locks_after_three_failures(self):
        """Test that account locks after 3 failed attempts."""
        user = User("alice", "secret123")

        # Three failed attempts
        user.authenticate("wrong1")
        user.authenticate("wrong2")
        user.authenticate("wrong3")

        # Account should be locked
        assert user.is_locked is True
        assert user.failed_attempts == 3

    def test_locked_account_cannot_authenticate(self):
        """Test that locked account rejects correct password."""
        user = User("alice", "secret123")

        # Lock the account
        user.is_locked = True

        # Even correct password should fail
        assert user.authenticate("secret123") is False

    def test_successful_login_resets_failed_attempts(self):
        """Test that successful login resets counter."""
        user = User("alice", "secret123")

        # Fail once
        user.authenticate("wrong")
        assert user.failed_attempts == 1

        # Successful login
        user.authenticate("secret123")
        assert user.failed_attempts == 0


# ============================================================================
# Example 9: Edge Cases and Boundaries
# ============================================================================

class TestEdgeCases:
    """Testing edge cases and boundary conditions."""

    @pytest.mark.parametrize("a,b", [
        (0, 0),
        (float('inf'), 1),
        (-float('inf'), 1),
    ])
    def test_calculator_with_edge_values(self, calculator, a, b):
        """Test calculator with edge case values."""
        result = calculator.add(a, b)
        # Just testing it doesn't crash
        assert result is not None

    def test_cart_with_zero_price_product(self, empty_cart):
        """Test cart handles zero-price products."""
        free_product = Product("Free Sample", 0.0, stock=10)
        empty_cart.add_item(free_product)
        assert empty_cart.get_total() == 0.0

    def test_product_with_negative_stock(self):
        """Test product with negative stock is not available."""
        product = Product("Test", 10.0, stock=-1)
        assert product.is_available() is False


# ============================================================================
# Example 10: Float Comparisons
# ============================================================================

class TestFloatComparisons:
    """Testing with floating point numbers."""

    def test_price_calculation_with_approx(self):
        """Test floating point with pytest.approx."""
        cart = ShoppingCart()
        cart.items = [
            Product("Item1", 1.10, stock=10),
            Product("Item2", 2.20, stock=10),
            Product("Item3", 3.30, stock=10),
        ]

        total = cart.get_total()

        # Use pytest.approx for float comparison
        assert total == pytest.approx(6.60)
        assert total == pytest.approx(6.60, abs=0.01)

    def test_division_result(self, calculator):
        """Test division with floating point result."""
        result = calculator.divide(10, 3)
        assert result == pytest.approx(3.333, rel=0.001)


# ============================================================================
# Run Examples
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("TESTING EXAMPLES")
    print("=" * 70)
    print("\nTo run these tests, execute:")
    print("  pytest guides/examples/testing_examples.py -v")
    print("\nOr run specific test classes:")
    print("  pytest guides/examples/testing_examples.py::TestCalculatorBasics -v")
    print("\nOr run with coverage:")
    print("  pytest guides/examples/testing_examples.py --cov -v")
    print("\n" + "=" * 70)
