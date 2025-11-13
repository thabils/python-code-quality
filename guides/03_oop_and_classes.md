# Guide 3: OOP and Class Structure

**[← Previous: Naming Conventions](02_naming_conventions.md)** | **[Back to README](../README.md)** | **[Next: Testing →](04_testing.md)**

---

## When to Use Classes

Not everything needs to be a class! Python is multi-paradigm - it supports procedural, functional, and object-oriented programming.

### Use Classes When:
- You need to maintain state across multiple methods
- You have data and behavior that belong together
- You need multiple instances with similar behavior
- You're modeling real-world entities
- You need inheritance or polymorphism

### Don't Use Classes When:
- A simple function would suffice
- You only need stateless operations
- You're just grouping related functions (use a module instead)
- You're creating classes with only `__init__` and one method

## The Single Responsibility Principle (SRP)

**A class should have one, and only one, reason to change.**

**❌ BAD - Multiple responsibilities:**
```python
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def save_to_database(self):
        # Database logic
        pass

    def send_welcome_email(self):
        # Email logic
        pass

    def generate_report(self):
        # Reporting logic
        pass

    def validate_email(self):
        # Validation logic
        pass
```

**✅ GOOD - Single responsibility:**
```python
class User:
    """Represents a user - only user data and behavior."""

    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    def get_full_name(self) -> str:
        return self.name


class UserRepository:
    """Handles user persistence."""

    def save(self, user: User) -> bool:
        # Database logic
        pass

    def find_by_id(self, user_id: int) -> User:
        # Database logic
        pass


class EmailService:
    """Handles email operations."""

    def send_welcome_email(self, user: User):
        # Email logic
        pass


class UserValidator:
    """Validates user data."""

    def is_valid_email(self, email: str) -> bool:
        # Validation logic
        pass
```

## Class Structure Best Practices

### 1. Keep Classes Focused and Small

**❌ BAD - God class (does everything):**
```python
class Application:
    def __init__(self):
        self.users = []
        self.orders = []
        self.products = []
        self.settings = {}

    def create_user(self): pass
    def delete_user(self): pass
    def create_order(self): pass
    def process_payment(self): pass
    def send_notification(self): pass
    def validate_input(self): pass
    def generate_report(self): pass
    # ... 50 more methods
```

**✅ GOOD - Focused classes:**
```python
class UserManager:
    def create_user(self): pass
    def delete_user(self): pass


class OrderProcessor:
    def create_order(self): pass
    def update_order_status(self): pass


class PaymentService:
    def process_payment(self): pass


class NotificationService:
    def send_notification(self): pass
```

### 2. Use Data Classes for Simple Data Containers

**❌ BAD - Boilerplate-heavy class:**
```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y
```

**✅ GOOD - Using dataclass (Python 3.7+):**
```python
from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float

# Automatically generates __init__, __repr__, __eq__, etc.
```

### 3. Use Properties for Computed Values and Validation

**❌ BAD - Direct attribute access without validation:**
```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

rect = Rectangle(-5, 10)  # Invalid! No validation
```

**✅ GOOD - Properties with validation:**
```python
class Rectangle:
    def __init__(self, width: float, height: float):
        self._width = width
        self._height = height

    @property
    def width(self) -> float:
        return self._width

    @width.setter
    def width(self, value: float):
        if value <= 0:
            raise ValueError("Width must be positive")
        self._width = value

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, value: float):
        if value <= 0:
            raise ValueError("Height must be positive")
        self._height = value

    @property
    def area(self) -> float:
        """Computed property - no setter needed."""
        return self._width * self._height
```

### 4. Composition Over Inheritance

**❌ BAD - Deep inheritance hierarchy:**
```python
class Animal:
    def move(self): pass

class Mammal(Animal):
    def breathe(self): pass

class Dog(Mammal):
    def bark(self): pass

class Labrador(Dog):
    def retrieve(self): pass
```

**✅ GOOD - Composition:**
```python
class Animal:
    def __init__(self, mover, vocalizer):
        self.mover = mover
        self.vocalizer = vocalizer

    def move(self):
        return self.mover.move()

    def make_sound(self):
        return self.vocalizer.vocalize()


class Walker:
    def move(self):
        return "walking"


class Swimmer:
    def move(self):
        return "swimming"


class Barker:
    def vocalize(self):
        return "woof"


# Compose behavior
dog = Animal(Walker(), Barker())
duck = Animal(Swimmer(), Quacker())
```

## Common Class Patterns

### 1. Factory Pattern

**When you need to create objects without specifying exact class:**

```python
from abc import ABC, abstractmethod
from typing import Dict

class NotificationSender(ABC):
    @abstractmethod
    def send(self, message: str, recipient: str):
        pass


class EmailSender(NotificationSender):
    def send(self, message: str, recipient: str):
        print(f"Sending email to {recipient}: {message}")


class SMSSender(NotificationSender):
    def send(self, message: str, recipient: str):
        print(f"Sending SMS to {recipient}: {message}")


class NotificationFactory:
    """Factory to create notification senders."""

    _senders: Dict[str, type] = {
        'email': EmailSender,
        'sms': SMSSender,
    }

    @classmethod
    def create(cls, notification_type: str) -> NotificationSender:
        sender_class = cls._senders.get(notification_type)
        if not sender_class:
            raise ValueError(f"Unknown notification type: {notification_type}")
        return sender_class()


# Usage
sender = NotificationFactory.create('email')
sender.send("Hello!", "user@example.com")
```

### 2. Repository Pattern

**Separate data access logic from business logic:**

```python
from typing import List, Optional

class User:
    def __init__(self, user_id: int, name: str, email: str):
        self.id = user_id
        self.name = name
        self.email = email


class UserRepository:
    """Handles all database operations for User."""

    def __init__(self):
        self._users: Dict[int, User] = {}

    def save(self, user: User) -> User:
        """Save or update a user."""
        self._users[user.id] = user
        return user

    def find_by_id(self, user_id: int) -> Optional[User]:
        """Find user by ID."""
        return self._users.get(user_id)

    def find_all(self) -> List[User]:
        """Get all users."""
        return list(self._users.values())

    def delete(self, user_id: int) -> bool:
        """Delete user by ID."""
        if user_id in self._users:
            del self._users[user_id]
            return True
        return False
```

### 3. Service Layer Pattern

**Encapsulate business logic:**

```python
class UserService:
    """Business logic for user operations."""

    def __init__(self, user_repository: UserRepository,
                 email_service: EmailService):
        self.user_repository = user_repository
        self.email_service = email_service

    def register_user(self, name: str, email: str) -> User:
        """Register a new user with email notification."""
        # Validation
        if not self._is_valid_email(email):
            raise ValueError("Invalid email")

        # Check if user exists
        existing_users = self.user_repository.find_all()
        if any(u.email == email for u in existing_users):
            raise ValueError("Email already registered")

        # Create and save user
        user = User(self._generate_id(), name, email)
        self.user_repository.save(user)

        # Send welcome email
        self.email_service.send_welcome_email(user)

        return user

    def _is_valid_email(self, email: str) -> bool:
        return '@' in email and '.' in email

    def _generate_id(self) -> int:
        return len(self.user_repository.find_all()) + 1
```

## Inheritance Best Practices

### When to Use Inheritance

Use inheritance when there's a true "is-a" relationship:
- A dog IS-A animal
- A manager IS-A employee
- A square IS-A shape

### Abstract Base Classes

**Use ABC to define interfaces:**

```python
from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    """Abstract base class for payment processors."""

    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        """Process a payment. Must be implemented by subclasses."""
        pass

    @abstractmethod
    def refund(self, transaction_id: str) -> bool:
        """Refund a transaction. Must be implemented by subclasses."""
        pass


class StripePaymentProcessor(PaymentProcessor):
    def process_payment(self, amount: float) -> bool:
        print(f"Processing ${amount} via Stripe")
        return True

    def refund(self, transaction_id: str) -> bool:
        print(f"Refunding transaction {transaction_id} via Stripe")
        return True


class PayPalPaymentProcessor(PaymentProcessor):
    def process_payment(self, amount: float) -> bool:
        print(f"Processing ${amount} via PayPal")
        return True

    def refund(self, transaction_id: str) -> bool:
        print(f"Refunding transaction {transaction_id} via PayPal")
        return True
```

### Method Overriding

```python
class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "Some sound"

    def describe(self) -> str:
        return f"{self.name} is an animal"


class Dog(Animal):
    def __init__(self, name: str, breed: str):
        super().__init__(name)  # Call parent constructor
        self.breed = breed

    def speak(self) -> str:
        """Override parent method."""
        return "Woof!"

    def describe(self) -> str:
        """Extend parent method."""
        parent_description = super().describe()
        return f"{parent_description} and is a {self.breed}"
```

## Magic Methods (Dunder Methods)

**Make your classes behave like built-in types:**

```python
class Money:
    def __init__(self, amount: float, currency: str = "USD"):
        self.amount = amount
        self.currency = currency

    def __str__(self) -> str:
        """String representation for users."""
        return f"{self.currency} {self.amount:.2f}"

    def __repr__(self) -> str:
        """String representation for developers."""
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

    def __bool__(self) -> bool:
        """Enable boolean conversion."""
        return self.amount != 0


# Usage
price1 = Money(10.50)
price2 = Money(20.00)
total = price1 + price2  # Uses __add__
print(total)  # Uses __str__
print(price1 < price2)  # Uses __lt__
```

## Type Hints and Protocols

**Use type hints for better code documentation:**

```python
from typing import List, Dict, Optional, Protocol

class Drawable(Protocol):
    """Protocol for objects that can be drawn."""
    def draw(self) -> None:
        ...


class Circle:
    def __init__(self, radius: float):
        self.radius = radius

    def draw(self) -> None:
        print(f"Drawing circle with radius {self.radius}")


class Square:
    def __init__(self, side: float):
        self.side = side

    def draw(self) -> None:
        print(f"Drawing square with side {self.side}")


def render_shapes(shapes: List[Drawable]) -> None:
    """Render multiple shapes. Works with any Drawable object."""
    for shape in shapes:
        shape.draw()


# Both Circle and Square satisfy the Drawable protocol
shapes = [Circle(5), Square(4)]
render_shapes(shapes)
```

## Common Anti-Patterns

### 1. God Object

**❌ AVOID:**
```python
class Application:
    """Does everything - BAD!"""
    def __init__(self):
        self.users = []
        self.orders = []
        # ... 20 more attributes

    def create_user(self): pass
    def delete_user(self): pass
    def create_order(self): pass
    def send_email(self): pass
    # ... 50 more methods
```

### 2. Anemic Domain Model

**❌ AVOID:**
```python
class User:
    """Just data, no behavior."""
    def __init__(self, name, email):
        self.name = name
        self.email = email
        # No methods!

class UserService:
    """All the logic is here instead."""
    def validate_email(self, user): pass
    def calculate_full_name(self, user): pass
```

**✅ BETTER:**
```python
class User:
    """Data with related behavior."""
    def __init__(self, first_name: str, last_name: str, email: str):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def is_valid_email(self) -> bool:
        return '@' in self.email and '.' in self.email
```

## Quick Reference: Class Checklist

Before creating a class, ask:

- [ ] Does it have a single, clear responsibility?
- [ ] Would a simple function or dataclass be better?
- [ ] Are all methods related to the class's purpose?
- [ ] Is it focused and not a "god class"?
- [ ] Am I using inheritance appropriately (is-a relationship)?
- [ ] Would composition work better than inheritance?
- [ ] Have I used properties for computed values and validation?
- [ ] Are magic methods implemented appropriately?
- [ ] Have I added type hints?
- [ ] Is the class testable?

## Practice Exercises

Review `guides/examples/oop_examples.py` for detailed examples, then complete the exercises in `exercises/03_oop_patterns/`.

Remember: Object-oriented programming is a tool, not a goal. Use classes when they make sense!

---

## 📚 Navigation

**Learning Resources:**
- 📖 [View Runnable Examples](examples/oop_examples.py)
- 💻 [Exercise 1: When to Use Classes](../exercises/03_oop_patterns/exercise_1_when_to_use_classes.py)
- 💻 [Exercise 2: Single Responsibility](../exercises/03_oop_patterns/exercise_2_single_responsibility.py)
- 💻 [Exercise 3: Properties & Composition](../exercises/03_oop_patterns/exercise_3_properties_and_composition.py)
- ✅ [View Solutions](../solutions/03_oop_patterns/)

**Navigate:**
- [← Previous Guide: Naming Conventions](02_naming_conventions.md)
- [Back to README](../README.md)
- [Next Guide: Testing with pytest →](04_testing.md)

---

**Module Progress:** 3 of 4 complete | **Next:** Learn to write effective tests with pytest
