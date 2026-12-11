# Functions, Parameters, Return Values and Function Composition

## What You Will Learn in This Lesson

You already write **loops** over lists, **branch** with `if`, and store data in **variables**. Those skills live in one long cell unless you **name** a reusable piece of work.

A **function** is that named piece: it takes **inputs**, runs a small recipe, and can **return** a result. You will call functions with **positional** and **keyword** arguments, give **default** values, see why a name created **inside** a function is invisible **outside**, and **refactor** copied code into one function. You will also **compose** functions — call one from another — so a GST helper can sit inside a bill helper.

By the end, you will replace three copy-pasted GST calculations with one function you can call in different ways.

---

## Why Functions Matter

- Repeating the same five lines for every student or every product invites typos.
- A clear name (`gst_amount`, `is_pass`) documents **intent**.
- Later, APIs, tests, and agents all talk to **functions**. Today you learn the shape they share.

A loop repeats **the same cell**. A function lets you run that idea **from many cells**, with different inputs.

---

## What Is a Function?

- **Official Definition:** A **function** is a named, reusable block that accepts **parameters**, executes statements, and optionally **returns** a value.
- **In Simple Words:** A function is a small machine. You put values in; you get a result out.
- **Real-Life Example:** A UPI “Pay” button. You pass amount and UPI ID; the app returns success or failure. You do not rewrite the payment code for every shop.

![A function takes inputs and returns a result — like a GST machine with price and rate in, amount out](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session06/session06-function-return.jpg)

```python
def gst_amount(price, rate):  # Define the function; price and rate are parameters
    tax = price * rate  # Local calculation
    return tax  # Send the result back to the caller

bill_tax = gst_amount(1000, 0.18)  # Call: 1000 and 0.18 are arguments
print("GST:", bill_tax)  # 180.0
```

**How the code works:**

- **`def`** starts a definition. The colon and indent mark the body.
- **Parameters** (`price`, `rate`) are names **inside** the function.
- **Arguments** (`1000`, `0.18`) are the actual values you pass at the **call**.
- **`return`** hands a value back. Without `return`, the call gives **`None`**.
- **Common mistake:** Printing inside the function and forgetting `return` when you need the number for later maths.

---

## Parameters vs Arguments

| Word | Where it lives | Meaning |
| --- | --- | --- |
| Parameter | In the `def` line | Placeholder name |
| Argument | In the call | Actual value |
| Return value | After `return` | Result the caller stores |

```python
def full_name(first, last):  # first and last are parameters
    return first + " " + last  # Build one string

label = full_name("Priya", "Singh")  # Two arguments in order
print(label)  # Priya Singh
```

**How the code works:**

- Defining a function does **not** run the body. Only a **call** runs it.
- You can call the same function many times with different arguments.

### Quick Activity: Pass / Fail Helper

```python
def is_pass(marks, cutoff):  # Two parameters
    return marks >= cutoff  # Boolean result

print(is_pass(72, 40))  # True
print(is_pass(38, 40))  # False
```

---

## Positional and Keyword Arguments

- **Official Definition:** A **positional** argument is matched by **order**. A **keyword** argument is matched by **name** (`param=value`).
- **In Simple Words:** Position = “first slot, second slot.” Keyword = “this name gets this value.”
- **Real-Life Example:** A form labelled **Name** and **City** is keyword-style. A queue of two blanks with no labels is positional-style.

![Positional, keyword, and default arguments — order, named slots, and a fallback city](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session06/session06-args-defaults.jpg)

```python
def greet(name, city):  # Two required parameters
    return f"Hello {name} from {city}"  # One sentence

print(greet("Ananya", "Patna"))  # Positional: name then city
print(greet(city="Patna", name="Ananya"))  # Keyword: order can swap
print(greet("Ananya", city="Patna"))  # Mix: positional first, then keyword
```

**How the code works:**

- After the first keyword argument, remaining arguments must also be keywords.
- **Common mistake:** `greet(name="Ananya", "Patna")` — a positional after a keyword is a **SyntaxError**.

---

## Default Parameter Values

- **Official Definition:** A **default** is a value used when the caller **omits** that argument.
- **In Simple Words:** If they do not pass city, assume Patna.
- **Real-Life Example:** A college form pre-fills **Country: India**. Students only type a different country when needed.

```python
def greet(name, city="Patna"):  # city has a default
    return f"Hello {name} from {city}"  # Same body

print(greet("Ananya"))  # Uses Patna
print(greet("Ananya", "Delhi"))  # Overrides the default
print(greet("Ananya", city="Mumbai"))  # Keyword override
```

**How the code works:**

- Parameters **with** defaults must sit **after** parameters without defaults: `def f(a, b=1)` is valid; `def f(a=1, b)` is not.
- Defaults are best as **immutable** values (`str`, `int`, `None`). Avoid a default of `[]` until you learn why it is shared.

### Quick Activity: Fee with Optional Late Fine

```python
def total_fee(base, late_fine=0):  # Fine is optional
    return base + late_fine  # Simple sum

print(total_fee(45000))  # 45000
print(total_fee(45000, 500))  # 45500
```

---

## Return vs Print

`print` shows a value on the screen. `return` gives a value to **other code**.

```python
def add_print(a, b):  # Demonstrates print-only
    print(a + b)  # Shows the number; function still returns None

def add_return(a, b):  # Useful version
    return a + b  # Caller can store it

x = add_print(2, 3)  # Prints 5
print("x is", x)  # x is None

y = add_return(2, 3)  # Silent unless we print y
print("y is", y)  # y is 5
print("double", y * 2)  # 10 — only works because we returned
```

**How the code works:**

- Use **`print`** for people. Use **`return`** for programs.
- You can print the returned value at the call site when you want both.

---

## Local Scope — Names Inside Stay Inside

- **Official Definition:** A variable assigned **inside** a function has **local scope**. It exists only while that call runs.
- **In Simple Words:** Names created in the kitchen stay in the kitchen. The dining hall cannot see them.
- **Real-Life Example:** A locker inside the gym. You cannot open it from the library.

![Local variables stay inside the function — score is not visible outside; NameError](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session06/session06-scope.jpg)

```python
def record_score():  # No parameters
    score = 90  # Local name
    return score  # Export the value, not the name

result = record_score()  # result is 90 in the outer code
print("Returned:", result)  # Works

# print(score)  # NameError — score was never defined here
```

**How the code works:**

- **`return`** is how you share a **value**. You do not share the inner **name**.
- A name in the outer cell can be **read** inside a function, but assigning inside creates a **new local** unless you use tools you will meet later (`global` is not needed in this lesson).

```python
cutoff = 40  # Outer name

def is_pass(marks):  # Parameter marks is local
    return marks >= cutoff  # Reading cutoff from outside is allowed here

print(is_pass(72))  # True
```

**Common mistake:** Expecting `score` to exist after the function ends. If you need it, **return** it and store it in a new outer name.

### Quick Activity: Predict the Error

```python
def make_label(name):  # Parameter
    tag = "ID-" + name  # Local
    return tag  # Give the string back

label = make_label("Ravi")  # Outer name label
print(label)  # ID-Ravi
# What happens if you print(tag)? Write the error name before you uncomment.
```

---

## Refactor Repeated Code into a Function

**Refactor** means change the **shape** of the code without changing what it **does** — here, one function instead of copy-paste.

**Before** (repeated block):

```python
price1 = 499  # First item
tax1 = price1 * 0.18  # Copy
print("Item 1 GST", tax1)  # Copy

price2 = 1299  # Second item
tax2 = price2 * 0.18  # Same formula again
print("Item 2 GST", tax2)  # Same print pattern
```

**After:**

```python
def gst_amount(price, rate=0.18):  # Default Indian GST demo rate
    return price * rate  # Single formula

def print_item_gst(item_no, price):  # Uses the helper
    tax = gst_amount(price)  # Composition: call another function
    print("Item", item_no, "GST", tax)  # One print style
    return tax  # Caller can still total later

t1 = print_item_gst(1, 499)  # First item
t2 = print_item_gst(2, 1299)  # Second item
print("GST total", t1 + t2)  # Uses returned numbers
```

**How the code works:**

- If the rate changes, you edit **one** default — not every cell.
- `print_item_gst` **calls** `gst_amount`. That is **function composition**: building a larger step from smaller named steps.

---

## Function Composition

- **Official Definition:** **Composition** is using the return value of one function as input to another (or calling one function from inside another).
- **In Simple Words:** Pipe machines together. GST out of the first machine goes into the bill machine.
- **Real-Life Example:** `discount` then `gst` then `round` — checkout does not redo all maths in one giant blob.

```python
def discount_price(price, percent):  # percent as 10 for 10%
    return price * (1 - percent / 100)  # Reduced price

def gst_amount(price, rate=0.18):  # Reused helper
    return price * rate  # Tax on the given price

def final_bill(price, off_percent):  # Orchestrates the two
    after_off = discount_price(price, off_percent)  # First machine
    tax = gst_amount(after_off)  # Second machine uses the first result
    return after_off + tax  # Payable amount

payable = final_bill(1000, 10)  # 10% off, then 18% GST on 900
print("Payable:", payable)  # 1062.0
```

**How the code works:**

- Each function does **one job**. `final_bill` only **orders** the jobs.
- Test small functions first (`discount_price(1000, 10)` should be `900`), then compose.

---

## Functions with Lists (Short Connection)

Functions can take a list and use a loop inside.

```python
def list_total(nums):  # Parameter is a list
    total = 0  # Local running sum
    for n in nums:  # Loop you already know
        total = total + n  # Trace locally
    return total  # Outer code gets one number

print(list_total([10, 20, 30]))  # 60
```

**How the code works:**

- `total` inside `list_total` does not clash with a `total` you might have in another cell after the call ends.

---

## Common Beginner Mistakes

- Using **`print`** when the next line needs a number — **`return`** instead.
- Forgetting `()` when calling: `gst_amount` is the function object; `gst_amount(100, 0.18)` runs it.
- Positional arguments in the **wrong order** (`gst_amount(0.18, 1000)`).
- Expecting inner names (`tax`, `score`) to exist outside — **scope**.
- Copy-pasting a block four times instead of **one function** and four calls.

---

## Practice Program: Marks Report Helpers

```python
def is_pass(marks, cutoff=40):  # Default pass mark
    return marks >= cutoff  # Boolean

def grade_band(marks):  # Compose with is_pass
    if not is_pass(marks):  # Reuse the helper
        return "F"  # Fail band
    if marks >= 80:  # Distinction-style band
        return "A"  # High
    if marks >= 60:  # Mid
        return "B"  # Medium
    return "C"  # Pass but lower band

def report_line(name, marks):  # Formats one student
    band = grade_band(marks)  # Composition
    status = "Pass" if is_pass(marks) else "Fail"  # Composition again
    return f"{name}: {marks} ({band}, {status})"  # One labelled string

students = [  # List of pairs
    ("Meera", 88),  # Sample
    ("Rahul", 72),  # Sample
    ("Sana", 39)  # Sample
]

for name, marks in students:  # Unpack each pair
    print(report_line(name, marks))  # Three different calls, one function
```

**How the code works:**

- `grade_band` and `report_line` do not copy the pass rule. They **call** `is_pass`.
- Changing `cutoff` in one default updates every composed function that uses it.

---

## Key Takeaways

- **`def`** names a recipe; a **call** runs it with **arguments**.
- **`return`** sends a value to the caller; **`print`** only shows it.
- Calls can be **positional**, **keyword**, or mixed; **defaults** fill omitted arguments.
- Names assigned inside a function are **local** — return the value if the outside world needs it.
- **Refactor** copy-paste into one function; **compose** by calling helpers from a larger function.

Upcoming lessons will put functions in files, add type hints, and catch errors. The shape stays the same: inputs, body, return.

---

## Important Commands, Methods, and Terminologies

| Item | Kind | Quick meaning |
| --- | --- | --- |
| `def name(params):` | Keyword | Define a function |
| Parameter | Idea | Placeholder in `def` |
| Argument | Idea | Value at the call |
| `return` | Keyword | Send a value back |
| `None` | Value | Result when nothing is returned |
| Keyword argument | Call style | `name=value` |
| Default | `def` | Value used if argument omitted |
| Local scope | Rule | Inner names stay inside the call |
| Composition | Design | One function calls another |
