# Getting Started with Python Code Quality Training

Welcome! This guide will help you make the most of this training repository.

## Prerequisites

- Python 3.8 or higher installed
- Basic Python knowledge (variables, functions, classes)
- A code editor (VS Code, PyCharm, or similar)
- Willingness to learn and improve!

## Setup

1. **Clone or download this repository:**
   ```bash
   cd /path/to/your/workspace
   # If you have git access
   git clone <repository-url>
   # Or download and extract the ZIP file
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   cd python-code-quality
   python -m venv venv

   # Activate on macOS/Linux:
   source venv/bin/activate

   # Activate on Windows:
   venv\Scripts\activate
   ```

3. **Install development tools (optional but recommended):**
   ```bash
   pip install black pylint mypy isort
   ```

## Learning Path

### Week 1-2: Pythonic Code

**Day 1-2: Study**
1. Read `guides/01_pythonic_code.md`
2. Run and study `guides/examples/pythonic_examples.py`
   ```bash
   python guides/examples/pythonic_examples.py
   ```

**Day 3-4: Practice**
1. Complete `exercises/01_pythonic_code/exercise_1_comprehensions.py`
2. Complete `exercises/01_pythonic_code/exercise_2_iteration.py`
3. Complete `exercises/01_pythonic_code/exercise_3_context_and_patterns.py`

**Day 5: Review**
1. Compare your solutions with `solutions/01_pythonic_code/`
2. Refactor your code based on the solutions
3. Make notes on what you learned

### Week 3: Naming Conventions

**Day 1: Study**
1. Read `guides/02_naming_conventions.md`
2. Study `guides/examples/naming_examples.py`

**Day 2-3: Practice**
1. Complete `exercises/02_naming_conventions/exercise_1_refactor_names.py`
2. Take the quiz: `exercises/02_naming_conventions/exercise_2_naming_quiz.py`

**Day 4-5: Apply**
1. Review code you've written in the past week
2. Refactor variable and function names
3. Get feedback from a senior engineer

### Week 4-5: OOP and Class Structure

**Day 1-2: Study**
1. Read `guides/03_oop_and_classes.md`
2. Run and study `guides/examples/oop_examples.py`

**Day 3-5: Practice**
1. Complete `exercises/03_oop_patterns/exercise_1_when_to_use_classes.py`
2. Complete `exercises/03_oop_patterns/exercise_2_single_responsibility.py`
3. Complete `exercises/03_oop_patterns/exercise_3_properties_and_composition.py`

**Week 5: Review**
1. Review all solutions
2. Refactor a real project using what you've learned

## How to Work Through Exercises

### Step-by-Step Process

1. **Read the exercise file completely first**
   - Understand what you need to do
   - Note the TODO comments

2. **Try solving it yourself**
   - Don't look at solutions immediately!
   - Struggle is part of learning
   - Google and research when stuck

3. **Run your code**
   ```bash
   python exercises/01_pythonic_code/exercise_1_comprehensions.py
   ```

4. **Check the solutions**
   - After attempting the exercise
   - Compare your solution with the provided one
   - Understand why the solution is better (if different)

5. **Refactor your code**
   - Update your solution based on what you learned
   - Make notes on common mistakes

## Using Code Quality Tools

### Black (Code Formatter)

```bash
# Check formatting
black --check your_file.py

# Auto-format
black your_file.py
```

### Pylint (Linter)

```bash
# Check code quality
pylint your_file.py

# Get a score
pylint your_file.py --score=yes
```

### MyPy (Type Checker)

```bash
# Check type hints
mypy your_file.py
```

### iSort (Import Sorter)

```bash
# Check imports
isort --check your_file.py

# Sort imports
isort your_file.py
```

## Tips for Success

### 1. Practice Regularly
- Code every day, even if just for 30 minutes
- Consistency beats intensity

### 2. Get Code Reviews
- Share your exercise solutions with senior engineers
- Ask for feedback on your work code
- Learn from others' code

### 3. Apply Immediately
- Use new concepts in your daily work
- Refactor code as you learn
- Create habits through repetition

### 4. Keep Notes
Create a personal cheat sheet of patterns you learn:
```python
# My Python Patterns Cheat Sheet

# List comprehension
squares = [x**2 for x in range(10)]

# Dictionary comprehension
word_lengths = {word: len(word) for word in words}

# enumerate instead of range(len())
for index, item in enumerate(items):
    print(f"{index}: {item}")

# Add your own patterns here!
```

### 5. Challenge Yourself
- Try to solve exercises without looking at hints
- Refactor old code using new knowledge
- Teach concepts to others (best way to learn!)

## Getting Help

### When You're Stuck

1. **Re-read the guide section** related to the exercise
2. **Review the examples** in the `guides/examples/` folder
3. **Google the concept** - there are many great resources
4. **Check Stack Overflow** for similar questions
5. **Ask a senior engineer** - that's what they're here for!
6. **Look at the solution** - but only after trying!

### Recommended Resources

- [PEP 8 Style Guide](https://pep8.org/)
- [Python Documentation](https://docs.python.org/)
- [Real Python](https://realpython.com/)
- [Effective Python by Brett Slatkin](https://effectivepython.com/)
- [Clean Code in Python by Mariano Anaya](https://www.packtpub.com/product/clean-code-in-python/9781800560215)

## Progress Tracking

Create a checklist to track your progress:

```
[ ] Week 1: Pythonic Code - Study
[ ] Week 1: Pythonic Code - Exercise 1
[ ] Week 1: Pythonic Code - Exercise 2
[ ] Week 2: Pythonic Code - Exercise 3
[ ] Week 2: Pythonic Code - Review Solutions
[ ] Week 3: Naming - Study
[ ] Week 3: Naming - Exercises
[ ] Week 3: Naming - Apply to Real Code
[ ] Week 4: OOP - Study
[ ] Week 4: OOP - Exercise 1
[ ] Week 5: OOP - Exercise 2
[ ] Week 5: OOP - Exercise 3
[ ] Week 5: Final Review
```

## After Completing This Training

### Next Steps

1. **Apply to Real Projects**
   - Refactor existing code
   - Use patterns in new code
   - Share knowledge with team

2. **Continue Learning**
   - Design patterns
   - Testing best practices
   - Performance optimization
   - Architecture patterns

3. **Give Back**
   - Help other junior engineers
   - Contribute to this repository
   - Share your learnings

## Need Support?

- Ask questions in team chat
- Request code reviews
- Schedule pairing sessions with senior engineers
- Share your progress and challenges

Remember: Every senior engineer was once a junior. The difference is practice and persistence!

## Quick Reference Commands

```bash
# Run an example file
python guides/examples/pythonic_examples.py

# Run an exercise
python exercises/01_pythonic_code/exercise_1_comprehensions.py

# Check your code with pylint
pylint your_solution.py

# Format your code with black
black your_solution.py

# Run all examples
python guides/examples/pythonic_examples.py
python guides/examples/naming_examples.py
python guides/examples/oop_examples.py
```

---

**Remember:** The goal isn't perfection—it's progress. Every line of code you write is practice. Every mistake is a learning opportunity. Keep coding! 🐍✨
