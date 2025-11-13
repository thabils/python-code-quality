"""
Exercise 3: Properties and Composition Over Inheritance

Task: Practice using properties for validation and computed values,
and learn to prefer composition over inheritance.

Difficulty: Intermediate

Learning Objectives:
- Use @property for computed values and validation
- Understand when composition is better than inheritance
- Practice creating flexible, maintainable class designs
"""

from dataclasses import dataclass
from typing import Optional

# ============================================================================
# Exercise 3.1: Add Properties with Validation
# ============================================================================

class Rectangle:
    """
    This class has direct attribute access without validation.

    TODO: Add properties with validation for width and height.
    Requirements:
    - width and height must be positive numbers
    - Add a computed property for area
    - Add a computed property for perimeter
    - Raise ValueError for invalid values
    """

    def __init__(self, width: float, height: float):
        # TODO: Change these to use setters
        self.width = width
        self.height = height

    # TODO: Add @property for width
    # TODO: Add @property for height
    # TODO: Add computed property for area
    # TODO: Add computed property for perimeter


"""
Example of what you should implement:

@property
def width(self) -> float:
    return self._width

@width.setter
def width(self, value: float):
    if value <= 0:
        raise ValueError("Width must be positive")
    self._width = value

@property
def area(self) -> float:
    return self._width * self._height
"""


# ============================================================================
# Exercise 3.2: Temperature with Property Conversions
# ============================================================================

class Temperature:
    """
    Create a Temperature class that stores celsius internally
    but provides properties for Fahrenheit and Kelvin.

    TODO: Implement:
    - Store temperature in celsius internally (_celsius)
    - @property celsius with getter and setter
    - @property fahrenheit (computed from celsius)
    - @property kelvin (computed from celsius)
    - Validation: temperature cannot be below absolute zero (-273.15°C)

    Formulas:
    - Fahrenheit = Celsius * 9/5 + 32
    - Kelvin = Celsius + 273.15
    """

    def __init__(self, celsius: float):
        # TODO: Implement with validation
        pass

    # TODO: Add celsius property
    # TODO: Add fahrenheit property
    # TODO: Add kelvin property


"""
Example usage:
    temp = Temperature(25)
    print(temp.celsius)     # 25
    print(temp.fahrenheit)  # 77.0
    print(temp.kelvin)      # 298.15

    temp.fahrenheit = 32
    print(temp.celsius)     # 0
"""


# ============================================================================
# Exercise 3.3: Composition Over Inheritance - Bad Example
# ============================================================================

# BAD: Deep inheritance hierarchy
class Employee:
    def __init__(self, name: str, employee_id: int):
        self.name = name
        self.employee_id = employee_id

    def work(self):
        return f"{self.name} is working"


class Engineer(Employee):
    def code(self):
        return f"{self.name} is coding"


class SeniorEngineer(Engineer):
    def mentor(self):
        return f"{self.name} is mentoring"


class Manager(Employee):
    def manage(self):
        return f"{self.name} is managing"


class EngineeringManager(Manager, Engineer):
    """
    This is getting complicated! Multiple inheritance can be confusing.
    An engineering manager needs to code AND manage.

    Problems:
    - Multiple inheritance is complex
    - Rigid hierarchy
    - Hard to add new capabilities
    """
    pass


"""
TODO: Refactor the above using composition.

Create:
1. Employee class with just basic employee data
2. Role classes: DeveloperRole, ManagerRole, MentorRole
3. Employee should have a list of roles
4. Each role has its own methods

Example structure:

class DeveloperRole:
    def code(self):
        return "coding"

class ManagerRole:
    def manage(self):
        return "managing"

class Employee:
    def __init__(self, name: str, employee_id: int):
        self.name = name
        self.employee_id = employee_id
        self.roles = []

    def add_role(self, role):
        self.roles.append(role)

# Usage:
emp = Employee("Alice", 123)
emp.add_role(DeveloperRole())
emp.add_role(ManagerRole())
"""

# TODO: Implement composition-based solution here


# ============================================================================
# Exercise 3.4: Bank Account with Properties
# ============================================================================

class BankAccount:
    """
    Create a bank account with proper property validation.

    TODO: Implement:
    - _balance as private attribute
    - balance as read-only property (no setter)
    - deposit(amount) method with validation
    - withdraw(amount) method with validation
    - is_overdrawn property (computed)
    - Properties should raise ValueError for invalid operations

    Requirements:
    - Balance cannot go below -1000 (overdraft limit)
    - Deposit amount must be positive
    - Withdrawal amount must be positive
    - Cannot withdraw more than balance + overdraft
    """

    OVERDRAFT_LIMIT = 1000

    def __init__(self, account_number: str, initial_balance: float = 0):
        self.account_number = account_number
        # TODO: Initialize balance properly
        pass

    # TODO: Add balance property (read-only)

    # TODO: Add is_overdrawn property (computed)

    # TODO: Add deposit method with validation

    # TODO: Add withdraw method with validation


"""
Example usage:
    account = BankAccount("ACC123", 100)
    print(account.balance)  # 100

    account.deposit(50)
    print(account.balance)  # 150

    account.withdraw(200)
    print(account.balance)  # -50
    print(account.is_overdrawn)  # True

    account.withdraw(1000)  # Should raise ValueError
"""


# ============================================================================
# Exercise 3.5: Product with Dataclass and Properties
# ============================================================================

"""
TODO: Create a Product class using @dataclass with a computed property.

Requirements:
- Use @dataclass decorator
- Fields: name (str), base_price (float), tax_rate (float = 0.1)
- Add a @property for final_price (computed: base_price * (1 + tax_rate))
- Add a @property for discount_price that takes a discount percentage

Note: With dataclasses, you can still add properties and methods!

from dataclasses import dataclass

@dataclass
class Product:
    name: str
    base_price: float
    tax_rate: float = 0.1

    @property
    def final_price(self) -> float:
        # TODO: Implement

    def apply_discount(self, discount_percent: float) -> float:
        # TODO: Return price after discount
"""

# TODO: Implement Product class here


# ============================================================================
# Exercise 3.6: Composition Challenge - Animals
# ============================================================================

"""
BAD: Inheritance-based design
class Animal:
    def eat(self): pass

class FlyingAnimal(Animal):
    def fly(self): pass

class SwimmingAnimal(Animal):
    def swim(self): pass

class Duck(FlyingAnimal, SwimmingAnimal):  # Multiple inheritance!
    pass

Problem: What about a penguin? It swims but doesn't fly.
What about a flying fish? It swims and glides.

TODO: Refactor using composition with capabilities.

Create:
1. Capability classes: FlyCapability, SwimCapability, WalkCapability
2. Animal class that composes capabilities
3. Specific animals (Duck, Penguin, FlyingFish) using different combinations

Example:

class FlyCapability:
    def fly(self):
        return "flying"

class SwimCapability:
    def swim(self):
        return "swimming"

class Animal:
    def __init__(self, name: str):
        self.name = name
        self.capabilities = []

    def add_capability(self, capability):
        self.capabilities.append(capability)

    def can_fly(self) -> bool:
        return any(isinstance(c, FlyCapability) for c in self.capabilities)

# Usage:
duck = Animal("Duck")
duck.add_capability(FlyCapability())
duck.add_capability(SwimCapability())

penguin = Animal("Penguin")
penguin.add_capability(SwimCapability())  # No flying!
"""

# TODO: Implement composition-based animal system


# ============================================================================
# Tests
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("PROPERTIES AND COMPOSITION EXERCISES")
    print("=" * 70)

    # Test 3.1
    print("\nTest 3.1: Rectangle with properties")
    try:
        # Uncomment when you implement properties
        # rect = Rectangle(5, 10)
        # print(f"  Width: {rect.width}")
        # print(f"  Height: {rect.height}")
        # print(f"  Area: {rect.area}")
        # print(f"  Perimeter: {rect.perimeter}")

        # Test validation
        # try:
        #     rect.width = -5
        #     print("  ✗ FAIL: Should raise ValueError for negative width")
        # except ValueError:
        #     print("  ✓ PASS: Validation works")

        print("  TODO: Implement Rectangle with properties")
    except Exception as e:
        print(f"  Error: {e}")

    # Test 3.2
    print("\nTest 3.2: Temperature conversions")
    try:
        # Uncomment when you implement Temperature
        # temp = Temperature(25)
        # print(f"  Celsius: {temp.celsius}")
        # print(f"  Fahrenheit: {temp.fahrenheit}")
        # print(f"  Kelvin: {temp.kelvin}")

        # temp.fahrenheit = 32
        # print(f"  After setting F=32, Celsius: {temp.celsius}")

        print("  TODO: Implement Temperature with properties")
    except Exception as e:
        print(f"  Error: {e}")

    # Test 3.4
    print("\nTest 3.4: Bank Account")
    try:
        # Uncomment when you implement BankAccount
        # account = BankAccount("ACC123", 100)
        # print(f"  Initial balance: ${account.balance}")

        # account.deposit(50)
        # print(f"  After deposit: ${account.balance}")

        # account.withdraw(200)
        # print(f"  After withdrawal: ${account.balance}")
        # print(f"  Is overdrawn: {account.is_overdrawn}")

        print("  TODO: Implement BankAccount")
    except Exception as e:
        print(f"  Error: {e}")

    print("\n" + "=" * 70)
    print("KEY CONCEPTS")
    print("=" * 70)
    print("""
PROPERTIES:
  ✓ Use @property for computed values (area, total, etc.)
  ✓ Use @property with setter for validation
  ✓ Make properties read-only when appropriate
  ✓ Keep property getters fast (no heavy computation)

COMPOSITION OVER INHERITANCE:
  ✓ Use composition when you need flexible combinations
  ✓ Use inheritance only for true "is-a" relationships
  ✓ Composition is more flexible and maintainable
  ✓ Avoid deep inheritance hierarchies
  ✓ Avoid multiple inheritance when possible

Example: "Has-a" vs "Is-a"
  - Car HAS-A Engine (composition)
  - SportsCar IS-A Car (inheritance)
  - Car HAS-A GPS (composition, not inheritance)
""")

    print("\n" + "=" * 70)
    print("TODO CHECKLIST")
    print("=" * 70)
    print("""
[ ] 3.1: Implement Rectangle with validated properties
[ ] 3.2: Implement Temperature with conversion properties
[ ] 3.3: Refactor Employee hierarchy using composition
[ ] 3.4: Implement BankAccount with properties
[ ] 3.5: Create Product dataclass with properties
[ ] 3.6: Implement Animal system using composition
""")
