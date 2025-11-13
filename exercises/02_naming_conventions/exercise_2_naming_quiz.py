"""
Exercise 2: Naming Conventions Quiz

Task: For each poorly named variable/function/class, provide a better name.
This exercise helps you practice thinking about good naming.

Difficulty: Beginner to Intermediate

Instructions:
1. Read each example of bad naming
2. Write your improved name in the TODO section
3. Run the file to see suggested solutions (at the end)
"""

# ============================================================================
# Section 1: Variable Naming
# ============================================================================

print("=" * 70)
print("NAMING CONVENTIONS QUIZ")
print("=" * 70)

print("\n" + "=" * 70)
print("SECTION 1: Variable Naming")
print("=" * 70)

# Question 1.1
print("\nQ1.1: What's a better name for this variable?")
print("  BAD: d = 86400")
print("  YOUR ANSWER: ", end="")
# TODO: Replace 'your_answer_here' with your answer
answer_1_1 = "your_answer_here"  # e.g., "seconds_per_day"
print(answer_1_1)

# Question 1.2
print("\nQ1.2: What's a better name?")
print("  BAD: temp = get_user_data()")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_1_2 = "your_answer_here"
print(answer_1_2)

# Question 1.3
print("\nQ1.3: What's a better name?")
print("  BAD: data = []")
print("  Context: This list stores user objects")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_1_3 = "your_answer_here"
print(answer_1_3)

# Question 1.4
print("\nQ1.4: What's a better name?")
print("  BAD: x = calculate_tax(income)")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_1_4 = "your_answer_here"
print(answer_1_4)

# ============================================================================
# Section 2: Boolean Naming
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 2: Boolean Naming")
print("=" * 70)

# Question 2.1
print("\nQ2.1: What's a better name for this boolean?")
print("  BAD: active = True")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_2_1 = "your_answer_here"  # e.g., "is_active"
print(answer_2_1)

# Question 2.2
print("\nQ2.2: What's a better name?")
print("  BAD: premium = False")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_2_2 = "your_answer_here"
print(answer_2_2)

# Question 2.3
print("\nQ2.3: What's a better name?")
print("  BAD: verified = user.check_email()")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_2_3 = "your_answer_here"
print(answer_2_3)

# Question 2.4
print("\nQ2.4: Fix this double negative:")
print("  BAD: is_not_disabled = True")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_2_4 = "your_answer_here"  # e.g., "is_enabled"
print(answer_2_4)

# ============================================================================
# Section 3: Function Naming
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 3: Function Naming")
print("=" * 70)

# Question 3.1
print("\nQ3.1: What's a better function name?")
print("  BAD: def calc(x, y):")
print("  Context: Calculates total price with tax")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_3_1 = "your_answer_here"  # e.g., "calculate_total_price"
print(answer_3_1)

# Question 3.2
print("\nQ3.2: What's a better function name?")
print("  BAD: def get_users():")
print("  Context: This function CREATES new default users, doesn't fetch them")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_3_2 = "your_answer_here"
print(answer_3_2)

# Question 3.3
print("\nQ3.3: What's a better function name?")
print("  BAD: def check(email):")
print("  Context: Validates email format")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_3_3 = "your_answer_here"
print(answer_3_3)

# Question 3.4
print("\nQ3.4: What are better parameter names?")
print("  BAD: def process(x, y, z):")
print("  Context: Processes order with item_price, quantity, discount")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer (write as comma-separated)
answer_3_4 = "your_answer_here"
print(answer_3_4)

# ============================================================================
# Section 4: Class Naming
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 4: Class Naming")
print("=" * 70)

# Question 4.1
print("\nQ4.1: What's a better class name?")
print("  BAD: class user:")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_4_1 = "your_answer_here"  # e.g., "User"
print(answer_4_1)

# Question 4.2
print("\nQ4.2: What's a better class name?")
print("  BAD: class ProcessPayments:")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer (hint: use noun, not verb phrase)
answer_4_2 = "your_answer_here"
print(answer_4_2)

# Question 4.3
print("\nQ4.3: What's a better class name?")
print("  BAD: class Users:")
print("  Context: Represents a single user entity")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_4_3 = "your_answer_here"
print(answer_4_3)

# Question 4.4
print("\nQ4.4: What's a better class name?")
print("  BAD: class email:")
print("  Context: Service that sends emails")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_4_4 = "your_answer_here"
print(answer_4_4)

# ============================================================================
# Section 5: Constants
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 5: Constants")
print("=" * 70)

# Question 5.1
print("\nQ5.1: What's a better constant name?")
print("  BAD: max = 100")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_5_1 = "your_answer_here"  # e.g., "MAX_CONNECTIONS" or "MAX_RETRIES"
print(answer_5_1)

# Question 5.2
print("\nQ5.2: What's a better constant name?")
print("  BAD: timeout = 30")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_5_2 = "your_answer_here"
print(answer_5_2)

# Question 5.3
print("\nQ5.3: Replace magic number with constant:")
print("  BAD: if age >= 18:")
print("  YOUR ANSWER: (suggest a constant name): ", end="")
# TODO: Replace with your answer
answer_5_3 = "your_answer_here"
print(answer_5_3)

# ============================================================================
# Section 6: Collections
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 6: Collections")
print("=" * 70)

# Question 6.1
print("\nQ6.1: What's a better collection name?")
print("  BAD: user = []  (it's a list of users)")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_6_1 = "your_answer_here"  # e.g., "users"
print(answer_6_1)

# Question 6.2
print("\nQ6.2: What's a better dictionary name?")
print("  BAD: users = {}  (maps user_id to user object)")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_6_2 = "your_answer_here"
print(answer_6_2)

# Question 6.3
print("\nQ6.3: What's a better name?")
print("  BAD: data = set()  (stores unique email addresses)")
print("  YOUR ANSWER: ", end="")
# TODO: Replace with your answer
answer_6_3 = "your_answer_here"
print(answer_6_3)

# ============================================================================
# Suggested Solutions (Compare with your answers)
# ============================================================================

print("\n" + "=" * 70)
print("SUGGESTED SOLUTIONS")
print("Compare these with your answers!")
print("=" * 70)

solutions = {
    "1.1": "SECONDS_PER_DAY or seconds_in_day",
    "1.2": "user_data or user_profile",
    "1.3": "users (plural, since it's a list)",
    "1.4": "tax_amount or income_tax",

    "2.1": "is_active",
    "2.2": "has_premium_subscription or has_premium",
    "2.3": "has_verified_email or is_email_verified",
    "2.4": "is_enabled",

    "3.1": "calculate_total_price or calculate_price_with_tax",
    "3.2": "create_default_users",
    "3.3": "is_valid_email or validate_email_format",
    "3.4": "item_price, quantity, discount",

    "4.1": "User (PascalCase)",
    "4.2": "PaymentProcessor (noun, not verb)",
    "4.3": "User (singular, not plural)",
    "4.4": "EmailService (descriptive of purpose)",

    "5.1": "MAX_CONNECTIONS or MAX_RETRIES (be specific)",
    "5.2": "DEFAULT_TIMEOUT_SECONDS or CONNECTION_TIMEOUT",
    "5.3": "LEGAL_ADULT_AGE or MINIMUM_AGE",

    "6.1": "users (plural)",
    "6.2": "user_by_id or users_by_id",
    "6.3": "email_addresses or unique_emails",
}

print("\nSection 1: Variables")
for q in ["1.1", "1.2", "1.3", "1.4"]:
    print(f"  Q{q}: {solutions[q]}")

print("\nSection 2: Booleans")
for q in ["2.1", "2.2", "2.3", "2.4"]:
    print(f"  Q{q}: {solutions[q]}")

print("\nSection 3: Functions")
for q in ["3.1", "3.2", "3.3", "3.4"]:
    print(f"  Q{q}: {solutions[q]}")

print("\nSection 4: Classes")
for q in ["4.1", "4.2", "4.3", "4.4"]:
    print(f"  Q{q}: {solutions[q]}")

print("\nSection 5: Constants")
for q in ["5.1", "5.2", "5.3"]:
    print(f"  Q{q}: {solutions[q]}")

print("\nSection 6: Collections")
for q in ["6.1", "6.2", "6.3"]:
    print(f"  Q{q}: {solutions[q]}")

print("\n" + "=" * 70)
print("Quiz complete!")
print("\nKey Takeaways:")
print("  1. Variables: Use descriptive nouns")
print("  2. Booleans: Use is_/has_/can_/should_ prefixes")
print("  3. Functions: Use verb phrases (action words)")
print("  4. Classes: Use PascalCase nouns (singular)")
print("  5. Constants: Use UPPERCASE_WITH_UNDERSCORES")
print("  6. Collections: Use plural names")
print("  7. Be specific, not generic!")
print("=" * 70)
