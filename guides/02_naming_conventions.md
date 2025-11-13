# Guide 2: Naming Conventions

**[← Previous: Pythonic Code](01_pythonic_code.md)** | **[Back to README](../README.md)** | **[Next: OOP & Classes →](03_oop_and_classes.md)**

---

## Why Naming Matters

> "There are only two hard things in Computer Science: cache invalidation and naming things." - Phil Karlton

Good naming makes code self-documenting and dramatically improves readability. Bad naming leads to confusion, bugs, and maintenance nightmares.

## PEP 8 Naming Standards

Python's official style guide (PEP 8) defines these conventions:

| Type | Convention | Example |
|------|------------|---------|
| Variable | `lowercase_with_underscores` | `user_count`, `total_price` |
| Function | `lowercase_with_underscores` | `calculate_total()`, `send_email()` |
| Constant | `UPPERCASE_WITH_UNDERSCORES` | `MAX_SIZE`, `DEFAULT_TIMEOUT` |
| Class | `PascalCase` | `UserAccount`, `OrderProcessor` |
| Module | `lowercase` (no underscores if possible) | `utils.py`, `user_manager.py` |
| Private | `_leading_underscore` | `_internal_method()`, `_temp_var` |
| Protected | `_single_leading_underscore` | `_protected_method()` |
| Name mangling | `__double_leading_underscore` | `__private_attr` |

## Principles of Good Naming

### 1. Be Descriptive and Intention-Revealing

**❌ BAD:**
```python
d = 86400  # What is d?
t = time.time()  # Time of what?

def calc(a, b):  # Calculate what?
    return a + b
```

**✅ GOOD:**
```python
SECONDS_PER_DAY = 86400
current_timestamp = time.time()

def calculate_total_price(base_price, tax):
    return base_price + tax
```

### 2. Avoid Abbreviations (Unless Universal)

**❌ BAD:**
```python
usr_cnt = 42
msg_txt = "Hello"
proc_ord()  # Process order?
```

**✅ GOOD:**
```python
user_count = 42
message_text = "Hello"
process_order()

# Exceptions - universally understood abbreviations
max_retries = 3  # "max" is fine
min_value = 0    # "min" is fine
id = 123         # "id" for identifier is fine
url = "..."      # "url" is fine
```

### 3. Use Pronounceable Names

**❌ BAD:**
```python
genymdhms = datetime.now()  # Generate timestamp?
modymdhms = datetime.now()  # Modification timestamp?
```

**✅ GOOD:**
```python
generation_timestamp = datetime.now()
modification_timestamp = datetime.now()
```

### 4. Avoid Single-Letter Names (Except in Limited Scope)

**❌ BAD:**
```python
def process(x, y, z):
    a = x + y
    b = a * z
    return b
```

**✅ GOOD:**
```python
def calculate_area(length, width, scale_factor):
    base_area = length * width
    scaled_area = base_area * scale_factor
    return scaled_area
```

**✅ Single letters OK in comprehensions:**
```python
# These are fine - limited scope and clear meaning
squares = [x**2 for x in range(10)]
filtered = [i for i in items if i > 0]

# Also OK for mathematical operations with clear context
def euclidean_distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
```

### 5. Use Searchable Names

**❌ BAD:**
```python
if user_age > 18:  # 18 is magic number
    allow_access()

time.sleep(5)  # What is 5?
```

**✅ GOOD:**
```python
LEGAL_ADULT_AGE = 18
if user_age > LEGAL_ADULT_AGE:
    allow_access()

CONNECTION_RETRY_DELAY_SECONDS = 5
time.sleep(CONNECTION_RETRY_DELAY_SECONDS)
```

## Naming Different Constructs

### Variables

**Nouns or noun phrases:**
```python
# Good variable names
user_count = 100
total_revenue = 1500.50
customer_list = []
active_sessions = {}

# NOT these
count_users = 100  # Sounds like a function
getting_data = []  # Sounds like a verb
```

### Boolean Variables

**Use `is_`, `has_`, `can_`, `should_` prefixes:**

**❌ BAD:**
```python
active = True
premium = False
access = True
```

**✅ GOOD:**
```python
is_active = True
has_premium_subscription = False
can_edit = True
should_refresh = False
```

**❌ AVOID double negatives:**
```python
is_not_disabled = True  # Confusing!
```

**✅ USE positive naming:**
```python
is_enabled = True  # Clear!
```

### Functions

**Use verbs or verb phrases that describe actions:**

```python
# Commands - do something
def send_email(recipient, subject, body):
    pass

def calculate_tax(amount):
    pass

def create_user(username, email):
    pass

def delete_record(record_id):
    pass

# Queries - return information
def get_user_by_id(user_id):
    pass

def find_active_sessions():
    pass

def is_valid_email(email):
    pass

def has_permission(user, resource):
    pass
```

**Common verb prefixes:**
- `get_` - retrieve and return data
- `set_` - assign a value
- `create_` - create new instance/record
- `delete_` / `remove_` - delete/remove something
- `update_` - modify existing data
- `calculate_` - perform calculation
- `validate_` - check validity
- `is_` - boolean check
- `has_` - check for possession/existence
- `can_` - check capability
- `should_` - conditional check
- `process_` - perform processing
- `handle_` - handle event/situation
- `load_` - load data
- `save_` - persist data
- `send_` - send something somewhere
- `fetch_` - retrieve from external source

### Classes

**Use nouns, typically singular:**

```python
# Good class names
class User:
    pass

class OrderProcessor:
    pass

class EmailService:
    pass

class DatabaseConnection:
    pass

class ShoppingCart:
    pass

# NOT these
class Users:  # Plural - use singular
    pass

class ProcessOrders:  # Verb phrase - sounds like function
    pass

class ManageEmail:  # Verb - sounds like function
    pass
```

**Pattern suffixes for clarity:**
```python
class UserManager:  # Manages users
    pass

class PaymentProcessor:  # Processes payments
    pass

class ConfigParser:  # Parses configuration
    pass

class EmailValidator:  # Validates emails
    pass

class DataSerializer:  # Serializes data
    pass

class UserRepository:  # Data access for users
    pass

class OrderFactory:  # Creates orders
    pass
```

### Constants

**All uppercase with underscores:**

```python
# Configuration constants
MAX_RETRY_ATTEMPTS = 3
DEFAULT_TIMEOUT_SECONDS = 30
API_BASE_URL = "https://api.example.com"

# Business logic constants
MINIMUM_AGE_REQUIREMENT = 18
TAX_RATE = 0.10
FREE_SHIPPING_THRESHOLD = 50.00

# System constants
BUFFER_SIZE = 1024
CACHE_EXPIRATION_HOURS = 24
```

### Private and Protected

**Single underscore for "internal use":**
```python
class User:
    def __init__(self, name):
        self._internal_id = generate_id()  # Protected
        self.name = name  # Public

    def _validate_data(self):  # Protected method
        pass

    def save(self):  # Public method
        self._validate_data()
        # save logic
```

**Double underscore for name mangling (rare):**
```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Name mangling

    def get_balance(self):
        return self.__balance  # Accessed within class
```

## Naming Collections

**Use plural nouns for collections:**

```python
# Lists
users = []
order_items = []
active_connections = []

# Dictionaries
user_by_id = {}
settings = {}
cache_entries = {}

# Sets
visited_urls = set()
unique_tags = set()
```

**Dictionary keys should indicate the mapping:**
```python
# Good - clear what maps to what
user_by_id = {1: 'Alice', 2: 'Bob'}
price_by_product = {'apple': 1.50, 'banana': 0.80}
settings_by_user = {user1: {...}, user2: {...}}

# Less clear
users = {1: 'Alice', 2: 'Bob'}  # Dict? List? Unclear
```

## Module and Package Names

**Short, lowercase, no underscores if possible:**

```python
# Good module names
utils.py
models.py
helpers.py
constants.py
validators.py

# OK with underscores if needed for readability
user_manager.py
email_service.py
data_processor.py

# BAD
Utils.py  # Don't capitalize
user-manager.py  # Don't use hyphens
userMgr.py  # Don't use camelCase or abbreviate
```

## Naming in Different Contexts

### Loop Variables

```python
# Good - descriptive even in short scope
for user in users:
    print(user.name)

for index, item in enumerate(items):
    print(f"{index}: {item}")

for key, value in settings.items():
    print(f"{key} = {value}")

# OK in mathematical contexts
for i in range(10):
    matrix[i][i] = 1

# NOT these
for u in users:  # Too abbreviated
    pass

for thing in users:  # Not descriptive
    pass
```

### Exception Variables

```python
# Standard convention - use 'e' or descriptive name
try:
    risky_operation()
except ValueError as e:
    log_error(e)

try:
    process_payment()
except PaymentException as payment_error:
    handle_payment_error(payment_error)
```

### Lambda and Temporary Variables

```python
# For very short-lived variables in lambdas
users.sort(key=lambda x: x.age)

# But prefer descriptive names when lambda is complex
users.sort(key=lambda user: (user.last_name, user.first_name))
```

## Common Naming Mistakes

### 1. Redundant Context

**❌ BAD:**
```python
class User:
    def __init__(self, user_name, user_email, user_age):
        self.user_name = user_name
        self.user_email = user_email
        self.user_age = user_age
```

**✅ GOOD:**
```python
class User:
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age
```

### 2. Misleading Names

**❌ BAD:**
```python
def get_users():
    """Actually creates and returns new users."""
    return [User() for _ in range(10)]  # Misleading!

def user_list():
    """Returns a dict, not a list!"""
    return {'alice': User(), 'bob': User()}  # Wrong type!
```

**✅ GOOD:**
```python
def create_default_users():
    """Creates and returns new default users."""
    return [User() for _ in range(10)]

def user_by_name():
    """Returns a dictionary mapping names to users."""
    return {'alice': User(), 'bob': User()}
```

### 3. Noise Words

**❌ BAD:**
```python
user_data_info = {}
the_user_list = []
user_object = User()
user_manager_class = UserManager
```

**✅ GOOD:**
```python
user_data = {}
users = []
user = User()
user_manager = UserManager()
```

### 4. Encoding Type in Name (Hungarian Notation)

**❌ BAD (old style):**
```python
str_name = "Alice"
int_count = 42
list_users = []
dict_settings = {}
```

**✅ GOOD (use type hints instead):**
```python
name: str = "Alice"
count: int = 42
users: List[User] = []
settings: Dict[str, Any] = {}
```

## Quick Reference: Naming Checklist

Before naming anything, ask:

- [ ] Is it pronounceable?
- [ ] Is it searchable (not a single letter unless in narrow scope)?
- [ ] Does it reveal intent?
- [ ] Can someone unfamiliar with the code understand it?
- [ ] Does it follow PEP 8 conventions?
- [ ] Is it consistent with surrounding code?
- [ ] Does it avoid abbreviations (unless universal)?
- [ ] Does it avoid noise words (data, info, object)?
- [ ] For booleans, does it use is/has/can/should?
- [ ] For functions, does it start with a verb?
- [ ] For classes, is it a noun?

## Practice Time

Review `guides/examples/naming_examples.py` for examples, then complete exercises in `exercises/02_naming_conventions/`.

Remember: You read code far more often than you write it. Choose names for the reader, not the writer!

---

## 📚 Navigation

**Learning Resources:**
- 📖 [View Runnable Examples](examples/naming_examples.py)
- 💻 [Exercise 1: Refactor Bad Names](../exercises/02_naming_conventions/exercise_1_refactor_names.py)
- 💻 [Exercise 2: Naming Quiz](../exercises/02_naming_conventions/exercise_2_naming_quiz.py)

**Navigate:**
- [← Previous Guide: Pythonic Code](01_pythonic_code.md)
- [Back to README](../README.md)
- [Next Guide: OOP & Classes →](03_oop_and_classes.md)

---

**Module Progress:** 2 of 4 complete | **Next:** Learn when and how to use classes effectively
