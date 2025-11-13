"""
Exercise 2: Fixtures and Mocking

Task: Learn to use pytest fixtures and mock external dependencies.
Practice creating reusable test fixtures and isolating code with mocks.

Difficulty: Intermediate

To run:
    pip install pytest
    pytest exercises/04_testing/exercise_2_fixtures_and_mocking.py -v
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
from typing import List, Optional
from dataclasses import dataclass


# ============================================================================
# Code to Test
# ============================================================================

@dataclass
class Book:
    """Book entity."""
    title: str
    author: str
    isbn: str
    price: float


class BookDatabase:
    """Simulated database for books."""

    def __init__(self):
        self.books = {}

    def add_book(self, book: Book):
        """Add book to database."""
        self.books[book.isbn] = book

    def get_book(self, isbn: str) -> Optional[Book]:
        """Get book by ISBN."""
        return self.books.get(isbn)

    def get_all_books(self) -> List[Book]:
        """Get all books."""
        return list(self.books.values())


class EmailService:
    """Email service (would connect to real email server)."""

    def send_email(self, to: str, subject: str, body: str) -> bool:
        """Send email (would actually send in production)."""
        print(f"Sending email to {to}: {subject}")
        # In real code, this would connect to SMTP server
        return True


class BookStore:
    """Book store service."""

    def __init__(self, database: BookDatabase, email_service: EmailService):
        self.database = database
        self.email_service = email_service

    def add_book(self, book: Book):
        """Add book to store."""
        self.database.add_book(book)

    def purchase_book(self, isbn: str, customer_email: str) -> bool:
        """Purchase a book and send confirmation email."""
        book = self.database.get_book(isbn)

        if not book:
            return False

        # Send confirmation email
        self.email_service.send_email(
            to=customer_email,
            subject="Book Purchase Confirmation",
            body=f"Thank you for purchasing {book.title}!"
        )

        return True

    def get_total_inventory_value(self) -> float:
        """Calculate total value of all books."""
        return sum(book.price for book in self.database.get_all_books())


# ============================================================================
# Exercise 2.1: Create Basic Fixtures
# ============================================================================

"""
TODO: Create the following fixtures:

1. sample_book - Returns a Book instance
2. book_database - Returns an empty BookDatabase instance
3. email_service - Returns an EmailService instance
4. book_store - Returns a BookStore with database and email service

Hint: Use @pytest.fixture decorator
"""

# TODO: Create your fixtures here

# @pytest.fixture
# def sample_book():
#     """Provide a sample book for testing."""
#     pass  # Your implementation


# @pytest.fixture
# def book_database():
#     """Provide an empty book database."""
#     pass  # Your implementation


# @pytest.fixture
# def email_service():
#     """Provide an email service."""
#     pass  # Your implementation


# @pytest.fixture
# def book_store(book_database, email_service):
#     """Provide a book store with dependencies."""
#     pass  # Your implementation


class TestWithBasicFixtures:
    """
    TODO: Write tests using the fixtures you created above.

    Test requirements:
    1. Test that sample_book fixture provides a valid book
    2. Test that book_database starts empty
    3. Test adding a book to database
    4. Test getting a book from database
    """

    def test_sample_book_is_valid(self, sample_book):
        """TODO: Test that sample_book fixture works."""
        pass  # Your test here

    def test_book_database_starts_empty(self, book_database):
        """TODO: Test that new database is empty."""
        pass  # Your test here

    def test_add_book_to_database(self, book_database, sample_book):
        """TODO: Test adding a book to database."""
        pass  # Your test here

    def test_get_book_from_database(self, book_database, sample_book):
        """TODO: Test retrieving a book by ISBN."""
        pass  # Your test here


# ============================================================================
# Exercise 2.2: Fixture with Setup and Teardown
# ============================================================================

"""
TODO: Create a fixture that demonstrates setup and teardown.

Create a fixture called 'database_with_books' that:
1. Creates a BookDatabase
2. Adds 3 sample books to it
3. Yields the database
4. Prints a cleanup message (simulating teardown)

Hint: Use yield in the fixture
"""

# @pytest.fixture
# def database_with_books():
#     """Fixture with setup and teardown."""
#     # Setup
#     # TODO: Create database and add books
#
#     yield database  # Provide to test
#
#     # Teardown
#     # TODO: Add cleanup code


class TestWithSetupTeardown:
    """TODO: Write tests using the database_with_books fixture."""

    def test_database_has_books(self, database_with_books):
        """TODO: Test that database has 3 books."""
        pass  # Your test here

    def test_total_value_calculation(self, database_with_books):
        """TODO: Test calculating total inventory value."""
        pass  # Your test here


# ============================================================================
# Exercise 2.3: Mocking with unittest.mock
# ============================================================================

class TestMockingBasics:
    """
    TODO: Learn to use mocks to isolate code.

    Test requirements:
    1. Test purchase_book without sending real emails (mock EmailService)
    2. Verify the mock was called with correct arguments
    3. Test with mock returning different values
    """

    def test_purchase_book_sends_email(self):
        """
        TODO: Test purchase without sending real email.

        Steps:
        1. Create a mock EmailService
        2. Configure mock to return True
        3. Create BookStore with mock
        4. Add a book and purchase it
        5. Verify mock.send_email was called
        """
        # TODO: Your test here
        pass

    def test_purchase_book_with_invalid_isbn(self):
        """
        TODO: Test purchasing non-existent book.

        Should return False without calling email service.
        """
        # TODO: Your test here
        pass

    def test_email_service_called_with_correct_arguments(self):
        """
        TODO: Verify mock was called with specific arguments.

        Use: mock.send_email.assert_called_with(...)
        or: mock.send_email.assert_called_once_with(...)
        """
        # TODO: Your test here
        pass


# ============================================================================
# Exercise 2.4: Using patch decorator
# ============================================================================

# External function to test
import requests

def fetch_book_price(isbn: str) -> float:
    """Fetch book price from external API."""
    response = requests.get(f"https://api.bookstore.com/price/{isbn}")
    return response.json()['price']


class TestPatching:
    """
    TODO: Use @patch to mock external dependencies.

    Test requirements:
    1. Mock requests.get to avoid real HTTP calls
    2. Configure mock response
    3. Test the function behavior
    """

    def test_fetch_book_price_with_patch(self):
        """
        TODO: Test fetch_book_price without making real HTTP request.

        Hint:
        @patch('requests.get')
        def test_something(self, mock_get):
            mock_get.return_value.json.return_value = {'price': 29.99}
            # Your test here
        """
        # TODO: Your test here
        pass


# ============================================================================
# Exercise 2.5: Complex Mocking Scenario
# ============================================================================

class PaymentGateway:
    """External payment gateway."""

    def process_payment(self, amount: float, card_number: str) -> dict:
        """Process payment (would call external API)."""
        # In real code, this would call payment processor
        return {'success': True, 'transaction_id': 'TXN123'}


class OrderService:
    """Service for processing orders."""

    def __init__(self, payment_gateway: PaymentGateway, email_service: EmailService):
        self.payment_gateway = payment_gateway
        self.email_service = email_service

    def process_order(self, amount: float, card_number: str, email: str) -> bool:
        """Process an order: payment + email confirmation."""
        # Process payment
        result = self.payment_gateway.process_payment(amount, card_number)

        if not result['success']:
            return False

        # Send confirmation
        self.email_service.send_email(
            to=email,
            subject="Order Confirmation",
            body=f"Order confirmed. Transaction: {result['transaction_id']}"
        )

        return True


class TestComplexMocking:
    """
    TODO: Mock multiple dependencies in one test.

    Test requirements:
    1. Mock both PaymentGateway and EmailService
    2. Test successful order processing
    3. Test failed payment (payment gateway returns success=False)
    4. Verify both mocks were called correctly
    """

    def test_successful_order_processing(self):
        """
        TODO: Test order with successful payment.

        1. Create mock payment gateway (returns success=True)
        2. Create mock email service
        3. Test process_order
        4. Verify both services were called
        """
        # TODO: Your test here
        pass

    def test_failed_payment(self):
        """
        TODO: Test order with failed payment.

        1. Mock payment gateway to return success=False
        2. Email should NOT be sent
        3. Verify email service was not called
        """
        # TODO: Your test here
        pass

    def test_verify_transaction_id_in_email(self):
        """
        TODO: Test that transaction ID is included in email.

        Use mock to capture the email body and verify it contains
        the transaction ID.
        """
        # TODO: Your test here
        pass


# ============================================================================
# Guidelines and Hints
# ============================================================================

"""
FIXTURE HINTS:

1. Basic Fixture:
   @pytest.fixture
   def my_fixture():
       return SomeObject()

2. Fixture Using Other Fixtures:
   @pytest.fixture
   def complex_fixture(simple_fixture):
       return ComplexObject(simple_fixture)

3. Fixture with Cleanup:
   @pytest.fixture
   def resource():
       obj = create_resource()
       yield obj
       obj.cleanup()

MOCKING HINTS:

1. Create a Mock:
   mock_service = Mock()
   mock_service.method.return_value = "value"

2. Verify Mock Calls:
   mock_service.method.assert_called_once()
   mock_service.method.assert_called_with(arg1, arg2)
   mock_service.method.assert_not_called()

3. Using @patch:
   @patch('module.Class')
   def test_something(self, mock_class):
       mock_class.return_value.method.return_value = "value"

4. Mock Return Values:
   mock.return_value = "value"
   mock.side_effect = [value1, value2, value3]
   mock.side_effect = Exception("error")

CHECKLIST:
[ ] Created all required fixtures
[ ] Used fixtures in tests
[ ] Created fixture with setup and teardown
[ ] Mocked external dependencies
[ ] Used @patch decorator
[ ] Verified mock calls with assertions
[ ] Tested both success and failure cases
[ ] All tests are independent
"""

if __name__ == '__main__':
    print("=" * 70)
    print("TESTING EXERCISE 2: Fixtures and Mocking")
    print("=" * 70)
    print("\nTo run your tests:")
    print("  pytest exercises/04_testing/exercise_2_fixtures_and_mocking.py -v")
    print("\nTo see fixture setup/teardown:")
    print("  pytest exercises/04_testing/exercise_2_fixtures_and_mocking.py -v -s")
    print("\n" + "=" * 70)
