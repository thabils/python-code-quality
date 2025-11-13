# Guide 1: Pythonic Code Practices

**[← Back to README](../README.md)** | **[Next: Naming Conventions →](02_naming_conventions.md)**

---

## What Does "Pythonic" Mean?

Pythonic code follows the idioms and conventions that the Python community has established. It's code that feels natural in Python, leverages the language's strengths, and is clear to other Python developers.

Run this in your terminal to see Python's guiding principles:
```bash
python -c "import this"
```

## Core Pythonic Principles

### 1. List Comprehensions Over Loops

**❌ Not Pythonic:**
```python
squares = []
for i in range(10):
    squares.append(i ** 2)
```

**✅ Pythonic:**
```python
squares = [i ** 2 for i in range(10)]
```

**When to use:**
- Transforming or filtering lists
- Creating new lists from iterables
- Keep them simple and readable

**When NOT to use:**
- Complex logic that spans multiple lines
- When you need the loop variable later
- Side effects (use regular loops instead)

### 2. EAFP vs LBYL

**EAFP**: Easier to Ask for Forgiveness than Permission
**LBYL**: Look Before You Leap

**❌ Not Pythonic (LBYL):**
```python
if key in my_dict:
    value = my_dict[key]
else:
    value = default_value
```

**✅ Pythonic (EAFP):**
```python
try:
    value = my_dict[key]
except KeyError:
    value = default_value
```

**✅ Even Better - Use Built-ins:**
```python
value = my_dict.get(key, default_value)
```

### 3. Context Managers (with statement)

**❌ Not Pythonic:**
```python
file = open('data.txt', 'r')
try:
    data = file.read()
finally:
    file.close()
```

**✅ Pythonic:**
```python
with open('data.txt', 'r') as file:
    data = file.read()
# File automatically closed
```

**Why it's better:**
- Automatically handles cleanup
- Prevents resource leaks
- More readable and concise

### 4. Enumerate Instead of Range(len())

**❌ Not Pythonic:**
```python
items = ['a', 'b', 'c']
for i in range(len(items)):
    print(f"{i}: {items[i]}")
```

**✅ Pythonic:**
```python
items = ['a', 'b', 'c']
for index, item in enumerate(items):
    print(f"{index}: {item}")
```

### 5. Zip for Parallel Iteration

**❌ Not Pythonic:**
```python
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
for i in range(len(names)):
    print(f"{names[i]} is {ages[i]} years old")
```

**✅ Pythonic:**
```python
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")
```

### 6. Dictionary Methods

**❌ Not Pythonic:**
```python
# Checking existence
if 'key' in my_dict.keys():  # .keys() is redundant
    value = my_dict['key']

# Iterating
for key in my_dict.keys():  # .keys() is implicit
    print(key)
```

**✅ Pythonic:**
```python
# Checking existence
if 'key' in my_dict:
    value = my_dict['key']

# Or better
value = my_dict.get('key', default)

# Iterating over keys
for key in my_dict:
    print(key)

# Iterating over key-value pairs
for key, value in my_dict.items():
    print(f"{key}: {value}")
```

### 7. String Formatting

**❌ Not Pythonic:**
```python
name = "Alice"
age = 25
message = "Hello, " + name + ". You are " + str(age) + " years old."
```

**✅ Pythonic (f-strings - Python 3.6+):**
```python
name = "Alice"
age = 25
message = f"Hello, {name}. You are {age} years old."
```

### 8. Unpacking and Multiple Assignment

**❌ Not Pythonic:**
```python
data = ('Alice', 25, 'Engineer')
name = data[0]
age = data[1]
job = data[2]
```

**✅ Pythonic:**
```python
data = ('Alice', 25, 'Engineer')
name, age, job = data
```

**Extended unpacking:**
```python
first, *middle, last = [1, 2, 3, 4, 5]
# first = 1, middle = [2, 3, 4], last = 5
```

### 9. Using `any()` and `all()`

**❌ Not Pythonic:**
```python
has_negative = False
for num in numbers:
    if num < 0:
        has_negative = True
        break
```

**✅ Pythonic:**
```python
has_negative = any(num < 0 for num in numbers)
```

**Examples:**
```python
all_positive = all(num > 0 for num in numbers)
any_even = any(num % 2 == 0 for num in numbers)
```

### 10. Generator Expressions for Large Data

**❌ Not Pythonic (wastes memory):**
```python
sum_of_squares = sum([x**2 for x in range(1000000)])
```

**✅ Pythonic (memory efficient):**
```python
sum_of_squares = sum(x**2 for x in range(1000000))
```

**Why:** Generator expressions `()` are lazy and don't create the entire list in memory.

### 11. The `else` Clause in Loops

**Pythonic feature many don't know:**
```python
for item in items:
    if item == target:
        print(f"Found {target}")
        break
else:
    # Executed if loop completes without break
    print(f"{target} not found")
```

### 12. Chaining Comparisons

**❌ Not Pythonic:**
```python
if x > 0 and x < 10:
    print("x is between 0 and 10")
```

**✅ Pythonic:**
```python
if 0 < x < 10:
    print("x is between 0 and 10")
```

### 13. Default Dictionary Values

**❌ Not Pythonic:**
```python
word_count = {}
for word in words:
    if word not in word_count:
        word_count[word] = 0
    word_count[word] += 1
```

**✅ Pythonic:**
```python
from collections import defaultdict

word_count = defaultdict(int)
for word in words:
    word_count[word] += 1
```

**Or use Counter:**
```python
from collections import Counter

word_count = Counter(words)
```

### 14. Properties Over Getters/Setters

**❌ Not Pythonic (Java style):**
```python
class Temperature:
    def __init__(self):
        self._celsius = 0

    def get_celsius(self):
        return self._celsius

    def set_celsius(self, value):
        self._celsius = value
```

**✅ Pythonic:**
```python
class Temperature:
    def __init__(self):
        self._celsius = 0

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero")
        self._celsius = value

# Usage
temp = Temperature()
temp.celsius = 25  # Looks like attribute access
print(temp.celsius)
```

### 15. Function Argument Unpacking

**❌ Not Pythonic:**
```python
def greet(name, age):
    return f"Hello {name}, you are {age}"

person = {'name': 'Alice', 'age': 25}
result = greet(person['name'], person['age'])
```

**✅ Pythonic:**
```python
def greet(name, age):
    return f"Hello {name}, you are {age}"

person = {'name': 'Alice', 'age': 25}
result = greet(**person)  # Dictionary unpacking
```

## Common Anti-Patterns to Avoid

### 1. Mutable Default Arguments

**❌ WRONG:**
```python
def append_to_list(item, my_list=[]):
    my_list.append(item)
    return my_list
```

**✅ CORRECT:**
```python
def append_to_list(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list
```

### 2. Checking for Empty Sequences

**❌ Not Pythonic:**
```python
if len(my_list) == 0:
    print("Empty")
```

**✅ Pythonic:**
```python
if not my_list:
    print("Empty")
```

### 3. Using `type()` Instead of `isinstance()`

**❌ Not Pythonic:**
```python
if type(obj) == list:
    process_list(obj)
```

**✅ Pythonic:**
```python
if isinstance(obj, list):
    process_list(obj)
```

**Why:** `isinstance()` respects inheritance and works with multiple types.

## Quick Reference: Pythonic Patterns

| Task | Not Pythonic | Pythonic |
|------|-------------|----------|
| Create list | `l = []` then append in loop | `l = [x for x in iterable]` |
| Check membership | `if x in list(dict.keys())` | `if x in dict` |
| Open file | Manual open/close | `with open() as f:` |
| Swap variables | Use temp variable | `a, b = b, a` |
| Build strings | Concatenation with `+` | f-strings or `join()` |
| Check empty | `len(x) == 0` | `if not x:` |
| Iterate with index | `range(len(x))` | `enumerate(x)` |
| Multiple conditions | Multiple `if/else` | Dict mapping or match/case |

## Practice Exercise

Look at the example file `guides/examples/pythonic_examples.py` to see these concepts in action.

## Next Steps

1. Review the examples in `guides/examples/pythonic_examples.py`
2. Complete the exercises in `exercises/01_pythonic_code/`
3. Start applying these patterns in your daily code
4. When reviewing code, ask: "Is there a more Pythonic way?"

Remember: Pythonic code is not about being clever, it's about being clear and idiomatic!

---

## 📚 Navigation

**Learning Resources:**
- 📖 [View Runnable Examples](examples/pythonic_examples.py)
- 💻 [Exercise 1: Comprehensions](../exercises/01_pythonic_code/exercise_1_comprehensions.py)
- 💻 [Exercise 2: Iteration](../exercises/01_pythonic_code/exercise_2_iteration.py)
- 💻 [Exercise 3: Context & Patterns](../exercises/01_pythonic_code/exercise_3_context_and_patterns.py)
- ✅ [View Solutions](../solutions/01_pythonic_code/)

**Navigate:**
- [← Back to README](../README.md)
- [Next Guide: Naming Conventions →](02_naming_conventions.md)

---

**Module Progress:** 1 of 4 complete | **Next:** Learn proper naming conventions
