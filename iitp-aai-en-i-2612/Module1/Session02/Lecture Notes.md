# Operators and Conditional Statements

## What You Will Learn in This Lesson

You already know how to run Python in **Google Colab**, store values in **variables**, and read user input with **`input()`**. You also know how to turn text into numbers using **`int()`** and **`float()`**.

Programs become useful when they **calculate** answers and **decide** what to do next. That is what this lesson covers.

In this lesson you will use **arithmetic operators** (including **integer division** and **remainder**), follow **operator precedence** so expressions evaluate in the right order, and build **boolean** checks with **comparison** and **logical** operators. You will write **`if`**, **`elif`**, and **`else`** blocks so your code follows a clear **business rule**, and you will **predict which branch** runs for a given input before you press Run.

By the end, you will be able to write small programs that compute a bill, check pass/fail rules, and choose different messages for different cases.

---

## What Is an Operator?

- **Official Definition:** An **operator** is a symbol that performs an operation on one or more **operands** (values or variables) in an **expression**.
- **In Simple Words:** Operators are the maths and logic symbols that tell Python to add, compare, or combine conditions.
- **Real-Life Example:** On a calculator, `+` means add. In Python, `total = price + tax` uses the same idea.

An **expression** is a combination of values, variables, and operators that produces a single result when Python evaluates it.

---

## Arithmetic Operators

Arithmetic operators work on numbers (`int` and `float`). They are the foundation for fees, discounts, averages, and EMI-style calculations.

| Operator | Name | Example | Result |
| --- | --- | --- | --- |
| `+` | Addition | `7 + 3` | `10` |
| `-` | Subtraction | `7 - 3` | `4` |
| `*` | Multiplication | `7 * 3` | `21` |
| `/` | Division (quotient as float) | `7 / 2` | `3.5` |
| `//` | **Floor division** (whole-number division) | `7 // 2` | `3` |
| `%` | **Modulo** (remainder) | `7 % 2` | `1` |
| `**` | Exponent (power) | `2 ** 3` | `8` |

### Division and Remainder in Plain Language

- **`/`** answers: “If I divide exactly, what is the quotient?” In Python 3 the answer is usually a **float**, even when the division is clean (`6 / 2` → `3.0`).
- **`//`** answers: “How many **whole** times does the divisor fit?” Extra decimal part is **dropped** (not rounded). Think **full packets** or **full teams** with no fractions.
- **`%`** answers: “What is **left over** after whole division?” Common for **odd/even**, seat rows, or change after paying with fixed notes.

![Division operators — slash gives a decimal quotient; double-slash counts whole groups; percent gives the remainder; example 53 students and 15 seats per bus](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session02/session02-arithmetic-div-mod.jpg)

```python
# Two exam totals and how many students shared the marks
total_marks = 247  # Sum of marks across students (example)
students = 5       # Number of students

# How many marks per student if we split equally (float division)
per_student_float = total_marks / students  # 49.4
print("Per student (exact division):", per_student_float)

# How many full groups of 5 students can get the same integer share using floor division
# (Here we reuse students as a simple divisor for demo)
full_groups = 12 // 5  # 2 full groups of 5 in 12 items
print("Full groups of 5 in 12:", full_groups)

# Remainder: items left after making full groups of 5
leftover = 12 % 5  # 2 items left
print("Leftover after groups of 5:", leftover)

# Power: compound growth example (small numbers for clarity)
years = 3
factor = 2 ** years  # 2 * 2 * 2 = 8
print("2 raised to power 3:", factor)
```

**How the code works:**

- Each line stores an expression result in a variable, then **labels** the print so output is readable.
- `/` keeps decimals; `//` keeps only the whole part; `%` keeps only the remainder.
- **`//` and `%` are a pair:** for positive integers, `(a // b) * b + (a % b) == a` when `b` is not zero.

### Quick Activity: Bus Seats and Leftover Students

A college trip has **53** students. Each mini-bus holds **15** students.

1. Use **`//`** to find how many buses are **full**.
2. Use **`%`** to find how many students still need a seat after filling full buses.
3. Print both with clear labels.

```python
students = 53   # Total students on the trip
bus_capacity = 15  # Seats per bus

full_buses = students // bus_capacity  # Whole buses filled
students_left = students % bus_capacity  # Students not in a full bus yet

print("Full buses:", full_buses)
print("Students beyond full buses:", students_left)
```

---

## Operator Precedence — Who Runs First?

- **Official Definition:** **Operator precedence** is the rule that decides which operations in an expression are evaluated before others.
- **In Simple Words:** Python follows maths habits: brackets first, then harder ops, then easier ones.
- **Real-Life Example:** In `100 + 20 * 18% GST`, you do not add 100 and 20 first in real billing—the multiplication order matters. Parentheses remove doubt.

**Order (highest to lowest, simplified for this course):**

1. **Parentheses** `( )`
2. `**` (exponent)
3. `*`, `/`, `//`, `%` (left to right among these)
4. `+`, `-` (left to right among these)

Comparison and logical operators sit **below** arithmetic in mixed expressions; when in doubt, use **parentheses** to show your intent.

### Predict, Then Run

Before running each cell, write the answer on paper, then check.

```python
# Expression 1: multiplication before addition
result_a = 10 + 2 * 3  # Same as 10 + (2 * 3) = 16, not 36
print("10 + 2 * 3 =", result_a)

# Expression 2: parentheses change the story
result_b = (10 + 2) * 3  # 12 * 3 = 36
print("(10 + 2) * 3 =", result_b)

# Expression 3: floor division and modulo bind like * and /
result_c = 20 // 3 + 1  # (20 // 3) + 1 = 6 + 1 = 7
print("20 // 3 + 1 =", result_c)

result_d = 20 % 3 * 2  # (20 % 3) * 2 = 2 * 2 = 4
print("20 % 3 * 2 =", result_d)
```

**How the code works:**

- Without parentheses, `*` and `//` happen before `+`.
- Parentheses are the clearest way to match a **word problem** to code.
- **Common mistake:** Assuming left-to-right for all operators. Python follows precedence rules, not just reading order.

### Quick Activity: GST on a Base Price

An item costs **₹800**. GST is **18%** of the base price.

1. Store `price = 800` and `gst_rate = 0.18`.
2. Write `total = price + price * gst_rate` (no extra brackets needed, but predict the value first).
3. Print labelled `base`, `gst_amount`, and `total` using separate variables for clarity.

```python
price = 800        # Base price in rupees
gst_rate = 0.18    # 18% as a decimal

gst_amount = price * gst_rate           # GST part only
total = price + gst_amount              # Same as price + price * gst_rate

print("Base price:", price)
print("GST amount:", gst_amount)
print("Total payable:", total)
```

---

## Comparison Operators — True or False

- **Official Definition:** **Comparison operators** compare two values and produce a **boolean** result: `True` or `False`.
- **In Simple Words:** They answer yes/no questions about numbers or text, without changing the variables.
- **Real-Life Example:** “Is your wallet balance **greater than or equal to** the ticket fare?” That is a comparison, not maths.

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 3` | `True` |
| `>` | Greater than | `10 > 3` | `True` |
| `<` | Less than | `10 < 3` | `False` |
| `>=` | Greater than or equal | `40 >= 40` | `True` |
| `<=` | Less than or equal | `35 <= 33` | `False` |

**Critical distinction:**

- **`=`** assigns a value to a variable (`marks = 70`).
- **`==`** checks whether two values are equal (`marks == 70` → `True` or `False`).

![Comparison and logical operators — equals assigns while double-equals compares; and, or, and not combine True-False conditions](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session02/session02-comparison-logical.jpg)

```python
math_marks = 78      # Marks scored in Mathematics
passing_marks = 40   # Minimum to pass

passed_math = math_marks >= passing_marks  # True if 78 >= 40
is_exactly_full = math_marks == 100        # False unless marks are 100

print("Passed Mathematics?", passed_math)
print("Scored full 100?", is_exactly_full)
```

**How the code works:**

- `math_marks >= passing_marks` builds a **boolean** you can print or use inside `if`.
- Comparisons **do not** change `math_marks`; they only **test** it.
- **Common mistake:** Writing `if marks = 70:` — assignment inside `if` is invalid; use `==`.

---

## Logical Operators — Combining Conditions

- **Official Definition:** **Logical operators** combine boolean expressions.
- **In Simple Words:** `and` needs every part true; `or` needs at least one part true; `not` flips the result.
- **Real-Life Example:** Scholarship might need **good marks and good attendance** (`and`). A late train might be accepted if **you have a valid ticket or a platform pass** (`or`).

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `and` | Both sides must be `True` | `True and False` | `False` |
| `or` | At least one side `True` | `True or False` | `True` |
| `not` | Reverses the boolean | `not True` | `False` |

```python
marks = 85           # Exam marks out of 100
attendance = 92        # Attendance percentage

# Scholarship rule: marks at least 80 AND attendance at least 75
scholarship_ok = (marks >= 80) and (attendance >= 75)
print("Eligible for scholarship?", scholarship_ok)

# Library fine waived if return is on time OR fine already paid (example flags)
on_time = False
fine_paid = True
waive_fine = on_time or fine_paid
print("Waive fine?", waive_fine)

# not: flip a single boolean
has_laptop = False
needs_lab_pc = not has_laptop
print("Needs lab PC?", needs_lab_pc)
```

**How the code works:**

- Parentheses around each comparison make long rules easy to read.
- `and` is strict—one `False` side makes the whole thing `False`.
- `or` is generous—one `True` side makes the whole thing `True`.

### Constructing Boolean Expressions for a Stated Rule

**Rule (in words):** A student may book the sports slot if age is **18 or above** **and** they signed the consent form.

```python
age = 19                 # Student age in years
consent_signed = True    # True if form is on file

may_book = (age >= 18) and consent_signed
print("May book sports slot?", may_book)
```

Change `age` to `17` on paper first—predict `may_book`, then test in Colab.

---

## Conditional Statements — `if`, `elif`, `else`

- **Official Definition:** A **conditional statement** runs a block of code only when a boolean **condition** is `True`.
- **In Simple Words:** Python chooses a path, like a railway sign: if the signal is green, go; else stop.
- **Real-Life Example:** If marks are at least 40, result is Pass; otherwise Fail.

### `if` and `else`

```python
marks = int(input("Enter your marks (0-100): "))  # Read marks as integer
passing_marks = 40                                 # College rule for pass

if marks >= passing_marks:
    # This block runs only when the condition is True
    print("Result: Pass")
    print("You meet the minimum marks rule.")
else:
    # This block runs only when the condition is False
    print("Result: Fail")
    print("Work on revision and practice tests.")
```

**How the code works:**

- Python checks `marks >= passing_marks` once.
- If `True`, the indented **if block** runs and the **else block** is skipped.
- If `False`, the if block is skipped and the **else block** runs.
- **Indentation (4 spaces)** shows which lines belong to which branch. Wrong indent causes errors or wrong logic.

### `elif` for More Than Two Outcomes

**Rule (in words):**

- Marks **90 and above** → Grade **A**
- Marks **75 to 89** → Grade **B**
- Marks **40 to 74** → Grade **C**
- Below **40** → **Fail**

Python checks from the **top**. The **first true** condition wins; later branches are skipped even if they would also be true.

```python
marks = int(input("Enter marks out of 100: "))  # Single exam score

if marks >= 90:
    grade = "A"  # Highest band first
    print("Grade:", grade)
elif marks >= 75:
    grade = "B"
    print("Grade:", grade)
elif marks >= 40:
    grade = "C"
    print("Grade:", grade)
else:
    grade = "Fail"
    print("Grade:", grade)
```

**How the code works:**

- Order matters: put **highest thresholds first** (`>= 90` before `>= 75`).
- Exactly **75** lands in **B** because `>= 90` is false and `>= 75` is true.
- **Common mistake:** Writing `if marks >= 40` before `if marks >= 90`—everyone with 90+ would be labelled **C** only.

![if elif else — Python checks from the top; the first true condition runs and lower branches are skipped for grade bands A B C or Fail](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session02/session02-if-elif-else-branches.jpg)

### Quick Activity: Train Concession Rule

**Rule:** Ticket price is **₹120**. If age is **below 12**, fare is **half**. If age is **12 or more**, fare is full price.

```python
age = int(input("Enter passenger age: "))  # Age in years
full_fare = 120                            # Normal ticket in rupees

if age < 12:
    fare = full_fare // 2  # Half fare using integer division
    print("Child concession applies.")
    print("Pay:", fare)
else:
    fare = full_fare
    print("Full fare applies.")
    print("Pay:", fare)
```

---

## Predicting Which Branch Runs

Before you run code, trace the **condition** with the given input. This is a skill examiners test and debuggers use daily.

### Trace Table (Paper Exercise)

For this structure, fill the **Branch taken** column for each input:

```python
x = 50  # Change x to each test value in your notebook: 15, 50, 80

if x >= 80:
    branch = "A"
elif x >= 40:
    branch = "B"
else:
    branch = "C"

print("Branch:", branch)
```

| Input `x` | `x >= 80`? | `x >= 40`? | Branch printed |
| --- | --- | --- | --- |
| 15 | False | False | C |
| 50 | False | True | B |
| 80 | True | (not checked) | A |

**Why 80 stops at A:** Once `if x >= 80` is true, Python does **not** evaluate lower `elif` lines for that run.

### Nested Conditions vs One Clear Chain

Prefer **one readable chain** for tier rules. Use **nested `if`** only when the second decision depends on the first being true.

```python
temperature = 38        # Body temperature in Celsius
has_fever = temperature > 37.5  # Simple fever check

if has_fever:
    if temperature >= 39:
        advice = "High fever — seek medical advice promptly."
    else:
        advice = "Mild fever — rest and monitor."
else:
    advice = "No fever range detected by this rule."

print(advice)
```

**How the code works:**

- Outer `if` gates the inner check.
- Inner `if` splits mild vs high **only when** fever is already true.

---

## Putting It Together — Pass, Attendance, and Fee Waiver

This program uses arithmetic, comparisons, and branching in one place.

**Rules:**

1. Passing marks: **40** or more in the exam.
2. Certificate of merit if marks are **85 or more** **and** attendance is **90% or more**.

```python
student_name = input("Enter student name: ")           # Text input
marks = int(input("Enter exam marks (0-100): "))       # Integer marks
attendance = float(input("Enter attendance %: "))      # Can be decimal like 92.5
passing_marks = 40                                     # Rule constant

print("----- Result for", student_name, "-----")

if marks >= passing_marks:
    print("Exam status: Pass")
else:
    print("Exam status: Fail")

if (marks >= 85) and (attendance >= 90):
    print("Merit certificate: Yes")
else:
    print("Merit certificate: No")
```

**How the code works:**

- Two separate `if` blocks implement **two independent rules**.
- The merit rule is one **boolean expression** with `and`.
- Labels in `print()` keep output readable for the user.

### Quick Activity: Overtime Pay Flag

**Rule:** A delivery partner worked **9** hours. Standard shift is **8** hours. If hours worked is **greater than** 8, print that overtime applies; else print regular shift only.

```python
hours_worked = 9    # Change to 8 or 7 to test other branches
standard_shift = 8

if hours_worked > standard_shift:
    print("Overtime pay rule applies.")
    extra_hours = hours_worked - standard_shift
    print("Extra hours:", extra_hours)
else:
    print("Regular shift only — no overtime by this rule.")
```

---

## Common Beginner Mistakes

- Using **`=`** instead of **`==`** inside conditions.
- **`elif` order wrong** for grade or discount tiers (check highest threshold first).
- Forgetting that **`/`** gives a float and **`//`** drops decimals—pick the operator that matches the word problem.
- Mixing **strings and numbers** in comparisons (`"40" >= 40` behaves differently from `40 >= 40`—avoid comparing unlike types).
- **`input()` returns str**—convert before arithmetic: `int(input(...))` when you need whole numbers.
- **Indentation errors**—lines inside `if` must align; Colab helps with visual indent guides.

---

## Debugging When the Wrong Branch Runs

- **Print the boolean:** `print(marks >= 40)` before the `if` to see what Python thinks.
- **Print variable values and types:** `print(marks, type(marks))` if the rule looks wrong.
- **Re-read the business rule** line by line and match each phrase to one condition.
- **Test boundary values:** exactly 40, 75, 90 for grade rules; one below and one above each cutoff.

---

## Practice Program: Fee Category by Age

**Rules:**

- Age **under 5**: ticket **free** (₹0)
- Age **5 to 17**: **child** fare ₹80
- Age **18 and above**: **adult** fare ₹150

```python
age = int(input("Enter age for museum ticket: "))  # Whole years

if age < 5:
    fare = 0
    category = "Toddler (free)"
elif age <= 17:
    fare = 80
    category = "Child"
else:
    fare = 150
    category = "Adult"

print("Category:", category)
print("Ticket fare (₹):", fare)
```

**How the code works:**

- `age < 5` is checked first for free entry.
- `age <= 17` catches children from 5 up to 17; adults fall through to `else`.
- **Trace** `age = 5` on paper: first condition false, second true → child fare.

---

## Key Takeaways

- **Arithmetic operators** let programs calculate; **`//`** and **`%`** answer whole groups and leftovers.
- **Operator precedence** and **parentheses** control the order of evaluation—predict before you run.
- **Comparison** and **logical** operators build boolean rules with `==`, `>=`, `and`, `or`, and `not`.
- **`if` / `elif` / `else`** turn rules into code; order of `elif` matters for tiered outcomes.
- Tracing **which branch runs** for sample inputs is how you verify logic before shipping a program.

These ideas carry forward whenever you write loops, functions, and later data checks—the computer always needs a clear **True/False** question before it chooses a path.

---

## Important Commands, Operators, and Terminologies

| Item | Kind | Quick meaning |
| --- | --- | --- |
| `+`, `-`, `*`, `/` | Arithmetic | Basic maths on numbers |
| `//` | Arithmetic | Whole-number (floor) division |
| `%` | Arithmetic | Remainder after division |
| `**` | Arithmetic | Power / exponent |
| `==`, `!=`, `>`, `<`, `>=`, `<=` | Comparison | Produce `True` or `False` |
| `and`, `or`, `not` | Logical | Combine boolean expressions |
| `if`, `elif`, `else` | Statement | Branching / decision structure |
| `True`, `False` | Boolean values | Outcome of comparisons and logic |
| `( )` | Grouping | Control precedence in expressions |
| `int()`, `float()` | Conversion | Turn `input()` text into numbers for maths |
| `print()` | Built-in | Show labelled output under the cell |