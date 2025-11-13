"""
Object-Oriented Programming Examples

This file demonstrates OOP best practices, patterns, and when to use classes.
Study these examples to understand proper class structure and design.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Optional, Protocol
from datetime import datetime


# ============================================================================
# Example 1: When NOT to use a class
# ============================================================================

# BAD: Over-engineering with a class
class MathOperations:
    """This shouldn't be a class - just use functions!"""

    @staticmethod
    def add(a: float, b: float) -> float:
        return a + b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        return a * b


# GOOD: Simple functions are better
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


# ============================================================================
# Example 2: Single Responsibility Principle
# ============================================================================

# BAD: Multiple responsibilities in one class
class BadUser:
    """This class does too many things!"""

    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    def save_to_database(self):
        """Database responsibility"""
        print(f"Saving {self.name} to database")

    def send_welcome_email(self):
        """Email responsibility"""
        print(f"Sending email to {self.email}")

    def calculate_tax(self, income: float) -> float:
        """Business logic responsibility"""
        return income * 0.3


# GOOD: Separate responsibilities
class User:
    """Represents a user - only user data and related behavior."""

    def __init__(self, user_id: int, name: str, email: str):
        self.id = user_id
        self.name = name
        self.email = email
        self.created_at = datetime.now()

    def __repr__(self) -> str:
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"

    @property
    def display_name(self) -> str:
        """Get formatted display name."""
        return self.name.title()


class UserRepository:
    """Handles user persistence."""

    def __init__(self):
        self._storage: Dict[int, User] = {}

    def save(self, user: User) -> User:
        """Save user to database."""
        self._storage[user.id] = user
        print(f"Saved {user.name} to database")
        return user

    def find_by_id(self, user_id: int) -> Optional[User]:
        """Find user by ID."""
        return self._storage.get(user_id)

    def find_all(self) -> List[User]:
        """Get all users."""
        return list(self._storage.values())


class EmailService:
    """Handles email operations."""

    def send_welcome_email(self, user: User):
        """Send welcome email to user."""
        print(f"Sending welcome email to {user.email}")

    def send_password_reset(self, user: User):
        """Send password reset email."""
        print(f"Sending password reset to {user.email}")


class TaxCalculator:
    """Handles tax calculations."""

    TAX_RATE = 0.3

    def calculate_income_tax(self, income: float) -> float:
        """Calculate income tax."""
        return income * self.TAX_RATE


# ============================================================================
# Example 3: Using Dataclasses for Simple Data Containers
# ============================================================================

# BAD: Manual implementation of a simple data class
class ManualProduct:
    def __init__(self, name: str, price: float, sku: str):
        self.name = name
        self.price = price
        self.sku = sku

    def __repr__(self):
        return f"Product(name={self.name}, price={self.price}, sku={self.sku})"

    def __eq__(self, other):
        if not isinstance(other, ManualProduct):
            return False
        return (self.name == other.name and
                self.price == other.price and
                self.sku == other.sku)


# GOOD: Using dataclass - automatic __init__, __repr__, __eq__
@dataclass
class Product:
    """Product information."""
    name: str
    price: float
    sku: str
    in_stock: bool = True

    def __post_init__(self):
        """Validation after initialization."""
        if self.price < 0:
            raise ValueError("Price cannot be negative")


@dataclass
class OrderItem:
    """Item in an order."""
    product: Product
    quantity: int = 1

    @property
    def total_price(self) -> float:
        """Calculate total price for this item."""
        return self.product.price * self.quantity


# ============================================================================
# Example 4: Properties for Computed Values and Validation
# ============================================================================

class BankAccount:
    """Demonstrate properties with validation."""

    MINIMUM_BALANCE = 0
    OVERDRAFT_LIMIT = 1000

    def __init__(self, account_number: str, initial_balance: float = 0):
        self.account_number = account_number
        self._balance = initial_balance
        self._transactions: List[tuple] = []

    @property
    def balance(self) -> float:
        """Get current balance."""
        return self._balance

    @balance.setter
    def balance(self, amount: float):
        """Set balance with validation."""
        if amount < -self.OVERDRAFT_LIMIT:
            raise ValueError(f"Balance cannot go below {-self.OVERDRAFT_LIMIT}")
        self._balance = amount

    @property
    def is_overdrawn(self) -> bool:
        """Check if account is overdrawn."""
        return self._balance < 0

    @property
    def available_balance(self) -> float:
        """Calculate available balance including overdraft."""
        return self._balance + self.OVERDRAFT_LIMIT

    def deposit(self, amount: float):
        """Deposit money."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._transactions.append(('deposit', amount, datetime.now()))

    def withdraw(self, amount: float):
        """Withdraw money."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.available_balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._transactions.append(('withdrawal', amount, datetime.now()))

    def get_transaction_history(self) -> List[tuple]:
        """Get transaction history."""
        return self._transactions.copy()


# ============================================================================
# Example 5: Composition Over Inheritance
# ============================================================================

# BAD: Deep inheritance hierarchy
class BadAnimal:
    def move(self): pass


class BadMammal(BadAnimal):
    def breathe(self): pass


class BadDog(BadMammal):
    def bark(self): pass


# GOOD: Composition - more flexible
class MovementBehavior(ABC):
    """Abstract base for movement strategies."""

    @abstractmethod
    def move(self) -> str:
        pass


class Walker(MovementBehavior):
    def move(self) -> str:
        return "walking"


class Swimmer(MovementBehavior):
    def move(self) -> str:
        return "swimming"


class Flyer(MovementBehavior):
    def move(self) -> str:
        return "flying"


class SoundBehavior(ABC):
    """Abstract base for sound strategies."""

    @abstractmethod
    def make_sound(self) -> str:
        pass


class Barker(SoundBehavior):
    def make_sound(self) -> str:
        return "Woof!"


class Meower(SoundBehavior):
    def make_sound(self) -> str:
        return "Meow!"


class Quacker(SoundBehavior):
    def make_sound(self) -> str:
        return "Quack!"


class Animal:
    """Animal using composition."""

    def __init__(self, name: str, movement: MovementBehavior,
                 sound: SoundBehavior):
        self.name = name
        self._movement = movement
        self._sound = sound

    def move(self) -> str:
        return f"{self.name} is {self._movement.move()}"

    def make_sound(self) -> str:
        return f"{self.name} says: {self._sound.make_sound()}"

    def perform(self):
        print(self.move())
        print(self.make_sound())


# ============================================================================
# Example 6: Abstract Base Classes for Interfaces
# ============================================================================

class PaymentProcessor(ABC):
    """Abstract base class defining payment interface."""

    @abstractmethod
    def process_payment(self, amount: float, account: str) -> bool:
        """Process a payment."""
        pass

    @abstractmethod
    def refund(self, transaction_id: str) -> bool:
        """Refund a transaction."""
        pass

    @abstractmethod
    def get_transaction_fee(self, amount: float) -> float:
        """Calculate transaction fee."""
        pass


class StripePaymentProcessor(PaymentProcessor):
    """Stripe implementation."""

    FEE_PERCENTAGE = 0.029

    def process_payment(self, amount: float, account: str) -> bool:
        print(f"Processing ${amount:.2f} via Stripe for {account}")
        return True

    def refund(self, transaction_id: str) -> bool:
        print(f"Refunding transaction {transaction_id} via Stripe")
        return True

    def get_transaction_fee(self, amount: float) -> float:
        return amount * self.FEE_PERCENTAGE


class PayPalPaymentProcessor(PaymentProcessor):
    """PayPal implementation."""

    FEE_PERCENTAGE = 0.034

    def process_payment(self, amount: float, account: str) -> bool:
        print(f"Processing ${amount:.2f} via PayPal for {account}")
        return True

    def refund(self, transaction_id: str) -> bool:
        print(f"Refunding transaction {transaction_id} via PayPal")
        return True

    def get_transaction_fee(self, amount: float) -> float:
        return amount * self.FEE_PERCENTAGE


class PaymentService:
    """Service using dependency injection."""

    def __init__(self, processor: PaymentProcessor):
        self.processor = processor

    def charge_customer(self, amount: float, account: str) -> bool:
        """Charge customer using configured processor."""
        fee = self.processor.get_transaction_fee(amount)
        total = amount + fee
        print(f"Total charge: ${total:.2f} (includes ${fee:.2f} fee)")
        return self.processor.process_payment(total, account)


# ============================================================================
# Example 7: Magic Methods
# ============================================================================

class Money:
    """Demonstrate magic methods."""

    def __init__(self, amount: float, currency: str = "USD"):
        self.amount = amount
        self.currency = currency

    def __str__(self) -> str:
        """User-friendly string representation."""
        return f"{self.currency} ${self.amount:.2f}"

    def __repr__(self) -> str:
        """Developer-friendly representation."""
        return f"Money(amount={self.amount}, currency='{self.currency}')"

    def __eq__(self, other) -> bool:
        """Enable == comparison."""
        if not isinstance(other, Money):
            return False
        return (self.amount == other.amount and
                self.currency == other.currency)

    def __lt__(self, other) -> bool:
        """Enable < comparison."""
        if not isinstance(other, Money):
            raise TypeError("Can only compare Money objects")
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount < other.amount

    def __add__(self, other):
        """Enable + operator."""
        if not isinstance(other, Money):
            raise TypeError("Can only add Money to Money")
        if self.currency != other.currency:
            raise ValueError("Cannot add different currencies")
        return Money(self.amount + other.amount, self.currency)

    def __mul__(self, factor: float):
        """Enable * operator."""
        return Money(self.amount * factor, self.currency)

    def __bool__(self) -> bool:
        """Enable boolean conversion."""
        return self.amount != 0


# ============================================================================
# Example 8: Protocol (Structural Subtyping)
# ============================================================================

class Drawable(Protocol):
    """Protocol for drawable objects."""

    def draw(self) -> None:
        """Draw the object."""
        ...


class Circle:
    """Circle implementation."""

    def __init__(self, radius: float):
        self.radius = radius

    def draw(self) -> None:
        print(f"Drawing circle with radius {self.radius}")


class Rectangle:
    """Rectangle implementation."""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def draw(self) -> None:
        print(f"Drawing rectangle {self.width}x{self.height}")


def render_shapes(shapes: List[Drawable]) -> None:
    """Render multiple shapes."""
    for shape in shapes:
        shape.draw()


# ============================================================================
# Example 9: Factory Pattern
# ============================================================================

class NotificationSender(ABC):
    """Abstract notification sender."""

    @abstractmethod
    def send(self, message: str, recipient: str) -> bool:
        pass


class EmailNotificationSender(NotificationSender):
    def send(self, message: str, recipient: str) -> bool:
        print(f"Email to {recipient}: {message}")
        return True


class SMSNotificationSender(NotificationSender):
    def send(self, message: str, recipient: str) -> bool:
        print(f"SMS to {recipient}: {message}")
        return True


class PushNotificationSender(NotificationSender):
    def send(self, message: str, recipient: str) -> bool:
        print(f"Push notification to {recipient}: {message}")
        return True


class NotificationFactory:
    """Factory for creating notification senders."""

    _senders: Dict[str, type] = {
        'email': EmailNotificationSender,
        'sms': SMSNotificationSender,
        'push': PushNotificationSender,
    }

    @classmethod
    def create(cls, notification_type: str) -> NotificationSender:
        """Create a notification sender by type."""
        sender_class = cls._senders.get(notification_type.lower())
        if not sender_class:
            raise ValueError(f"Unknown notification type: {notification_type}")
        return sender_class()

    @classmethod
    def register_sender(cls, name: str, sender_class: type):
        """Register a new sender type."""
        cls._senders[name] = sender_class


# ============================================================================
# Example 10: Service Layer Pattern
# ============================================================================

class UserService:
    """Business logic for user operations."""

    def __init__(self, repository: UserRepository, email_service: EmailService):
        self.repository = repository
        self.email_service = email_service
        self._next_id = 1

    def register_user(self, name: str, email: str) -> User:
        """Register a new user."""
        # Validation
        if not self._is_valid_email(email):
            raise ValueError("Invalid email format")

        # Check for duplicates
        existing_users = self.repository.find_all()
        if any(u.email == email for u in existing_users):
            raise ValueError("Email already registered")

        # Create user
        user = User(self._next_id, name, email)
        self._next_id += 1

        # Save
        self.repository.save(user)

        # Send welcome email
        self.email_service.send_welcome_email(user)

        return user

    def _is_valid_email(self, email: str) -> bool:
        """Validate email format."""
        return '@' in email and '.' in email.split('@')[1]


# ============================================================================
# Main Execution
# ============================================================================

def main():
    print("=" * 70)
    print("OBJECT-ORIENTED PROGRAMMING EXAMPLES")
    print("=" * 70)

    # Example 1: Single Responsibility
    print("\n1. Single Responsibility Principle:")
    user = User(1, "Alice Smith", "alice@example.com")
    repo = UserRepository()
    email_service = EmailService()
    repo.save(user)
    email_service.send_welcome_email(user)

    # Example 2: Dataclasses
    print("\n2. Dataclasses:")
    product = Product("Python Book", 29.99, "BOOK-001")
    print(f"  {product}")

    # Example 3: Properties
    print("\n3. Properties:")
    account = BankAccount("ACC-001", 100)
    print(f"  Initial balance: ${account.balance:.2f}")
    account.deposit(50)
    print(f"  After deposit: ${account.balance:.2f}")
    print(f"  Is overdrawn: {account.is_overdrawn}")

    # Example 4: Composition
    print("\n4. Composition Over Inheritance:")
    dog = Animal("Rex", Walker(), Barker())
    dog.perform()
    duck = Animal("Donald", Swimmer(), Quacker())
    duck.perform()

    # Example 5: Abstract Base Classes
    print("\n5. Abstract Base Classes:")
    stripe = StripePaymentProcessor()
    payment_service = PaymentService(stripe)
    payment_service.charge_customer(100, "customer@example.com")

    # Example 6: Magic Methods
    print("\n6. Magic Methods:")
    price1 = Money(10.50)
    price2 = Money(20.00)
    total = price1 + price2
    print(f"  {price1} + {price2} = {total}")
    print(f"  {price1} < {price2}: {price1 < price2}")

    # Example 7: Protocols
    print("\n7. Protocols (Duck Typing):")
    shapes = [Circle(5), Rectangle(4, 6)]
    render_shapes(shapes)

    # Example 8: Factory Pattern
    print("\n8. Factory Pattern:")
    email_sender = NotificationFactory.create('email')
    email_sender.send("Hello!", "user@example.com")
    sms_sender = NotificationFactory.create('sms')
    sms_sender.send("Hello!", "+1234567890")

    # Example 9: Service Layer
    print("\n9. Service Layer:")
    user_service = UserService(UserRepository(), EmailService())
    new_user = user_service.register_user("Bob Johnson", "bob@example.com")
    print(f"  Registered: {new_user}")

    print("\n" + "=" * 70)
    print("All OOP examples completed!")
    print("=" * 70)


if __name__ == '__main__':
    main()
