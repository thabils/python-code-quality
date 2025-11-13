"""
Exercise 2: Single Responsibility Principle (SRP)

Task: Refactor classes that violate the Single Responsibility Principle
by breaking them into focused, single-purpose classes.

Difficulty: Intermediate to Advanced

Learning Objectives:
- Recognize when a class has too many responsibilities
- Practice separating concerns
- Create focused, maintainable classes
"""

from typing import List, Dict, Optional

# ============================================================================
# Exercise 2.1: God Class - User with Too Many Responsibilities
# ============================================================================

class User:
    """
    This class violates SRP - it does TOO MUCH!

    Current responsibilities:
    1. User data management
    2. Database operations
    3. Email sending
    4. Authentication
    5. Validation
    6. Logging

    TODO: Refactor this into multiple classes:
    - User: Just user data and simple behavior
    - UserRepository: Database operations
    - EmailService: Email operations
    - AuthenticationService: Authentication logic
    - UserValidator: Validation logic
    """

    def __init__(self, user_id: int, username: str, email: str, password: str):
        self.id = user_id
        self.username = username
        self.email = email
        self.password = password
        self.is_active = True

    def save_to_database(self):
        """Database responsibility - should be in UserRepository."""
        print(f"Saving user {self.username} to database...")
        # Database logic here

    def delete_from_database(self):
        """Database responsibility - should be in UserRepository."""
        print(f"Deleting user {self.username} from database...")
        # Database logic here

    def send_welcome_email(self):
        """Email responsibility - should be in EmailService."""
        print(f"Sending welcome email to {self.email}")
        # Email sending logic

    def send_password_reset_email(self):
        """Email responsibility - should be in EmailService."""
        print(f"Sending password reset email to {self.email}")
        # Email sending logic

    def authenticate(self, password: str) -> bool:
        """Authentication responsibility - should be in AuthenticationService."""
        return self.password == password

    def validate_email(self) -> bool:
        """Validation responsibility - should be in UserValidator."""
        return '@' in self.email and '.' in self.email

    def validate_password_strength(self) -> bool:
        """Validation responsibility - should be in UserValidator."""
        return len(self.password) >= 8

    def log_activity(self, action: str):
        """Logging responsibility - could be in LoggingService."""
        print(f"User {self.username} performed: {action}")


"""
TODO: Refactor the User class above into these separate classes:

1. User - Only user data and simple getters/properties
class User:
    def __init__(self, user_id: int, username: str, email: str):
        ...

2. UserRepository - Database operations
class UserRepository:
    def save(self, user: User):
        ...
    def delete(self, user_id: int):
        ...
    def find_by_id(self, user_id: int) -> Optional[User]:
        ...

3. EmailService - Email operations
class EmailService:
    def send_welcome_email(self, user: User):
        ...
    def send_password_reset_email(self, user: User):
        ...

4. UserValidator - Validation logic
class UserValidator:
    def is_valid_email(self, email: str) -> bool:
        ...
    def is_strong_password(self, password: str) -> bool:
        ...

5. AuthenticationService - Authentication
class AuthenticationService:
    def authenticate(self, username: str, password: str) -> bool:
        ...
"""

# TODO: Write your refactored classes here


# ============================================================================
# Exercise 2.2: Order Class with Multiple Responsibilities
# ============================================================================

class Order:
    """
    This class handles too many concerns!

    Current responsibilities:
    1. Order data
    2. Price calculations
    3. Discount logic
    4. Payment processing
    5. Email notifications
    6. PDF generation

    TODO: Separate into:
    - Order: Just order data
    - PriceCalculator: Calculate prices, discounts, tax
    - PaymentProcessor: Handle payments
    - OrderNotificationService: Send emails
    - OrderReportGenerator: Generate PDFs
    """

    def __init__(self, order_id: int, customer_name: str):
        self.id = order_id
        self.customer_name = customer_name
        self.items: List[Dict] = []
        self.status = "pending"

    def add_item(self, item_name: str, price: float, quantity: int):
        """Order data responsibility - OK in Order class."""
        self.items.append({
            'name': item_name,
            'price': price,
            'quantity': quantity
        })

    def calculate_subtotal(self) -> float:
        """Price calculation - should be in PriceCalculator."""
        return sum(item['price'] * item['quantity'] for item in self.items)

    def calculate_discount(self, discount_code: str) -> float:
        """Discount logic - should be in PriceCalculator."""
        subtotal = self.calculate_subtotal()
        if discount_code == "SAVE10":
            return subtotal * 0.1
        return 0

    def calculate_tax(self) -> float:
        """Tax calculation - should be in PriceCalculator."""
        return self.calculate_subtotal() * 0.1

    def calculate_total(self, discount_code: str = "") -> float:
        """Price calculation - should be in PriceCalculator."""
        subtotal = self.calculate_subtotal()
        discount = self.calculate_discount(discount_code)
        tax = self.calculate_tax()
        return subtotal - discount + tax

    def process_payment(self, payment_method: str, amount: float) -> bool:
        """Payment processing - should be in PaymentProcessor."""
        print(f"Processing ${amount} payment via {payment_method}")
        self.status = "paid"
        return True

    def send_confirmation_email(self):
        """Email sending - should be in OrderNotificationService."""
        print(f"Sending order confirmation to {self.customer_name}")

    def send_shipping_notification(self):
        """Email sending - should be in OrderNotificationService."""
        print(f"Sending shipping notification to {self.customer_name}")

    def generate_invoice_pdf(self) -> str:
        """PDF generation - should be in OrderReportGenerator."""
        return f"Invoice PDF for order {self.id}"

    def generate_receipt_pdf(self) -> str:
        """PDF generation - should be in OrderReportGenerator."""
        return f"Receipt PDF for order {self.id}"


"""
TODO: Refactor the Order class into separate classes for each responsibility.

Hint: Structure should be:
- Order: Basic order data and item management
- PriceCalculator: All pricing, discount, tax calculations
- PaymentProcessor: Payment processing
- OrderNotificationService: Email notifications
- OrderReportGenerator: PDF generation
"""

# TODO: Write your refactored classes here


# ============================================================================
# Exercise 2.3: Identify Responsibilities
# ============================================================================

class BlogPost:
    """
    Analyze this class and identify its responsibilities.

    TODO: List all the responsibilities you can identify,
    then suggest how to split them into separate classes.
    """

    def __init__(self, title: str, content: str, author: str):
        self.title = title
        self.content = content
        self.author = author
        self.created_at = None
        self.comments: List[str] = []
        self.tags: List[str] = []

    def save_to_database(self):
        """Save post to database."""
        print(f"Saving post '{self.title}' to database")

    def load_from_database(self, post_id: int):
        """Load post from database."""
        print(f"Loading post {post_id} from database")

    def add_comment(self, comment: str):
        """Add a comment to the post."""
        self.comments.append(comment)

    def remove_comment(self, comment: str):
        """Remove a comment from the post."""
        self.comments.remove(comment)

    def add_tag(self, tag: str):
        """Add a tag to the post."""
        self.tags.append(tag)

    def format_as_html(self) -> str:
        """Format post as HTML."""
        return f"<h1>{self.title}</h1><p>{self.content}</p>"

    def format_as_markdown(self) -> str:
        """Format post as Markdown."""
        return f"# {self.title}\n\n{self.content}"

    def send_to_subscribers(self):
        """Send post to email subscribers."""
        print(f"Sending '{self.title}' to subscribers")

    def validate_content(self) -> bool:
        """Validate post content."""
        return len(self.content) > 0 and len(self.title) > 0

    def calculate_reading_time(self) -> int:
        """Calculate estimated reading time."""
        word_count = len(self.content.split())
        return word_count // 200  # Assume 200 words per minute


"""
TODO: Answer these questions:

1. List all responsibilities in the BlogPost class:
   -
   -
   -
   -

2. How would you split this class? Suggest new class names:
   -
   -
   -
   -

3. Which methods would go in each new class?
   BlogPost:
   -

   [New Class Name]:
   -

   [New Class Name]:
   -

"""

# TODO: Write your answers as comments above, then implement the refactoring


# ============================================================================
# Tests and Guidelines
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("SINGLE RESPONSIBILITY PRINCIPLE - Exercise Guidelines")
    print("=" * 70)

    print("""
The Single Responsibility Principle states:
"A class should have one, and only one, reason to change."

Common Signs of SRP Violations:
  ✗ Class has methods for database, email, validation, logging, etc.
  ✗ Class name contains "Manager", "Handler", "Service" without focus
  ✗ Methods seem unrelated to each other
  ✗ Class is difficult to name because it does too much
  ✗ Class has many dependencies
  ✗ Changes in one area break unrelated functionality

How to Refactor:
  1. Identify all responsibilities
  2. Group related methods
  3. Create new classes for each responsibility
  4. Keep the original class focused on core data/behavior
  5. Use composition to connect the classes

Example Pattern:
  Original:
    class User:
        save_to_database()
        send_email()
        validate()

  Refactored:
    class User:  # Just user data
        ...

    class UserRepository:  # Database operations
        save(user)

    class EmailService:  # Email operations
        send(user)

    class UserValidator:  # Validation
        validate(user)

Benefits:
  ✓ Easier to understand and maintain
  ✓ Easier to test
  ✓ Changes don't cascade
  ✓ Better code reuse
  ✓ More flexible and extensible
""")

    print("\n" + "=" * 70)
    print("TODO Checklist:")
    print("=" * 70)
    print("""
[ ] Exercise 2.1: Refactor User class into 5 focused classes
[ ] Exercise 2.2: Refactor Order class into 5 focused classes
[ ] Exercise 2.3: Analyze BlogPost and implement refactoring
[ ] Test your refactored classes
[ ] Verify each class has a single, clear responsibility
""")
