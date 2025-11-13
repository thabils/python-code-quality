"""
SOLUTION: Exercise 1 - Basic Testing

This file contains complete solutions for all basic testing exercises.
Compare your solutions with these to learn from any differences.
"""

import pytest

# ============================================================================
# Functions and Classes (same as exercise)
# ============================================================================

def calculate_discount(price: float, discount_percent: float) -> float:
    """Calculate the price after applying a discount."""
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    if price < 0:
        raise ValueError("Price cannot be negative")
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount


def is_valid_email(email: str) -> bool:
    """Check if an email address is valid."""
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
    """Simple bank account."""

    def __init__(self, account_number: str, initial_balance: float = 0):
        self.account_number = account_number
        self._balance = initial_balance
        self.transaction_history = []

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self.transaction_history.append(f"Deposit: +${amount:.2f}")

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self.transaction_history.append(f"Withdrawal: -${amount:.2f}")

    def transfer(self, other_account: 'BankAccount', amount: float):
        self.withdraw(amount)
        other_account.deposit(amount)


# ============================================================================
# Solution 1.1: Test calculate_discount function
# ============================================================================

class TestCalculateDiscount:
    """Complete solution for testing calculate_discount."""

    def test_calculate_discount_normal_case(self):
        """Test with normal discount."""
        # Arrange
        price = 100
        discount = 10

        # Act
        result = calculate_discount(price, discount)

        # Assert
        assert result == 90

    def test_calculate_discount_zero_percent(self):
        """Test with 0% discount."""
        result = calculate_discount(100, 0)
        assert result == 100

    def test_calculate_discount_hundred_percent(self):
        """Test with 100% discount."""
        result = calculate_discount(100, 100)
        assert result == 0

    def test_calculate_discount_invalid_high_percentage(self):
        """Test that discount > 100 raises ValueError."""
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            calculate_discount(100, 150)

    def test_calculate_discount_negative_percentage(self):
        """Test that negative discount raises ValueError."""
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            calculate_discount(100, -10)

    def test_calculate_discount_negative_price(self):
        """Test that negative price raises ValueError."""
        with pytest.raises(ValueError, match="Price cannot be negative"):
            calculate_discount(-100, 10)

    def test_calculate_discount_with_floats(self):
        """Test with floating point numbers."""
        result = calculate_discount(99.99, 15)
        assert result == pytest.approx(84.99, abs=0.01)


# ============================================================================
# Solution 1.2: Test is_valid_email function
# ============================================================================

class TestIsValidEmail:
    """Complete solution for testing email validation."""

    def test_valid_email(self):
        """Test with a valid email."""
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("alice.smith@company.co.uk") is True

    def test_email_without_at_symbol(self):
        """Test email without @."""
        assert is_valid_email("userexample.com") is False

    def test_email_without_dot_in_domain(self):
        """Test email without . in domain."""
        assert is_valid_email("user@example") is False

    def test_email_with_multiple_at_symbols(self):
        """Test email with multiple @."""
        assert is_valid_email("user@@example.com") is False
        assert is_valid_email("us@er@example.com") is False

    def test_empty_email(self):
        """Test with empty string."""
        assert is_valid_email("") is False

    def test_email_without_username(self):
        """Test email without username part."""
        assert is_valid_email("@example.com") is False

    def test_email_without_domain(self):
        """Test email without domain part."""
        assert is_valid_email("user@") is False


# ============================================================================
# Solution 1.3: Test BankAccount class
# ============================================================================

class TestBankAccount:
    """Complete solution for testing BankAccount."""

    def test_account_initialization(self):
        """Test creating account with initial balance."""
        account = BankAccount("ACC123", 100)

        assert account.account_number == "ACC123"
        assert account.balance == 100
        assert len(account.transaction_history) == 0

    def test_account_initialization_default_balance(self):
        """Test creating account with default balance."""
        account = BankAccount("ACC456")
        assert account.balance == 0

    def test_deposit_increases_balance(self):
        """Test that deposit increases balance."""
        # Arrange
        account = BankAccount("ACC123", 100)

        # Act
        account.deposit(50)

        # Assert
        assert account.balance == 150

    def test_withdraw_decreases_balance(self):
        """Test that withdrawal decreases balance."""
        account = BankAccount("ACC123", 100)
        account.withdraw(30)
        assert account.balance == 70

    def test_withdraw_insufficient_funds(self):
        """Test that withdrawing more than balance raises error."""
        account = BankAccount("ACC123", 100)

        with pytest.raises(ValueError, match="Insufficient funds"):
            account.withdraw(150)

    def test_negative_deposit_raises_error(self):
        """Test that negative deposit raises ValueError."""
        account = BankAccount("ACC123", 100)

        with pytest.raises(ValueError, match="Deposit amount must be positive"):
            account.deposit(-50)

    def test_zero_deposit_raises_error(self):
        """Test that zero deposit raises ValueError."""
        account = BankAccount("ACC123", 100)

        with pytest.raises(ValueError, match="Deposit amount must be positive"):
            account.deposit(0)

    def test_negative_withdrawal_raises_error(self):
        """Test that negative withdrawal raises ValueError."""
        account = BankAccount("ACC123", 100)

        with pytest.raises(ValueError, match="Withdrawal amount must be positive"):
            account.withdraw(-50)

    def test_transfer_between_accounts(self):
        """Test transferring money between two accounts."""
        # Arrange
        account1 = BankAccount("ACC123", 100)
        account2 = BankAccount("ACC456", 50)

        # Act
        account1.transfer(account2, 30)

        # Assert
        assert account1.balance == 70
        assert account2.balance == 80

    def test_transaction_history(self):
        """Test that transactions are recorded in history."""
        account = BankAccount("ACC123", 100)

        account.deposit(50)
        account.withdraw(20)

        assert len(account.transaction_history) == 2
        assert "Deposit: +$50.00" in account.transaction_history[0]
        assert "Withdrawal: -$20.00" in account.transaction_history[1]


# ============================================================================
# Solution 1.4: Floating Point Tests
# ============================================================================

def calculate_interest(principal: float, rate: float, years: int) -> float:
    """Calculate compound interest."""
    return principal * ((1 + rate) ** years)


class TestFloatingPoint:
    """Solution for floating point testing."""

    def test_calculate_interest(self):
        """Test interest calculation with pytest.approx."""
        result = calculate_interest(1000, 0.05, 3)
        assert result == pytest.approx(1157.625)

    def test_calculate_interest_with_tolerance(self):
        """Test with custom tolerance."""
        result = calculate_interest(1000, 0.05, 3)
        assert result == pytest.approx(1157.63, abs=0.01)

    def test_discount_with_floats(self):
        """Test discount calculation with floats."""
        result = calculate_discount(29.99, 15)
        assert result == pytest.approx(25.49, abs=0.01)


# ============================================================================
# Solution 1.5: Parametrized Tests
# ============================================================================

class TestParametrizedExamples:
    """Solution for parametrized tests."""

    @pytest.mark.parametrize("price,discount,expected", [
        (100, 10, 90),
        (100, 0, 100),
        (100, 100, 0),
        (50, 20, 40),
        (200, 25, 150),
    ], ids=["10_percent", "zero_discount", "full_discount", "20_percent", "25_percent"])
    def test_discount_multiple_cases(self, price, discount, expected):
        """Test discount with multiple cases using parametrize."""
        result = calculate_discount(price, discount)
        assert result == pytest.approx(expected)

    @pytest.mark.parametrize("email,is_valid", [
        ("user@example.com", True),
        ("alice@company.co.uk", True),
        ("invalid", False),
        ("@example.com", False),
        ("user@", False),
        ("user@@example.com", False),
        ("", False),
    ], ids=["valid1", "valid2", "no_at", "no_user", "no_domain", "double_at", "empty"])
    def test_email_validation_multiple_cases(self, email, is_valid):
        """Test email validation with multiple cases."""
        assert is_valid_email(email) == is_valid

    @pytest.mark.parametrize("initial,deposit,withdraw,expected", [
        (100, 50, 30, 120),
        (0, 100, 50, 50),
        (1000, 500, 1000, 500),
    ])
    def test_bank_operations(self, initial, deposit, withdraw, expected):
        """Test bank account operations with multiple scenarios."""
        account = BankAccount("ACC123", initial)
        account.deposit(deposit)
        account.withdraw(withdraw)
        assert account.balance == expected


# ============================================================================
# Run Tests
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("SOLUTION: Basic Testing")
    print("=" * 70)
    print("\nTo run these tests:")
    print("  pytest solutions/04_testing/solution_1_basic_testing.py -v")
    print("\nKey Learnings:")
    print("=" * 70)
    print("""
1. AAA Pattern:
   - Arrange: Set up test data
   - Act: Execute the function
   - Assert: Verify the result

2. Testing Exceptions:
   - Use pytest.raises() context manager
   - Can match error messages with match parameter

3. Floating Point:
   - Always use pytest.approx() for float comparisons
   - Can specify tolerance with abs or rel parameters

4. Parametrized Tests:
   - Use @pytest.mark.parametrize for multiple test cases
   - Use ids parameter for readable test names
   - Reduces code duplication

5. Test Independence:
   - Each test should be independent
   - Tests should not rely on execution order
   - Create fresh objects in each test

6. Good Test Names:
   - Describe what is being tested
   - Include expected behavior
   - Make failures easy to understand
""")
