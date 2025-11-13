"""
SOLUTION: Exercise 2 - Fixtures and Mocking

This file contains complete solutions demonstrating:
- Creating and using fixtures
- Setup and teardown
- Mocking with unittest.mock
- Using @patch decorator
- Complex mocking scenarios
"""

import pytest
from unittest.mock import Mock, patch, call
from typing import List, Optional
from dataclasses import dataclass


# ============================================================================
# Code (same as exercise)
# ============================================================================

@dataclass
class Book:
    title: str
    author: str
    isbn: str
    price: float


class BookDatabase:
    def __init__(self):
        self.books = {}

    def add_book(self, book: Book):
        self.books[book.isbn] = book

    def get_book(self, isbn: str) -> Optional[Book]:
        return self.books.get(isbn)

    def get_all_books(self) -> List[Book]:
        return list(self.books.values())


class EmailService:
    def send_email(self, to: str, subject: str, body: str) -> bool:
        print(f"Sending email to {to}: {subject}")
        return True


class BookStore:
    def __init__(self, database: BookDatabase, email_service: EmailService):
        self.database = database
        self.email_service = email_service

    def add_book(self, book: Book):
        self.database.add_book(book)

    def purchase_book(self, isbn: str, customer_email: str) -> bool:
        book = self.database.get_book(isbn)
        if not book:
            return False
        self.email_service.send_email(
            to=customer_email,
            subject="Book Purchase Confirmation",
            body=f"Thank you for purchasing {book.title}!"
        )
        return True

    def get_total_inventory_value(self) -> float:
        return sum(book.price for book in self.database.get_all_books())


# ============================================================================
# Solution 2.1: Basic Fixtures
# ============================================================================

@pytest.fixture
def sample_book():
    """Provide a sample book for testing."""
    return Book(
        title="Python Testing Guide",
        author="Jane Smith",
        isbn="978-0-123456-78-9",
        price=29.99
    )


@pytest.fixture
def another_book():
    """Provide another sample book."""
    return Book(
        title="Clean Code",
        author="Robert Martin",
        isbn="978-0-132350-88-4",
        price=39.99
    )


@pytest.fixture
def book_database():
    """Provide an empty book database."""
    return BookDatabase()


@pytest.fixture
def email_service():
    """Provide an email service."""
    return EmailService()


@pytest.fixture
def book_store(book_database, email_service):
    """Provide a book store with dependencies."""
    return BookStore(book_database, email_service)


class TestWithBasicFixtures:
    """Solution for basic fixture tests."""

    def test_sample_book_is_valid(self, sample_book):
        """Test that sample_book fixture provides a valid book."""
        assert sample_book.title == "Python Testing Guide"
        assert sample_book.author == "Jane Smith"
        assert sample_book.isbn == "978-0-123456-78-9"
        assert sample_book.price == 29.99

    def test_book_database_starts_empty(self, book_database):
        """Test that new database is empty."""
        assert len(book_database.get_all_books()) == 0

    def test_add_book_to_database(self, book_database, sample_book):
        """Test adding a book to database."""
        # Arrange - fixtures provide database and book
        # Act
        book_database.add_book(sample_book)

        # Assert
        assert len(book_database.get_all_books()) == 1
        retrieved = book_database.get_book(sample_book.isbn)
        assert retrieved == sample_book

    def test_get_book_from_database(self, book_database, sample_book):
        """Test retrieving a book by ISBN."""
        book_database.add_book(sample_book)

        retrieved = book_database.get_book("978-0-123456-78-9")

        assert retrieved is not None
        assert retrieved.title == "Python Testing Guide"

    def test_get_nonexistent_book(self, book_database):
        """Test getting a book that doesn't exist."""
        result = book_database.get_book("invalid-isbn")
        assert result is None


# ============================================================================
# Solution 2.2: Fixture with Setup and Teardown
# ============================================================================

@pytest.fixture
def database_with_books():
    """Fixture with setup and teardown."""
    # Setup - create database and add books
    print("\n[SETUP] Creating database with books")
    database = BookDatabase()

    books = [
        Book("Book 1", "Author 1", "ISBN-001", 10.00),
        Book("Book 2", "Author 2", "ISBN-002", 20.00),
        Book("Book 3", "Author 3", "ISBN-003", 30.00),
    ]

    for book in books:
        database.add_book(book)

    yield database  # Provide to test

    # Teardown - cleanup
    print("[TEARDOWN] Cleaning up database")
    # In real scenario: close connections, delete test data, etc.


class TestWithSetupTeardown:
    """Solution for setup/teardown tests."""

    def test_database_has_books(self, database_with_books):
        """Test that database has 3 books."""
        books = database_with_books.get_all_books()
        assert len(books) == 3

    def test_total_value_calculation(self, database_with_books):
        """Test calculating total inventory value."""
        email_service = EmailService()
        store = BookStore(database_with_books, email_service)

        total = store.get_total_inventory_value()

        # 10 + 20 + 30 = 60
        assert total == pytest.approx(60.00)

    def test_books_are_retrievable(self, database_with_books):
        """Test that all books can be retrieved."""
        book1 = database_with_books.get_book("ISBN-001")
        book2 = database_with_books.get_book("ISBN-002")
        book3 = database_with_books.get_book("ISBN-003")

        assert book1 is not None
        assert book2 is not None
        assert book3 is not None


# ============================================================================
# Solution 2.3: Mocking Basics
# ============================================================================

class TestMockingBasics:
    """Solution for basic mocking."""

    def test_purchase_book_sends_email(self, sample_book):
        """Test purchase without sending real email."""
        # Arrange - Create mock email service
        mock_email = Mock()
        mock_email.send_email.return_value = True

        database = BookDatabase()
        database.add_book(sample_book)

        store = BookStore(database, mock_email)

        # Act - Purchase book
        result = store.purchase_book(sample_book.isbn, "customer@example.com")

        # Assert
        assert result is True
        mock_email.send_email.assert_called_once()

    def test_purchase_book_with_invalid_isbn(self):
        """Test purchasing non-existent book."""
        mock_email = Mock()
        database = BookDatabase()
        store = BookStore(database, mock_email)

        result = store.purchase_book("invalid-isbn", "customer@example.com")

        assert result is False
        mock_email.send_email.assert_not_called()

    def test_email_service_called_with_correct_arguments(self, sample_book):
        """Verify mock was called with specific arguments."""
        mock_email = Mock()
        database = BookDatabase()
        database.add_book(sample_book)
        store = BookStore(database, mock_email)

        store.purchase_book(sample_book.isbn, "customer@example.com")

        # Verify exact arguments
        mock_email.send_email.assert_called_once_with(
            to="customer@example.com",
            subject="Book Purchase Confirmation",
            body=f"Thank you for purchasing {sample_book.title}!"
        )

    def test_multiple_purchases(self, sample_book, another_book):
        """Test multiple purchases."""
        mock_email = Mock()
        database = BookDatabase()
        database.add_book(sample_book)
        database.add_book(another_book)
        store = BookStore(database, mock_email)

        store.purchase_book(sample_book.isbn, "customer1@example.com")
        store.purchase_book(another_book.isbn, "customer2@example.com")

        # Verify called twice
        assert mock_email.send_email.call_count == 2


# ============================================================================
# Solution 2.4: Using patch decorator
# ============================================================================

import requests

def fetch_book_price(isbn: str) -> float:
    """Fetch book price from external API."""
    response = requests.get(f"https://api.bookstore.com/price/{isbn}")
    return response.json()['price']


class TestPatching:
    """Solution for patching tests."""

    @patch('requests.get')
    def test_fetch_book_price_with_patch(self, mock_get):
        """Test fetch_book_price without making real HTTP request."""
        # Configure mock response
        mock_response = Mock()
        mock_response.json.return_value = {'price': 29.99}
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        # Call the function
        price = fetch_book_price("978-0-123456-78-9")

        # Verify results
        assert price == 29.99

        # Verify the mock was called correctly
        mock_get.assert_called_once_with(
            'https://api.bookstore.com/price/978-0-123456-78-9'
        )

    @patch('requests.get')
    def test_fetch_book_price_api_error(self, mock_get):
        """Test handling API errors."""
        # Mock an API error
        mock_get.side_effect = requests.RequestException("API Error")

        # Test that exception is raised
        with pytest.raises(requests.RequestException):
            fetch_book_price("978-0-123456-78-9")


# ============================================================================
# Solution 2.5: Complex Mocking Scenario
# ============================================================================

class PaymentGateway:
    """External payment gateway."""

    def process_payment(self, amount: float, card_number: str) -> dict:
        return {'success': True, 'transaction_id': 'TXN123'}


class OrderService:
    """Service for processing orders."""

    def __init__(self, payment_gateway: PaymentGateway, email_service: EmailService):
        self.payment_gateway = payment_gateway
        self.email_service = email_service

    def process_order(self, amount: float, card_number: str, email: str) -> bool:
        result = self.payment_gateway.process_payment(amount, card_number)

        if not result['success']:
            return False

        self.email_service.send_email(
            to=email,
            subject="Order Confirmation",
            body=f"Order confirmed. Transaction: {result['transaction_id']}"
        )

        return True


class TestComplexMocking:
    """Solution for complex mocking scenarios."""

    def test_successful_order_processing(self):
        """Test order with successful payment."""
        # Create mocks
        mock_payment = Mock()
        mock_payment.process_payment.return_value = {
            'success': True,
            'transaction_id': 'TXN12345'
        }

        mock_email = Mock()
        mock_email.send_email.return_value = True

        # Create service with mocks
        service = OrderService(mock_payment, mock_email)

        # Process order
        result = service.process_order(100.00, "1234-5678", "user@example.com")

        # Verify result
        assert result is True

        # Verify payment was processed
        mock_payment.process_payment.assert_called_once_with(100.00, "1234-5678")

        # Verify email was sent
        mock_email.send_email.assert_called_once()

    def test_failed_payment(self):
        """Test order with failed payment."""
        # Mock failed payment
        mock_payment = Mock()
        mock_payment.process_payment.return_value = {
            'success': False,
            'transaction_id': None
        }

        mock_email = Mock()

        service = OrderService(mock_payment, mock_email)

        # Process order
        result = service.process_order(100.00, "1234-5678", "user@example.com")

        # Verify result
        assert result is False

        # Email should NOT be sent
        mock_email.send_email.assert_not_called()

    def test_verify_transaction_id_in_email(self):
        """Test that transaction ID is included in email."""
        transaction_id = "TXN-ABC-123"

        mock_payment = Mock()
        mock_payment.process_payment.return_value = {
            'success': True,
            'transaction_id': transaction_id
        }

        mock_email = Mock()

        service = OrderService(mock_payment, mock_email)
        service.process_order(100.00, "1234-5678", "user@example.com")

        # Capture the call arguments
        call_args = mock_email.send_email.call_args

        # Verify transaction ID is in the email body
        email_body = call_args.kwargs['body']
        assert transaction_id in email_body

    def test_multiple_orders(self):
        """Test processing multiple orders."""
        mock_payment = Mock()
        mock_payment.process_payment.side_effect = [
            {'success': True, 'transaction_id': 'TXN001'},
            {'success': True, 'transaction_id': 'TXN002'},
            {'success': False, 'transaction_id': None},
        ]

        mock_email = Mock()

        service = OrderService(mock_payment, mock_email)

        # Process three orders
        result1 = service.process_order(100, "1234", "user1@example.com")
        result2 = service.process_order(200, "5678", "user2@example.com")
        result3 = service.process_order(300, "9012", "user3@example.com")

        # Verify results
        assert result1 is True
        assert result2 is True
        assert result3 is False

        # Email should be sent twice (not for failed payment)
        assert mock_email.send_email.call_count == 2


# ============================================================================
# Additional Advanced Examples
# ============================================================================

class TestAdvancedMocking:
    """Additional advanced mocking examples."""

    def test_mock_with_side_effect_function(self):
        """Test using a function as side effect."""
        def custom_email_logic(to, subject, body):
            # Custom logic for testing
            return "@example.com" in to

        mock_email = Mock()
        mock_email.send_email.side_effect = custom_email_logic

        # Valid email
        result1 = mock_email.send_email("user@example.com", "Test", "Body")
        assert result1 is True

        # Invalid email
        result2 = mock_email.send_email("user@other.com", "Test", "Body")
        assert result2 is False

    def test_mock_method_chaining(self, sample_book):
        """Test mocking method chaining."""
        mock_database = Mock()
        mock_database.get_book.return_value.get_price.return_value = 29.99

        # This would work with method chaining
        # price = database.get_book(isbn).get_price()

    def test_verify_call_order(self):
        """Test that methods are called in specific order."""
        mock_service = Mock()

        # Make calls in specific order
        mock_service.start()
        mock_service.process()
        mock_service.stop()

        # Verify order
        expected_calls = [
            call.start(),
            call.process(),
            call.stop()
        ]
        assert mock_service.mock_calls == expected_calls


# ============================================================================
# Run Examples
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("SOLUTION: Fixtures and Mocking")
    print("=" * 70)
    print("\nTo run these tests:")
    print("  pytest solutions/04_testing/solution_2_fixtures_and_mocking.py -v")
    print("\nTo see setup/teardown:")
    print("  pytest solutions/04_testing/solution_2_fixtures_and_mocking.py -v -s")
    print("\nKey Learnings:")
    print("=" * 70)
    print("""
1. Fixtures:
   - Use @pytest.fixture to create reusable test data
   - Fixtures can depend on other fixtures
   - Use yield for setup/teardown pattern

2. Fixture Scopes:
   - function (default): Run for each test
   - module: Run once per module
   - session: Run once per test session

3. Mocking Basics:
   - Mock() creates a mock object
   - Configure return values with .return_value
   - Verify calls with .assert_called_once()

4. Mock Assertions:
   - assert_called_once()
   - assert_called_with(args)
   - assert_not_called()
   - call_count property

5. @patch Decorator:
   - Patches imports in the module under test
   - Use @patch('module.Class') syntax
   - Patched object passed as test parameter

6. Side Effects:
   - .side_effect with list for multiple return values
   - .side_effect with exception for errors
   - .side_effect with function for custom logic

7. Best Practices:
   - Mock external dependencies (APIs, databases, emails)
   - Don't mock the code you're testing
   - Use fixtures for common test data
   - Keep mocks simple and focused
""")
