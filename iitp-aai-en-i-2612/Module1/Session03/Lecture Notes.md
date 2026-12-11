# Data Structures in Python I: Strings

## What You Will Learn in This Lesson

You already store numbers and text in **variables**, compare values with **operators**, and branch with **`if`**. Many real inputs—names, emails, addresses, ticket IDs—arrive as **text**, not as maths.

In Python, text is stored in the **`str`** type. This lesson shows how to **build readable sentences** with **f-strings**, **clean messy text** with string **methods**, and **pull out parts** of a string using **indexing** and **slicing**.

By the end, you will format a receipt-style message, normalise user-typed text, and extract a substring such as an area code or file extension from a longer string.

---

## What Is a String?

- **Official Definition:** A **string** (`str`) is an ordered sequence of characters used to represent text.
- **In Simple Words:** A string is text inside quotes—letters, digits, spaces, and symbols that Python treats as one value.
- **Real-Life Example:** Your name on an exam hall ticket, a UPI note, or a railway PNR are all strings in a computer system.

```python
course_name = "Applied AI"  # Double quotes
batch_code = 'IITP-2612'    # Single quotes also work for str

print(type(course_name))  # <class 'str'>
print(type(batch_code))   # <class 'str'>
```

**How the code works:**

- Either `'` or `"` can wrap text; pick one style and stay consistent in a notebook.
- `type()` confirms the value is `str`, not `int` or `float`.
- **Common mistake:** Forgetting quotes—`name = Rahul` is an error; `name = "Rahul"` is correct.

Strings are **immutable**: you do not change characters inside the same string object—you build **new** strings (for example after `.upper()` or slicing).

---

## Why Strings Matter in Programs

- User input from forms is almost always **text** first, even when it looks like a number (`"9876543210"`).
- Labels in `print()` and messages you show on screen are strings.
- Later you will read **files**, **APIs**, and **JSON**—much of that data is string-shaped before you convert it.

You already used strings in `print("Hello")` and in `input()`. This lesson goes deeper on **working with** the text itself.

---

## Creating Readable Output with f-strings

- **Official Definition:** An **f-string** (formatted string literal) is a string prefix `f` that lets you embed **expressions** inside `{ }` braces.
- **In Simple Words:** You write one sentence and drop variables inside it—Python fills the blanks at run time.
- **Real-Life Example:** A fee receipt that prints name, amount, and date in one line instead of many separate `print()` calls.

![f-strings — prefix f lets you embed variables and expressions inside curly braces in one readable sentence](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session03/session03-fstrings.jpg)

### Basic f-string

```python
student_name = "Ananya"  # Text value
marks = 88               # Integer marks

# f before the opening quote enables {expressions} inside
message = f"{student_name} scored {marks} marks"
print(message)  # Ananya scored 88 marks
```

**How the code works:**

- The `f` prefix tells Python to evaluate each `{...}` expression and convert it to text.
- You can put variables, literals, and simple expressions like `{marks + 2}` inside braces.
- **Common mistake:** Forgetting the `f`—then `{student_name}` prints literally with braces.

### Expressions inside braces

```python
price = 499.0   # Item price in rupees
qty = 3         # Quantity purchased

# Arithmetic inside an f-string is allowed
line_total = f"Line total: Rs {price * qty}"
print(line_total)  # Line total: Rs 1497.0

# Call str methods inside f-strings
title = "python strings"
print(f"Topic today: {title.title()}")  # Topic today: Python Strings
```

**How the code works:**

- Python evaluates `price * qty` first, then inserts the result into the sentence.
- You may call methods like `.title()` inside `{ }` when you need formatted text in one line.

### Quick Activity: ID Card Line

Store your `full_name`, `roll_number`, and `city` in variables. Build **one** f-string that prints a single line like: `Roll 42 — Priya Singh (Patna)`.

```python
full_name = "Priya Singh"   # Replace with your name
roll_number = 42            # Example roll number
city = "Patna"              # Replace with your city

id_line = f"Roll {roll_number} — {full_name} ({city})"
print(id_line)
```

---

## Older Styles (Know They Exist)

You may see **comma** `print` and **`.format()`** in older code. f-strings are the default choice for new notebooks in this course.

```python
name = "Ravi"  # Student name
age = 20       # Age in years

print("Name:", name, "Age:", age)           # Comma style
print("Name: {} Age: {}".format(name, age))  # format() style
print(f"Name: {name} Age: {age}")            # f-string — preferred
```

---

## String Methods — Cleaning and Shaping Text

- **Official Definition:** A **method** is a function attached to an object; string methods start from a `str` value and return a **new** string.
- **In Simple Words:** You call `some_text.method_name()` to transform text without rewriting it character by character.
- **Real-Life Example:** Tidying a registration form: trim extra spaces, fix ALL CAPS names, or compare emails case-insensitively.

![String methods — strip and title turn messy form text into display-ready names; other methods change case or search inside text](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session03/session03-string-methods.jpg)

### Changing case

| Method | Effect | Example result for `"hello Python"` |
| --- | --- | --- |
| `.upper()` | ALL CAPS | `"HELLO PYTHON"` |
| `.lower()` | all small | `"hello python"` |
| `.title()` | Each Word Capitalised | `"Hello Python"` |
| `.capitalize()` | First char upper, rest lower | `"Hello python"` |

```python
raw_name = "  ananya VERMA  "  # Messy user input

clean_name = raw_name.strip()       # Remove leading/trailing spaces
proper_name = clean_name.title()    # Title case for display

print("Original:", repr(raw_name))   # repr shows spaces clearly
print("Display name:", proper_name)
```

**How the code works:**

- `.strip()` removes whitespace from **both ends** (not always the middle).
- `.title()` returns a **new** string; `raw_name` is unchanged unless you reassign.
- `repr(...)` helps you **see** hidden spaces during debugging.

### Checking and searching

```python
email = "student@college.edu"  # Sample email

print(email.startswith("student"))  # True — begins with this text
print(email.endswith(".edu"))       # True — ends with this suffix
print("@" in email)                 # True — membership with in

print(email.find("college"))        # Index where "college" starts, or -1 if missing
```

**How the code works:**

- `in` and methods like `startswith` return **boolean** values you can use in `if`.
- `.find()` returns the **index** of the first match or `-1` when not found.

### Quick Activity: Normalise a City Name

```python
city_input = "  NEW DELHI  "  # Simulated form field

normalised = city_input.strip().title()
print(normalised)  # New Delhi
```

Write one line that chains **strip** and **title**. Predict the output before running.

---

## Indexing — Accessing One Character

- **Official Definition:** **Indexing** selects a single character from a string using its **position** (index).
- **In Simple Words:** Each character has a seat number; use square brackets `[ ]` to pick one seat.
- **Real-Life Example:** The first digit of a PIN code, or the last letter of a surname initial.

Python uses **zero-based** indexing: the first character is index `0`.

```python
code = "IITP2612"  # Batch code string

first_char = code[0]   # I
second_char = code[1]  # I
last_char = code[-1]   # 2 — negative index counts from the end

print(first_char, second_char, last_char)
```

**How the code works:**

- `code[0]` is the character at the start; `code[-1]` is the last character.
- **Negative indices** walk backward: `-1` last, `-2` second from end.
- **Common mistake:** `code[10]` on a short string raises **IndexError**—the seat does not exist.

### Quick Activity: Initials

```python
full_name = "Rahul Kumar"  # Space between first and last name

initial_first = full_name[0]        # First character of full string
initial_last = full_name[-1]     # Last character (last letter of Kumar)

print(f"Initials hint: {initial_first}.{initial_last}")
```

For a better last initial, use slicing in the next section to target the letter after the space.

---

## Slicing — Taking a Substring

- **Official Definition:** **Slicing** extracts a contiguous substring using `[start:stop]` or `[start:stop:step]` inside square brackets.
- **In Simple Words:** Cut a piece of text from position `start` up to (but not including) `stop`.
- **Real-Life Example:** Show only the last four digits of a phone number, or the file extension `.pdf` from a filename.

### Basic slice rules

- `text[start:stop]` — characters from `start` up to **but not including** `stop`.
- Omitted `start` means beginning; omitted `stop` means end.
- `text[:]` copies the whole string.

![String slicing — start:stop selects a substring; phone[-4:] masks all but the last four digits; omit start or stop to reach an end](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session03/session03-string-slicing.jpg)

```python
phone = "9876543210"  # Ten-digit string

last_four = phone[-4:]      # Characters from index -4 to end
print("Last four digits:", last_four)  # 3210

first_three = phone[:3]     # First three digits
print("First three:", first_three)    # 987
```

**How the code works:**

- `phone[-4:]` starts four characters from the end and runs to the finish—ideal for masked displays.
- `phone[:3]` starts at 0 and stops before index 3.

### Slice with step

```python
word = "Python"  # Six letters

every_second = word[::2]   # P, t, o — step 2
reversed_word = word[::-1] # nohtyP — step -1 reverses

print(every_second)
print(reversed_word)
```

**How the code works:**

- The optional third number is **step**. A negative step walks backward.
- Slicing never raises **IndexError** for out-of-range stops—it clips safely.

### Extracting from structured text

```python
filename = "report_2026.pdf"  # File name with extension

dot_index = filename.find(".")           # Position of the dot
name_part = filename[:dot_index]          # Text before dot
extension = filename[dot_index + 1:]     # Text after dot

print("Name:", name_part)        # report_2026
print("Extension:", extension)   # pdf
```

**How the code works:**

- `.find(".")` locates the separator; slicing splits **name** vs **extension**.
- `dot_index + 1` skips the dot itself in the extension slice.

### Quick Activity: Domain from Email

```python
email = "learner@iitp.ac.in"  # Sample email address

at_pos = email.find("@")              # Index of @
domain = email[at_pos + 1:]           # Everything after @

print("Domain:", domain)  # iitp.ac.in
```

---

## Putting It Together — Formatted Report Line

```python
raw_title = "  INTRODUCTION TO AI  "  # Untidy heading from a form
student = "Meera"                      # Student name
score = 91                             # Exam score out of 100

heading = raw_title.strip().title()    # Clean heading text
status = "Distinction" if score >= 85 else "Pass"  # Simple branch on score

summary = f"{heading}: {student} — {score} marks ({status})"
print(summary)
```

**How the code works:**

- Methods prepare text; f-string presents it in one readable line.
- An `if` expression inside f-string braces is allowed for simple labels.

---

## Common Beginner Mistakes

- Using `+` to join many values instead of one clear **f-string**—works, but harder to read.
- Expecting `.strip()` to remove **middle** spaces—it usually trims ends only.
- Confusing **index** (one character) with **slice** (substring)—`s[2]` vs `s[2:5]`.
- Forgetting that indices start at **0**, not 1.
- Modifying a string “in place”—strings are **immutable**; assign the result: `name = name.strip()`.

---

## Practice Program: Enrolment Summary

```python
# Simulated messy enrolment data
raw_name = "  arjun   NAIR  "
raw_roll = "  IITP-24-0198  "
program = "Applied AI"

# Normalise text fields
clean_name = raw_name.strip().title()
clean_roll = raw_roll.strip().upper()

# Slice batch year digits from roll (example positions — adjust if format changes)
year_part = clean_roll[5:7]  # Characters at index 5 and 6 in this sample

# Formatted output
print(f"Student: {clean_name}")
print(f"Roll: {clean_roll}")
print(f"Program: {program}")
print(f"Batch year hint from roll: 20{year_part}")
```

**How the code works:**

- **strip**, **title**, and **upper** prepare display-friendly fields.
- **Slicing** pulls a short substring when the roll code has a fixed pattern.
- **f-strings** combine everything for the final lines.

Change `raw_name` and `raw_roll` with your own sample values and trace which indices your slice uses.

---

## Key Takeaways

- **`str`** holds text; quotes are required, and strings are **immutable**.
- **f-strings** (`f"..."`) embed variables and expressions for clear, labelled output.
- **Methods** like `.strip()`, `.lower()`, `.title()`, and `.find()` clean and inspect text.
- **Indexing** `s[i]` picks one character; **negative** indices count from the end.
- **Slicing** `s[start:stop]` extracts substrings—for masks, extensions, and domains.

Lists and dictionaries come next as collections of values; they still rely on strings for names, keys, and messages you show to users.

---

## Important Commands, Methods, and Terminologies

| Item | Kind | Quick meaning |
| --- | --- | --- |
| `str` | Data type | Text in quotes |
| `f"..."` | String format | Embed `{variables}` and `{expressions}` |
| `.strip()` | Method | Remove leading/trailing whitespace |
| `.upper()`, `.lower()`, `.title()` | Methods | Change letter casing |
| `.startswith()`, `.endswith()` | Methods | Test beginning or end of text |
| `.find(sub)` | Method | Index of substring or `-1` |
| `in` | Operator | Membership test for substring |
| `s[i]` | Index | One character at position `i` |
| `s[start:stop]` | Slice | Substring from start up to stop |
| `s[::-1]` | Slice | Reverse string with step `-1` |
| `repr(s)` | Built-in | Show quotes and spaces for debugging |