"""
Exercise 1: Basic Testing with pytest

Task: Write tests for the provided functions and classes using pytest.
Practice the AAA pattern (Arrange, Act, Assert) and test edge cases.

Difficulty: Beginner to Intermediate

To run these tests:
    pip install pytest
    pytest exercises/04_testing/exercise_1_basic_testing.py -v
"""

import pytest

# ============================================================================
# Functions and Classes to Test
# ============================================================================

def calculate_discount(price: float, discount_percent: float) -> float:
    """
    Calculate the price after applying a discount.

    Args:
        price: Original price
        discount_percent: Discount percentage (0-100)

    Returns:
        Price after discount

    Raises:
        ValueError: If discount_percent is not between 0 and 100
        ValueError: If price is negative
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    if price < 0:
        raise ValueError("Price cannot be negative")

    discount_amount = price * (discount_percent / 100)
    return price - discount_amount


def is_valid_email(email: str) -> bool:
    """
    Check if an email address is valid (simplified validation).

    Args:
        email: Email address to validate

    Returns:
        True if valid, False otherwise
    """
    if not email:
        return False
    if '@' not in email:
        return False
    parts = email.split('@')
    if len(parts) != 2:
        return False
    if not parts[0] or not parts[1]:
        return False
    if '.' not in parts[1]:
        return False
    return True


class BankAccount:
    """Simple bank account for testing."""

    def __init__(self, account_number: str, initial_balance: float = 0):
        self.account_number = account_number
        self._balance = initial_balance
        self.transaction_history = []

    @property
    def balance(self) -> float:
        """Get current balance."""
        return self._balance

    def deposit(self, amount: float):
        """Deposit money."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self.transaction_history.append(f"Deposit: +${amount:.2f}")

    def withdraw(self, amount: float):
        """Withdraw money."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self.transaction_history.append(f"Withdrawal: -${amount:.2f}")

    def transfer(self, other_account: 'BankAccount', amount: float):
        """Transfer money to another account."""
        self.withdraw(amount)
        other_account.deposit(amount)


# ============================================================================
# Exercise 1.1: Test calculate_discount function
# ============================================================================

class TestCalculateDiscount:
    """
    TODO: Write tests for the calculate_discount function.

    Test cases to implement:
    1. Test normal discount (e.g., $100 with 10% discount = $90)
    2. Test with 0% discount (should return original price)
    3. Test with 100% discount (should return 0)
    4. Test that invalid discount (> 100) raises ValueError
    5. Test that negative discount raises ValueError
    6. Test that negative price raises ValueError
    7. Test with floating point numbers
    """

    def test_calculate_discount_normal_case(self):
        """TODO: Test with normal discount (e.g., 100, 10 -> 90)."""
        pass  # Replace with your test

    def test_calculate_discount_zero_percent(self):
        """TODO: Test with 0% discount."""
        pass  # Replace with your test

    def test_calculate_discount_hundred_percent(self):
        """TODO: Test with 100% discount."""
        pass  # Replace with your test

    def test_calculate_discount_invalid_high_percentage(self):
        """TODO: Test that discount > 100 raises ValueError."""
        pass  # Replace with your test

    def test_calculate_discount_negative_percentage(self):
        """TODO: Test that negative discount raises ValueError."""
        pass  # Replace with your test

    def test_calculate_discount_negative_price(self):
        """TODO: Test that negative price raises ValueError."""
        pass  # Replace with your test

    def test_calculate_discount_with_floats(self):
        """TODO: Test with floating point numbers."""
        pass  # Replace with your test


# ============================================================================
# Exercise 1.2: Test is_valid_email function
# ============================================================================

class TestIsValidEmail:
    """
    TODO: Write tests for the is_valid_email function.

    Test cases to implement:
    1. Test valid email (e.g., "user@example.com")
    2. Test email without @ symbol
    3. Test email without dot in domain
    4. Test email with multiple @ symbols
    5. Test empty string
    6. Test email without username part
    7. Test email without domain part
    """

    def test_valid_email(self):
        """TODO: Test with a valid email."""
        pass  # Replace with your test

    def test_email_without_at_symbol(self):
        """TODO: Test email without @."""
        pass  # Replace with your test

    def test_email_without_dot_in_domain(self):
        """TODO: Test email without . in domain."""
        pass  # Replace with your test

    def test_email_with_multiple_at_symbols(self):
        """TODO: Test email with multiple @."""
        pass  # Replace with your test

    def test_empty_email(self):
        """TODO: Test with empty string."""
        pass  # Replace with your test


# ============================================================================
# Exercise 1.3: Test BankAccount class
# ============================================================================

class TestBankAccount:
    """
    TODO: Write tests for the BankAccount class.

    Test cases to implement:
    1. Test account initialization with balance
    2. Test deposit increases balance
    3. Test withdraw decreases balance
    4. Test withdraw more than balance raises ValueError
    5. Test negative deposit raises ValueError
    6. Test negative withdrawal raises ValueError
    7. Test transfer between accounts
    8. Test transaction history is recorded
    """

    def test_account_initialization(self):
        """TODO: Test creating account with initial balance."""
        pass  # Replace with your test

    def test_deposit_increases_balance(self):
        """TODO: Test that deposit increases balance."""
        pass  # Replace with your test

    def test_withdraw_decreases_balance(self):
        """TODO: Test that withdrawal decreases balance."""
        pass  # Replace with your test

    def test_withdraw_insufficient_funds(self):
        """TODO: Test that withdrawing more than balance raises error."""
        pass  # Replace with your test

    def test_negative_deposit_raises_error(self):
        """TODO: Test that negative deposit raises ValueError."""
        pass  # Replace with your test

    def test_negative_withdrawal_raises_error(self):
        """TODO: Test that negative withdrawal raises ValueError."""
        pass  # Replace with your test

    def test_transfer_between_accounts(self):
        """TODO: Test transferring money between two accounts."""
        pass  # Replace with your test

    def test_transaction_history(self):
        """TODO: Test that transactions are recorded in history."""
        pass  # Replace with your test


# ============================================================================
# Exercise 1.4: Use pytest.approx for floating point
# ============================================================================

def calculate_interest(principal: float, rate: float, years: int) -> float:
    """Calculate compound interest."""
    return principal * ((1 + rate) ** years)


class TestFloatingPoint:
    """
    TODO: Write tests using pytest.approx for floating point comparisons.

    Hint: Use pytest.approx() for comparing floats
    Example: assert result == pytest.approx(expected_value)
    """

    def test_calculate_interest(self):
        """
        TODO: Test interest calculation with pytest.approx.

        Test: principal=1000, rate=0.05, years=3
        Expected: approximately 1157.63
        """
        pass  # Replace with your test


# ============================================================================
# Exercise 1.5: Parametrized Tests
# ============================================================================

class TestParametrizedExamples:
    """
    TODO: Write parametrized tests.

    Use @pytest.mark.parametrize to test multiple inputs efficiently.
    """

    @pytest.mark.parametrize("price,discount,expected", [
        # TODO: Add test cases here
        # Format: (price, discount_percent, expected_result)
        # Example: (100, 10, 90),
    ])
    def test_discount_multiple_cases(self, price, discount, expected):
        """TODO: Test discount with multiple cases using parametrize."""
        pass  # Replace with your test

    @pytest.mark.parametrize("email,is_valid", [
        # TODO: Add test cases here
        # Format: (email_string, expected_is_valid)
        # Example: ("user@example.com", True),
    ])
    def test_email_validation_multiple_cases(self, email, is_valid):
        """TODO: Test email validation with multiple cases."""
        pass  # Replace with your test


# ============================================================================
# Guidelines and Hints
# ============================================================================

"""
HINTS FOR COMPLETING THIS EXERCISE:

1. Basic Test Structure (AAA Pattern):
   def test_something():
       # Arrange - Set up test data
       value = 100

       # Act - Call the function
       result = calculate_discount(value, 10)

       # Assert - Verify the result
       assert result == 90

2. Testing Exceptions:
   with pytest.raises(ValueError):
       calculate_discount(-100, 10)

   # With message matching:
   with pytest.raises(ValueError, match="Price cannot be negative"):
       calculate_discount(-100, 10)

3. Testing Floating Point:
   assert result == pytest.approx(expected_value)
   assert result == pytest.approx(expected_value, abs=0.01)

4. Parametrized Tests:
   @pytest.mark.parametrize("input,expected", [
       (value1, result1),
       (value2, result2),
   ])
   def test_something(input, expected):
       assert function(input) == expected

5. Testing Object Properties:
   account = BankAccount("ACC123", 100)
   assert account.balance == 100
   assert account.account_number == "ACC123"

CHECKLIST:
[ ] All test functions start with test_
[ ] Used descriptive test names
[ ] Followed AAA pattern (Arrange, Act, Assert)
[ ] Tested both success and failure cases
[ ] Used pytest.raises for exceptions
[ ] Used pytest.approx for floats
[ ] Wrote parametrized tests where appropriate
[ ] Each test is independent (doesn't depend on other tests)
"""

if __name__ == '__main__':
    print("=" * 70)
    print("TESTING EXERCISE 1: Basic Testing")
    print("=" * 70)
    print("\nTo run your tests:")
    print("  pytest exercises/04_testing/exercise_1_basic_testing.py -v")
    print("\nTo run a specific test class:")
    print("  pytest exercises/04_testing/exercise_1_basic_testing.py::TestCalculateDiscount -v")
    print("\nTo see detailed output:")
    print("  pytest exercises/04_testing/exercise_1_basic_testing.py -v -s")
    print("\n" + "=" * 70)
