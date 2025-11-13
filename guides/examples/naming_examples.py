"""
Naming Conventions Examples

This file demonstrates good and bad naming practices.
Study the comparisons to understand what makes a name good or bad.
"""

from typing import List, Dict, Optional
from datetime import datetime
import math


# ============================================================================
# BAD NAMING EXAMPLES - Don't do this!
# ============================================================================

class bad_naming_examples:
    """Examples of POOR naming - for educational purposes only."""

    # BAD: Single letter variables with unclear meaning
    def calculate1(self, x, y, z):
        a = x * y
        b = a + z
        return b

    # BAD: Abbreviations and cryptic names
    def proc_usr_data(self, usr, dt):
        if dt > 18:
            return True
        return False

    # BAD: Misleading names
    def get_users(self):
        """This doesn't get users, it creates them!"""
        return [self.create_user() for _ in range(5)]

    # BAD: Redundant prefixes
    def user_get_user_name(self, user_object):
        return user_object.user_name


# ============================================================================
# GOOD NAMING EXAMPLES - Do this!
# ============================================================================

class GoodNamingExamples:
    """Examples of GOOD naming practices."""

    # GOOD: Descriptive function and parameter names
    def calculate_total_price(self, base_price: float, tax_rate: float,
                             discount: float) -> float:
        """Calculate final price including tax and discount."""
        price_after_tax = base_price * (1 + tax_rate)
        final_price = price_after_tax - discount
        return final_price

    # GOOD: Clear intent with proper verb prefixes
    def validate_user_age(self, user_age: int, minimum_age: int) -> bool:
        """Check if user meets minimum age requirement."""
        return user_age >= minimum_age

    # GOOD: Descriptive name that matches behavior
    def create_default_users(self) -> List['User']:
        """Create and return a list of default users."""
        return [User("user1"), User("user2"), User("user3")]

    # GOOD: No redundant context
    def get_name(self, user: 'User') -> str:
        """Get the user's name."""
        return user.name


# ============================================================================
# Example: Variables and Constants
# ============================================================================

# BAD Constants
m = 60  # What is m?
max = 100  # Max what?

# GOOD Constants
SECONDS_PER_MINUTE = 60
MAX_RETRY_ATTEMPTS = 100
DEFAULT_TIMEOUT_SECONDS = 30
API_BASE_URL = "https://api.example.com"


# BAD Variables
def bad_variables():
    """Examples of poorly named variables."""
    d = datetime.now()  # What is d?
    temp = 100  # Temp what?
    data = get_data()  # Too generic
    lst = [1, 2, 3]  # Abbreviated and wrong (list is built-in)


# GOOD Variables
def good_variables():
    """Examples of well-named variables."""
    current_timestamp = datetime.now()
    temperature_celsius = 100
    user_profile = get_user_profile()
    order_items = [1, 2, 3]


# ============================================================================
# Example: Boolean Naming
# ============================================================================

class UserAccount:
    """Demonstrate boolean naming."""

    # BAD Boolean names
    active = True  # Is it active? Has active? Can active?
    premium = False  # Unclear
    logged = True  # Logged what? In? Out?

    def __init__(self, email: str):
        self.email = email

        # GOOD Boolean names with clear prefixes
        self.is_active = True
        self.has_premium_subscription = False
        self.is_logged_in = True
        self.can_edit = True
        self.should_notify = False
        self.has_verified_email = False

    # BAD: Double negative
    def is_not_disabled(self) -> bool:
        return not self.is_disabled

    # GOOD: Positive naming
    def is_enabled(self) -> bool:
        return self.is_active


# ============================================================================
# Example: Function Naming
# ============================================================================

class UserService:
    """Demonstrate function naming with proper verbs."""

    def __init__(self):
        self.users: Dict[int, 'User'] = {}
        self.user_id_counter = 0

    # GOOD: Clear action verbs
    def create_user(self, name: str, email: str) -> 'User':
        """Create a new user."""
        self.user_id_counter += 1
        user = User(name, email, self.user_id_counter)
        self.users[user.id] = user
        return user

    def get_user_by_id(self, user_id: int) -> Optional['User']:
        """Retrieve a user by their ID."""
        return self.users.get(user_id)

    def delete_user(self, user_id: int) -> bool:
        """Delete a user and return success status."""
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False

    def update_user_email(self, user_id: int, new_email: str) -> bool:
        """Update user's email address."""
        user = self.get_user_by_id(user_id)
        if user:
            user.email = new_email
            return True
        return False

    def is_valid_email(self, email: str) -> bool:
        """Check if email format is valid."""
        return '@' in email and '.' in email

    def has_user_with_email(self, email: str) -> bool:
        """Check if a user with given email exists."""
        return any(user.email == email for user in self.users.values())

    def calculate_total_users(self) -> int:
        """Calculate and return total number of users."""
        return len(self.users)

    def find_users_by_name(self, name: str) -> List['User']:
        """Find all users matching the given name."""
        return [user for user in self.users.values() if user.name == name]


# ============================================================================
# Example: Class Naming
# ============================================================================

# BAD Class names
class process_orders:  # Should be PascalCase, sounds like function
    pass


class Users:  # Should be singular
    pass


class ManageEmail:  # Sounds like function (verb)
    pass


# GOOD Class names with clear purpose
class Order:
    """Represents a single order."""
    pass


class OrderProcessor:
    """Processes orders."""
    pass


class EmailService:
    """Service for sending emails."""
    pass


class PaymentValidator:
    """Validates payment information."""
    pass


class UserRepository:
    """Data access layer for users."""
    pass


class ShoppingCart:
    """Manages items in a shopping cart."""

    def __init__(self):
        self.items: List[OrderItem] = []
        self.discount_code: Optional[str] = None
        self.is_checked_out = False

    def add_item(self, item: 'OrderItem'):
        """Add an item to the cart."""
        self.items.append(item)

    def calculate_subtotal(self) -> float:
        """Calculate subtotal before tax and discounts."""
        return sum(item.price * item.quantity for item in self.items)

    def calculate_total(self, tax_rate: float = 0.1) -> float:
        """Calculate final total including tax."""
        subtotal = self.calculate_subtotal()
        return subtotal * (1 + tax_rate)


# ============================================================================
# Example: Collection Naming
# ============================================================================

def collection_naming_examples():
    """Demonstrate proper collection naming."""

    # BAD Collection names
    user = []  # Singular name for collection
    data = {}  # Too generic
    thing = set()  # Meaningless

    # GOOD Collection names (plural for collections)
    users: List[User] = []
    active_users: List[User] = []
    pending_orders: List[Order] = []

    # GOOD Dictionary names (indicate mapping)
    user_by_id: Dict[int, User] = {}
    price_by_product: Dict[str, float] = {}
    settings_by_environment: Dict[str, dict] = {}

    # GOOD Set names (plural)
    visited_urls: set = set()
    unique_tags: set = set()
    allowed_permissions: set = set()


# ============================================================================
# Example: Loop Variables
# ============================================================================

def loop_variable_examples():
    """Demonstrate loop variable naming."""

    users = [User("Alice"), User("Bob"), User("Charlie")]
    orders = [Order(), Order(), Order()]

    # BAD Loop variables
    for u in users:  # Abbreviated
        print(u.name)

    for x in orders:  # Non-descriptive
        print(x)

    # GOOD Loop variables
    for user in users:
        print(user.name)

    for order in orders:
        print(order.id)

    # GOOD: Descriptive names with enumerate
    for index, user in enumerate(users):
        print(f"{index + 1}. {user.name}")

    # GOOD: Clear key-value names
    settings = {'theme': 'dark', 'language': 'en'}
    for setting_name, setting_value in settings.items():
        print(f"{setting_name}: {setting_value}")

    # OK: Single letter in mathematical context
    for i in range(10):
        print(f"Square of {i} is {i**2}")

    # OK: Single letter in short comprehension
    squares = [x**2 for x in range(10)]


# ============================================================================
# Example: Private and Protected Naming
# ============================================================================

class DatabaseConnection:
    """Demonstrate private and protected naming."""

    def __init__(self, host: str, port: int):
        # Public attributes
        self.host = host
        self.port = port
        self.is_connected = False

        # Protected attributes (internal use, but accessible)
        self._connection_pool = None
        self._retry_count = 0

        # Private attributes (name mangling)
        self.__password = None

    def connect(self):
        """Public method to establish connection."""
        self._validate_configuration()
        self._establish_connection()
        self.is_connected = True

    def _validate_configuration(self):
        """Protected method - internal validation."""
        if not self.host:
            raise ValueError("Host cannot be empty")

    def _establish_connection(self):
        """Protected method - internal connection logic."""
        # Connection logic here
        pass

    def __encrypt_password(self, password: str) -> str:
        """Private method - name mangling applied."""
        # Encryption logic here
        return password


# ============================================================================
# Example: Context-Specific Naming
# ============================================================================

class EcommerceService:
    """Demonstrate naming in a real-world context."""

    MINIMUM_ORDER_AMOUNT = 10.00
    FREE_SHIPPING_THRESHOLD = 50.00
    DEFAULT_TAX_RATE = 0.10

    def __init__(self):
        self.orders: List[Order] = []
        self.inventory: Dict[str, int] = {}

    def calculate_shipping_cost(self, order_total: float,
                               destination_country: str) -> float:
        """Calculate shipping cost based on order total and destination."""
        if order_total >= self.FREE_SHIPPING_THRESHOLD:
            return 0.0

        if destination_country == "Australia":
            return 5.00
        else:
            return 15.00

    def is_eligible_for_free_shipping(self, order_total: float) -> bool:
        """Check if order qualifies for free shipping."""
        return order_total >= self.FREE_SHIPPING_THRESHOLD

    def validate_order_amount(self, amount: float) -> bool:
        """Validate that order meets minimum amount."""
        return amount >= self.MINIMUM_ORDER_AMOUNT

    def check_product_availability(self, product_id: str,
                                   quantity: int) -> bool:
        """Check if product is available in requested quantity."""
        available_quantity = self.inventory.get(product_id, 0)
        return available_quantity >= quantity

    def process_refund(self, order_id: int, refund_amount: float) -> bool:
        """Process a refund for an order."""
        # Refund processing logic
        return True


# ============================================================================
# Supporting Classes
# ============================================================================

class User:
    """User entity."""

    def __init__(self, name: str, email: str = "", user_id: int = 0):
        self.id = user_id
        self.name = name
        self.email = email


class Order:
    """Order entity."""

    def __init__(self):
        self.id = 0
        self.items: List[OrderItem] = []


class OrderItem:
    """Represents an item in an order."""

    def __init__(self, product_name: str, price: float, quantity: int = 1):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity


# ============================================================================
# Main execution
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("NAMING CONVENTIONS EXAMPLES")
    print("=" * 70)

    # Demonstrate good variables
    print("\n1. Variable Naming:")
    good_variables()

    # Demonstrate boolean naming
    print("\n2. Boolean Naming:")
    account = UserAccount("alice@example.com")
    print(f"  is_active: {account.is_active}")
    print(f"  has_premium_subscription: {account.has_premium_subscription}")
    print(f"  is_logged_in: {account.is_logged_in}")

    # Demonstrate function naming
    print("\n3. Function Naming:")
    service = UserService()
    user1 = service.create_user("Alice", "alice@example.com")
    user2 = service.create_user("Bob", "bob@example.com")
    print(f"  Created users: {service.calculate_total_users()}")
    print(f"  Has user with email 'alice@example.com': "
          f"{service.has_user_with_email('alice@example.com')}")

    # Demonstrate collection naming
    print("\n4. Collection Naming:")
    collection_naming_examples()

    # Demonstrate loop variables
    print("\n5. Loop Variable Naming:")
    loop_variable_examples()

    print("\n" + "=" * 70)
    print("Review the code to see good vs bad naming practices!")
    print("=" * 70)
