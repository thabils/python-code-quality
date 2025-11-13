"""
SOLUTION: Exercise 3 - Properties and Composition Over Inheritance

This file contains comprehensive solutions demonstrating:
- Property usage with validation
- Computed properties
- Composition over inheritance
- Dataclasses with properties
"""

from dataclasses import dataclass
from typing import List

# ============================================================================
# Solution 3.1: Rectangle with Properties
# ============================================================================

class Rectangle:
    """Rectangle with validated properties and computed values."""

    def __init__(self, width: float, height: float):
        self._width = 0
        self._height = 0
        # Use setters for validation
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        """Get the width."""
        return self._width

    @width.setter
    def width(self, value: float):
        """Set the width with validation."""
        if value <= 0:
            raise ValueError("Width must be positive")
        self._width = value

    @property
    def height(self) -> float:
        """Get the height."""
        return self._height

    @height.setter
    def height(self, value: float):
        """Set the height with validation."""
        if value <= 0:
            raise ValueError("Height must be positive")
        self._height = value

    @property
    def area(self) -> float:
        """Computed property: calculate area."""
        return self._width * self._height

    @property
    def perimeter(self) -> float:
        """Computed property: calculate perimeter."""
        return 2 * (self._width + self._height)


# ============================================================================
# Solution 3.2: Temperature with Conversions
# ============================================================================

class Temperature:
    """Temperature with conversion properties."""

    ABSOLUTE_ZERO_CELSIUS = -273.15

    def __init__(self, celsius: float):
        self._celsius = 0
        self.celsius = celsius  # Use setter for validation

    @property
    def celsius(self) -> float:
        """Get temperature in Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float):
        """Set temperature in Celsius with validation."""
        if value < self.ABSOLUTE_ZERO_CELSIUS:
            raise ValueError(f"Temperature cannot be below absolute zero "
                           f"({self.ABSOLUTE_ZERO_CELSIUS}°C)")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        """Get temperature in Fahrenheit."""
        return self._celsius * 9/5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float):
        """Set temperature using Fahrenheit value."""
        self.celsius = (value - 32) * 5/9

    @property
    def kelvin(self) -> float:
        """Get temperature in Kelvin."""
        return self._celsius + 273.15

    @kelvin.setter
    def kelvin(self, value: float):
        """Set temperature using Kelvin value."""
        self.celsius = value - 273.15


# ============================================================================
# Solution 3.3: Composition Over Inheritance
# ============================================================================

class DeveloperRole:
    """Role that can code."""

    def code(self):
        return "writing code"


class ManagerRole:
    """Role that can manage."""

    def manage(self):
        return "managing team"


class MentorRole:
    """Role that can mentor."""

    def mentor(self):
        return "mentoring juniors"


class Employee:
    """Employee with composable roles."""

    def __init__(self, name: str, employee_id: int):
        self.name = name
        self.employee_id = employee_id
        self.roles: List[object] = []

    def add_role(self, role):
        """Add a role to the employee."""
        self.roles.append(role)

    def has_role(self, role_type) -> bool:
        """Check if employee has a specific role."""
        return any(isinstance(role, role_type) for role in self.roles)

    def get_capabilities(self) -> List[str]:
        """Get list of capabilities based on roles."""
        capabilities = []
        for role in self.roles:
            if isinstance(role, DeveloperRole):
                capabilities.append("can code")
            elif isinstance(role, ManagerRole):
                capabilities.append("can manage")
            elif isinstance(role, MentorRole):
                capabilities.append("can mentor")
        return capabilities


# ============================================================================
# Solution 3.4: Bank Account with Properties
# ============================================================================

class BankAccount:
    """Bank account with validated operations."""

    OVERDRAFT_LIMIT = 1000

    def __init__(self, account_number: str, initial_balance: float = 0):
        self.account_number = account_number
        self._balance = initial_balance

    @property
    def balance(self) -> float:
        """Get current balance (read-only)."""
        return self._balance

    @property
    def is_overdrawn(self) -> bool:
        """Check if account is overdrawn."""
        return self._balance < 0

    @property
    def available_balance(self) -> float:
        """Get available balance including overdraft."""
        return self._balance + self.OVERDRAFT_LIMIT

    def deposit(self, amount: float):
        """Deposit money into account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float):
        """Withdraw money from account."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.available_balance:
            raise ValueError(
                f"Insufficient funds. Available: ${self.available_balance:.2f}"
            )

        self._balance -= amount


# ============================================================================
# Solution 3.5: Product with Dataclass and Properties
# ============================================================================

@dataclass
class Product:
    """Product with computed price properties."""

    name: str
    base_price: float
    tax_rate: float = 0.1

    @property
    def final_price(self) -> float:
        """Calculate final price including tax."""
        return self.base_price * (1 + self.tax_rate)

    def apply_discount(self, discount_percent: float) -> float:
        """Calculate price after discount."""
        if not (0 <= discount_percent <= 100):
            raise ValueError("Discount must be between 0 and 100")

        discount_multiplier = 1 - (discount_percent / 100)
        return self.final_price * discount_multiplier


# ============================================================================
# Solution 3.6: Animal System with Composition
# ============================================================================

class FlyCapability:
    """Capability to fly."""

    def fly(self):
        return "flying through the air"


class SwimCapability:
    """Capability to swim."""

    def swim(self):
        return "swimming in water"


class WalkCapability:
    """Capability to walk."""

    def walk(self):
        return "walking on land"


class Animal:
    """Animal with composable capabilities."""

    def __init__(self, name: str, species: str):
        self.name = name
        self.species = species
        self.capabilities: List[object] = []

    def add_capability(self, capability):
        """Add a capability to the animal."""
        self.capabilities.append(capability)

    def can_fly(self) -> bool:
        """Check if animal can fly."""
        return any(isinstance(c, FlyCapability) for c in self.capabilities)

    def can_swim(self) -> bool:
        """Check if animal can swim."""
        return any(isinstance(c, SwimCapability) for c in self.capabilities)

    def can_walk(self) -> bool:
        """Check if animal can walk."""
        return any(isinstance(c, WalkCapability) for c in self.capabilities)

    def perform_actions(self) -> List[str]:
        """Get list of actions this animal can perform."""
        actions = []
        for capability in self.capabilities:
            if isinstance(capability, FlyCapability):
                actions.append(f"{self.name} is {capability.fly()}")
            elif isinstance(capability, SwimCapability):
                actions.append(f"{self.name} is {capability.swim()}")
            elif isinstance(capability, WalkCapability):
                actions.append(f"{self.name} is {capability.walk()}")
        return actions


# ============================================================================
# Tests and Examples
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("SOLUTION DEMONSTRATIONS")
    print("=" * 70)

    # Test 3.1: Rectangle
    print("\n3.1: Rectangle with Properties")
    print("-" * 70)
    rect = Rectangle(5, 10)
    print(f"Width: {rect.width}")
    print(f"Height: {rect.height}")
    print(f"Area: {rect.area}")
    print(f"Perimeter: {rect.perimeter}")

    print("\nTesting validation:")
    try:
        rect.width = -5
        print("ERROR: Should have raised ValueError")
    except ValueError as e:
        print(f"✓ Validation works: {e}")

    # Test 3.2: Temperature
    print("\n3.2: Temperature Conversions")
    print("-" * 70)
    temp = Temperature(25)
    print(f"Celsius: {temp.celsius}°C")
    print(f"Fahrenheit: {temp.fahrenheit}°F")
    print(f"Kelvin: {temp.kelvin}K")

    print("\nSetting via Fahrenheit:")
    temp.fahrenheit = 32
    print(f"After setting F=32, Celsius: {temp.celsius}°C")

    print("\nTesting validation:")
    try:
        temp.celsius = -300
        print("ERROR: Should have raised ValueError")
    except ValueError as e:
        print(f"✓ Validation works: {e}")

    # Test 3.3: Employee Composition
    print("\n3.3: Employee with Composable Roles")
    print("-" * 70)

    # Engineering Manager
    eng_manager = Employee("Alice", 101)
    eng_manager.add_role(DeveloperRole())
    eng_manager.add_role(ManagerRole())
    print(f"{eng_manager.name} capabilities: {eng_manager.get_capabilities()}")

    # Senior Engineer (codes and mentors)
    senior_eng = Employee("Bob", 102)
    senior_eng.add_role(DeveloperRole())
    senior_eng.add_role(MentorRole())
    print(f"{senior_eng.name} capabilities: {senior_eng.get_capabilities()}")

    # Regular Developer
    developer = Employee("Charlie", 103)
    developer.add_role(DeveloperRole())
    print(f"{developer.name} capabilities: {developer.get_capabilities()}")

    # Test 3.4: Bank Account
    print("\n3.4: Bank Account with Properties")
    print("-" * 70)
    account = BankAccount("ACC123", 100)
    print(f"Initial balance: ${account.balance:.2f}")

    account.deposit(50)
    print(f"After deposit of $50: ${account.balance:.2f}")

    account.withdraw(200)
    print(f"After withdrawal of $200: ${account.balance:.2f}")
    print(f"Is overdrawn: {account.is_overdrawn}")

    print("\nTesting overdraft limit:")
    try:
        account.withdraw(1000)
        print("ERROR: Should have raised ValueError")
    except ValueError as e:
        print(f"✓ Overdraft protection works: {e}")

    # Test 3.5: Product Dataclass
    print("\n3.5: Product with Dataclass and Properties")
    print("-" * 70)
    product = Product("Python Book", 29.99, 0.1)
    print(f"Product: {product.name}")
    print(f"Base price: ${product.base_price:.2f}")
    print(f"Final price (with tax): ${product.final_price:.2f}")
    print(f"With 20% discount: ${product.apply_discount(20):.2f}")

    # Test 3.6: Animal Composition
    print("\n3.6: Animal System with Composition")
    print("-" * 70)

    # Create a duck (can fly, swim, and walk)
    duck = Animal("Donald", "Duck")
    duck.add_capability(FlyCapability())
    duck.add_capability(SwimCapability())
    duck.add_capability(WalkCapability())
    print(f"\n{duck.name} the {duck.species}:")
    print(f"  Can fly: {duck.can_fly()}")
    print(f"  Can swim: {duck.can_swim()}")
    print(f"  Can walk: {duck.can_walk()}")
    for action in duck.perform_actions():
        print(f"  - {action}")

    # Create a penguin (can swim and walk, but not fly)
    penguin = Animal("Pingu", "Penguin")
    penguin.add_capability(SwimCapability())
    penguin.add_capability(WalkCapability())
    print(f"\n{penguin.name} the {penguin.species}:")
    print(f"  Can fly: {penguin.can_fly()}")
    print(f"  Can swim: {penguin.can_swim()}")
    print(f"  Can walk: {penguin.can_walk()}")
    for action in penguin.perform_actions():
        print(f"  - {action}")

    # Create a flying fish (can swim and fly)
    flying_fish = Animal("Finny", "Flying Fish")
    flying_fish.add_capability(SwimCapability())
    flying_fish.add_capability(FlyCapability())
    print(f"\n{flying_fish.name} the {flying_fish.species}:")
    print(f"  Can fly: {flying_fish.can_fly()}")
    print(f"  Can swim: {flying_fish.can_swim()}")
    print(f"  Can walk: {flying_fish.can_walk()}")
    for action in flying_fish.perform_actions():
        print(f"  - {action}")

    print("\n" + "=" * 70)
    print("KEY TAKEAWAYS")
    print("=" * 70)
    print("""
1. PROPERTIES:
   - Use @property for computed values (area, perimeter, final_price)
   - Use property setters for validation
   - Make properties read-only when appropriate (balance)
   - Properties make the interface clean and intuitive

2. COMPOSITION OVER INHERITANCE:
   - More flexible: can mix and match capabilities
   - Easier to extend: add new roles without changing class hierarchy
   - Avoids problems of multiple inheritance
   - Better models real-world scenarios

3. BENEFITS OF THIS APPROACH:
   - Rectangle: Impossible to create invalid rectangles
   - Temperature: Conversions are automatic and validated
   - Employee: Can have any combination of roles
   - BankAccount: Cannot overdraw beyond limit
   - Animal: Can create any combination of capabilities

4. WHEN TO USE COMPOSITION:
   - When you need flexible combinations of behaviors
   - When inheritance hierarchy becomes complex
   - When you have "has-a" relationships, not "is-a"
   - When you want to avoid rigid hierarchies
""")
