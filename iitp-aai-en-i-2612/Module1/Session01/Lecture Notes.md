# Introduction to Programming, Data Types and Type Conversion

## What You Will Learn in This Lesson

This is your first step into writing **Python**. You do not need any prior coding experience to follow along.

You have already seen how this programme is structured. Until now you have not written code yourself. This lesson is where that starts.

In this lesson you will learn what **programming** means, how to write and run Python in **Google Colab**, and how to keep **markdown cells** separate from **code cells**. You will print a **labelled** result, store values in **variables**, and read a value from the user with **input()**. You will also classify **int**, **float**, **str**, and **bool**, and **convert** between string, integer, and float.

By the end, you will be able to open Colab, run a cell, store data in named boxes, ask a question on the screen, and turn form-text into a number you can use.

---

## What Is Programming?

- **Official Definition:** **Programming** is the process of writing step-by-step instructions that a computer can understand and execute to perform a task.
- **In Simple Words:** Programming is like giving very clear directions to a machine that never guesses — it only does exactly what you tell it.
- **Real-Life Example:** Think of programming like writing a recipe for a cook. If you write "add salt," the cook adds salt. If you forget "turn on the gas," nothing gets cooked. Computers are the same — every step must be written clearly.

### Why Do We Need Programming?

- Almost everything digital around you runs on code — UPI payments, train ticket booking, WhatsApp, and the AI tools you will use later in this course.
- Programming teaches you to **break a big problem into small steps**. That skill is useful in exams, office work, and tech careers.
- A computer is fast, but it is also strict. Unclear steps become errors, not "common sense."

### What Is Python?

- **Official Definition:** **Python** is a high-level, general-purpose programming language known for its simple, readable syntax.
- **In Simple Words:** Python is a language humans use to talk to computers — and it reads almost like plain English.
- **Real-Life Example:** If programming languages were languages you speak, Python is like Hindi or English — easy to start with and used in many places.

- It is one of the most popular languages for **software development**, **data science**, and **AI**.
- You can start writing code in your browser on day one — no complicated installation needed.
- The syntax is beginner-friendly, so you can focus on **thinking logically** instead of fighting with complex rules.

---

## Setting Up Google Colab

Before you can run Python, you need a place to write it and execute it. For this course we use **Google Colab** — a free notebook in the browser. Open [https://colab.research.google.com/](https://colab.research.google.com/), sign in with Google, and you can run Python without installing anything on your laptop.

### What Is Google Colab?

- **Official Definition:** **Google Colab** is a free, browser-based notebook environment that runs **Python** on Google’s servers. A notebook is a file made of **cells**.
- **In Simple Words:** Colab is like a Google Doc for code. You type, press run, and the result appears below the cell.
- **Real-Life Example:** You do not buy a full kitchen to try one recipe. Colab is a shared kitchen already set up. You walk in and cook.

### What Is a Notebook Cell?

- **Official Definition:** A **cell** is one block in a notebook. It is either a **code cell** (Python that runs) or a **markdown cell** (notes for humans).
- **In Simple Words:** A cell is one box on the page. Some boxes are for code. Some boxes are for headings and explanation.
- **Real-Life Example:** In a school notebook, one page is sums and the next page is theory. Mixing sums into the theory page confuses the teacher. Mixing markdown into a code cell confuses Python.

**Two kinds of cells you must keep separate:**

- **Code cell** — Python that the computer executes. Use this for `print`, variables, and `input`.
- **Markdown cell** (also called a **text cell**) — headings and notes. This cell does **not** run as Python.

If you put `print("Hello")` in a markdown cell, nothing runs. If you put a heading in a code cell, Python shows an error. Mixing them is a common first-day mistake.

### How to Get Started on Google Colab

Follow these steps on a laptop or desktop browser:

1. Open [https://colab.research.google.com/](https://colab.research.google.com/) in Chrome or any modern browser.
2. Sign in with your Google account so the notebook can save.
3. Click **New notebook**. You get a file named `Untitled0.ipynb`.
4. Rename it at the top, for example `first_python.ipynb`. Spaces in the **file** name are fine. Spaces in **variable names** are not.
5. The first cell is usually a **code cell**. Click inside it to type Python.
6. Use **+ Code** to add another code cell. Use **+ Text** to add a markdown cell.
7. Click the cell, then press **Shift + Enter**, or click the play button on the left, to **run** it.
8. Read the **output under that same cell**. That area is the **console**.

### Running a Cell and Reading the Output

- **Official Definition:** **Running a cell** means sending that cell’s Python to the interpreter. The interpreter executes lines from top to bottom and shows **output** under the cell.
- **In Simple Words:** Typing is not enough. Run is like pressing Send on a message. Until you run, Python has not seen your code.
- **Real-Life Example:** Writing a UPI amount does nothing until you tap Pay. The receipt under the cell is your proof that Python ran.

- A number in square brackets, like `[1]`, is the **run order**, not a grade.
- A star `[*]` means Colab is still working. Wait, or stop the cell if it is stuck.
- If nothing appears, the cell may have no `print` and no visible result — or you did not click Run.

![Google Colab workflow — keep markdown cells for notes and code cells for Python; press Run or Shift+Enter; output appears under the code cell](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session01/session01-colab-cells-run.jpg)

### Your First Python Program

Type the following in a **code cell** and run it:

```python
# This is my very first Python program
# The print() function displays text on the screen
print("Hello, World!")  # This line prints a greeting message
```

**How the code works:**

- Lines starting with `#` are **comments** — notes for humans that Python ignores.
- `print()` shows output under the cell. The text in quotes is a **string**.
- When you run the cell, Python executes every line from top to bottom.

### Common Beginner Mistakes in Colab

- **Forgetting to run:** Typing code alone does nothing — you must press **Shift + Enter** or the play button.
- **Code in a markdown cell:** The cell looks like notes. Python never runs it.
- **Stuck on `[*]`:** An `input()` box is waiting, or the cell is busy. Type in the box, or stop the cell.
- **Spelling `print`:** Python is **case-sensitive** — `Print` causes an error.
- **Smart quotes:** Copy-pasting from Word or WhatsApp may change `"` to curly quotes. Type straight quotes from the keyboard.

### Quick Activity: Hello with Your Name

In Colab, add a **markdown** cell with the heading `My first notebook`. Below it, add a **code cell**. Print your name and your city on two separate lines. Run the code cell and confirm both lines appear **under** it.

```python
# Print my name on the first line
print("Rahul Sharma")  # Replace with your actual name

# Print my city on the second line
print("Patna")  # Replace with your actual city
```

**How the code works:**

- Each `print()` displays one line of output.
- Python runs both lines in order — first name, then city.

---

## Printing a Labelled Result

A number sitting alone on the screen is hard to understand. A **label** tells the reader what the number means.

### What Is the Console?

- **Official Definition:** The **console** is the text output area of a program. In Colab, it is the space **under** the code cell after you run it.
- **In Simple Words:** The console is where Python talks back to you.
- **Real-Life Example:** An ATM should print `Balance: 2500`, not only `2500`. You would not know if that is balance, withdrawal, or an error code.

### What Is a Labelled Result?

- **Official Definition:** A **labelled result** is output that includes both a description and a value, for example `Total marks: 85`.
- **In Simple Words:** Always say *what* you printed, not only the number.
- **Real-Life Example:** A fee receipt says `Amount: 12500`, not a lonely number in the corner.

```python
# Full starter script: print labelled results
print("Welcome to Python")  # Labelled greeting so the reader knows this is a welcome line
print("Total marks:", 85)  # Print a label, then a space, then the number 85
```

**How the code works:**

- Each `print` starts a new line under the cell.
- If you pass two things separated by a comma, Python prints them with a space in between.
- `"Total marks:"` is text. `85` is a number. Together they make a labelled result.

### Quick Activity: Labelled Print

In a new code cell, print your name with a label, for example `Student name: ...`. Run the cell and read the line under it.

```python
# Print a labelled name
print("Student name:", "Amit")  # Label first, then the name
```

**How the code works:**

- The comma separates the label from the value.
- You can later replace `"Amit"` with a **variable** — that is the next topic.

---

## Variables — Storing Information in Your Program

Once you can run code, the next step is to **store data**. A program that only prints fixed text cannot remember marks, fees, or a name you typed. For that, you need **variables**.

### What Is a Variable?

- **Official Definition:** A **variable** is a named reference that stores a value in a program's memory so it can be used later.
- **In Simple Words:** A variable is a labelled box where you keep a piece of information — like writing a name on a dabba and putting something inside it.
- **Real-Life Example:** At a kirana store, the shopkeeper writes "Rice — 2 kg" on a bag. The label is the variable name, and "2 kg" is the value.

![Variables as labelled boxes — the name is on the box, the value is inside; equals means assignment, not maths equality; a value can change, like a wallet balance](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session01/session01-variables-boxes.jpg)

### Creating a Variable in Python

```python
# Create a variable called age and store the number 22 in it
age = 22  # The = sign assigns the value on the right to the name on the left

# Create a variable called name and store text in it
name = "Priya"  # Text values must be wrapped in quotes

# Display what is stored in the variables, with labels
print("Age:", age)  # This prints the number 22 with a label
print("Name:", name)  # This prints the text Priya with a label
```

**How the code works:**

- `age = 22` creates a name `age` pointing to the value `22`.
- `name = "Priya"` stores text (a string) in the variable `name`.
- The `=` sign means **assignment**, not maths equality. Read it as "is assigned to."
- `print(age)` prints the **value**. `print("age")` prints the **letters** a-g-e because of the quotes.

### Variable Naming Rules

Follow these from day one:

- Names can contain letters, numbers, and underscores — but **cannot start with a number** (`score1` ✓, `1score` ✗).
- Names are **case-sensitive** — `Age` and `age` are different variables.
- Use **lowercase with underscores** for more than one word — `total_marks` is better than `TotalMarks` when you are learning.
- Use **descriptive names** — `student_marks` is better than `x`.
- Avoid Python **reserved words** like `print`, `if`, `else`, `True` as variable names.
- No spaces — `total marks` is invalid.

### Changing a Variable (Reassignment)

```python
# Start with a wallet balance of 500 rupees
balance = 500  # Initial value stored in balance

# Spend 120 rupees on lunch
balance = balance - 120  # Subtract 120 from the current balance

# Print the remaining balance with a label
print("Remaining balance:", balance)  # Output will show 380
```

**How the code works:**

- Variables are called "variable" because their value can **change**.
- `balance - 120` calculates the new amount, and `balance = ...` stores it back in the same variable.
- If you later write `balance = 900`, the old `380` is gone. The box keeps only the latest value.

### Several Variables Together

```python
# Store related details in named variables
student_name = "Aisha"  # Text stored in student_name
total_marks = 85  # Whole number stored in total_marks
passing_marks = 40  # Cut-off stored so we do not type 40 everywhere

# Display each value with a label
print("Student name:", student_name)  # Label plus the value from the box
print("Total marks:", total_marks)  # Label plus the stored marks
print("Passing marks:", passing_marks)  # Label plus the stored cut-off
```

**How the code works:**

- Each name is a different box. Changing `total_marks` does not change `passing_marks`.
- Named boxes make the program readable. A stray `85` in three places is easy to mistype as `58`.

### Quick Activity: Personal Info Card

Create variables for your name, age, and favourite subject. Print each one on a separate line with a **label**.

```python
# Store personal details in variables
my_name = "Amit"  # Your name as text
my_age = 19  # Your age as a whole number
fav_subject = "Mathematics"  # Your favourite subject as text

# Display each variable with a label
print("Name:", my_name)  # Shows your name
print("Age:", my_age)  # Shows your age
print("Favourite subject:", fav_subject)  # Shows your favourite subject
```

**How the code works:**

- Three boxes, three labelled prints.
- Replace the sample values with your own, then run the cell.

---

## Data Types — What Kind of Information Are You Storing?

Not all data is the same. Your age is a whole number, your name is text, fees can have paise, and whether you have a laptop is yes or no. Python needs to know **what type** of data you are storing.

### What Is a Data Type?

- **Official Definition:** A **data type** defines the kind of value a variable holds and what operations can be performed on it.
- **In Simple Words:** Data type is like labelling a dabba — "this one has numbers, that one has words."
- **Real-Life Example:** In a form, the "Age" field expects a number and the "Name" field expects text. Mixing them up causes errors — same in programming.

### Core Data Types You Will Use Today

| Data Type | What It Holds | Example |
|-----------|---------------|---------|
| **int** | Whole numbers (no decimals) | `25`, `0`, `-10` |
| **float** | Numbers with decimals | `3.14`, `99.5`, `12500.50` |
| **str** | Text (strings) | `"Hello"`, `"Patna"`, `"18"` |
| **bool** | True or False values | `True`, `False` |

**Important:** `"18"` is **str**, not **int**. Quotes make it text. You cannot add tax on `"18"` until you convert it.

![Core data types — int for whole numbers, float for decimals, str for text in quotes, bool for True or False; use type() to check; quoted 18 is str not int](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session01/session01-data-types.jpg)

### Examples and Checking Types

```python
# Integer, float, string, and boolean examples
age = 18  # int — whole number, no quotes
fees = 12500.50  # float — rupees and paise
course = "Applied AI"  # str — text in quotes
has_laptop = True  # bool — True or False (capital T and F)

# Use type() to check what kind of data each variable holds
print("age:", age, "type:", type(age))  # Shows the value and <class 'int'>
print("fees:", fees, "type:", type(fees))  # Shows the value and <class 'float'>
print("course:", course, "type:", type(course))  # Shows the value and <class 'str'>
print("has_laptop:", has_laptop, "type:", type(has_laptop))  # Shows the value and <class 'bool'>

# Looks like a number but it is str because of quotes
digit_text = "18"  # str — not int
print("digit_text:", digit_text, "type:", type(digit_text))  # Prove it is str
```

**How the code works:**

- Python detects the type based on how you write the value — decimals make a `float`, quotes make a `str`.
- `type()` tells you the data type — useful when debugging. A common mistake is storing a number as text (`"85"` instead of `85`) — then maths will not work.
- `True` and `False` are **not** strings. Do not write `"True"` if you need a boolean.
- `18` and `"18"` can look similar when printed. `type()` shows they are different.

### How to Choose a Type

- Count of seats, age in years, number of students → **int**
- Fees, temperature, height in cm → **float**
- Name, city, email, Aadhaar-style IDs (leading zeros) → **str**
- Yes/no flags such as has ID card, hostel required → **bool**

### Quick Activity: Guess the Type

For each of these, write the type **before** you run: `0`, `0.0`, `"0"`, `False`. Then print `type(...)` and check.

```python
# Guess first, then run
print(type(0))  # int — a whole number
print(type(0.0))  # float — a decimal, even if the extra part is zero
print(type("0"))  # str — quotes make it text
print(type(False))  # bool — True or False, no quotes
```

**How the code works:**

- `0` and `0.0` print similarly, but their types differ.
- `"0"` cannot be used in maths until you convert it.

---

## Reading a Value from the User

So far, values were typed inside the program. Real programs **ask** the user. In Colab, `input()` shows a box. Whatever you type becomes a value in the program.

### What Is Input and Output?

- **Official Definition:** **Input** is data a program receives from an external source (like the user). **Output** is data the program displays.
- **In Simple Words:** Input is when the program listens to you; output is when the program replies to you.
- **Real-Life Example:** At a railway counter, you tell the clerk your destination (input), and the clerk prints your ticket (output).

### The `print()` Function — Showing Output

You already used `print()` for labelled results. It can print text, numbers, and variables in one line.

```python
# Print multiple items in one line
name = "Sneha"  # Store name in a variable
age = 21  # Store age in a variable
print("Name:", name, "Age:", age)  # Prints: Name: Sneha Age: 21
```

**How the code works:**

- `print()` can take multiple items separated by commas.
- Python inserts a space between items. That is enough for a clear labelled line.

### The `input()` Function — Getting Input from the User

- **Official Definition:** `input(prompt)` pauses execution, shows `prompt`, reads one line from the user, and **always returns a string**.
- **In Simple Words:** `input` is the computer asking a question. The answer comes in as text, even if you typed digits.
- **Real-Life Example:** A railway booking form. You type your name and PNR. The form stores what you typed. It does not guess.

```python
# Ask the user to enter their name and city
student_name = input("Enter your name: ")  # Program waits; stores the typed line as text
city = input("Enter your city: ")  # Second question; stored separately

# Confirm what was stored, with labels
print("Student name:", student_name)  # Uses whatever name the user typed
print("City:", city)  # Uses whatever city the user typed
```

**How the code works:**

- `input()` shows a message and **waits** until you press Enter in the Colab box.
- Both values are **strings**, even if you type `25` as a city by mistake.
- If you run the cell and ignore the box, Colab stays on `[*]`. Complete the input or stop the cell.

![Input, convert, and print — input() always returns str even when you type digits; use int() or float() before maths; print() shows labelled output in the Colab console](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session01/session01-input-convert.jpg)

### Quick Activity: Name and Email

Ask for `full_name` and `email` using `input()`. Print both with labels.

```python
# Collect two text values from the user
full_name = input("Enter full name: ")  # Always stored as str
email = input("Enter email: ")  # Always stored as str

# Show labelled output
print("Full name:", full_name)  # Label plus name
print("Email:", email)  # Label plus email
```

**How the code works:**

- Two questions, two boxes, two labelled prints.
- No conversion is needed yet because name and email are meant to stay as text.

---

## Type Conversion — Changing String, Integer, and Float

User input is always a string. Marks, age, and fees need numbers. **Type conversion** (also called **casting**) changes the category without you retyping the value by hand.

### What Is Type Conversion?

- **Official Definition:** **Type conversion** creates a new value of another type using functions such as `int()`, `float()`, and `str()`.
- **In Simple Words:** Conversion is translating. `"25"` on a form becomes the number `25` so you can calculate.
- **Real-Life Example:** A fee receipt shows `12500.50` as text on paper. Accounts needs it as a number to add GST. Same digits, different type.

### Safe Conversions You Will Use

| From | To | Call | Result |
|------|----|------|--------|
| `"18"` | int | `int("18")` | `18` |
| `"18.5"` | float | `float("18.5")` | `18.5` |
| `18` | float | `float(18)` | `18.0` |
| `18.9` | int | `int(18.9)` | `18` (decimal part is dropped, not rounded) |
| `18` | str | `str(18)` | `"18"` |

**What fails:**

- `int("18.5")` errors because `"18.5"` is not a whole-digit string. Convert to float first if you need a number, then to int if you truly need a whole number.
- `int("eighteen")` errors. Words are not digits.
- `int("")` errors. An empty box is not a number.
- `"22" + 5` errors. `22 + 5` works after conversion.

```python
# input() always returns a string — convert before doing maths
age_text = input("Enter your age: ")  # User types 22, but Python stores "22" as text
age = int(age_text)  # Converts "22" to the number 22

fees_text = input("Enter fees in rupees: ")  # Also str, e.g. "12500.5"
fees = float(fees_text)  # Convert to float so paise is allowed

print("Age (int):", age, "type:", type(age))  # Labelled age after conversion
print("Fees (float):", fees, "type:", type(fees))  # Labelled fees after conversion
print("Age as text:", str(age))  # Convert int back to str when you need text
```

**How the code works:**

- Line 1 stores whatever the user typed, as **str**.
- `int(age_text)` fails if the user types `20 years` or `20.5`. Ask for digits only at this stage.
- `float(fees_text)` accepts `12500` and `12500.50`.
- `str(age)` is useful when you later build a sentence. For now, `print` can already mix labels and numbers.

### A Complete Example — Price with GST

This program asks for a price, converts it, calculates 18% GST, and prints labelled amounts.

```python
# Collect price as text, then convert so multiplication is allowed
price_text = input("Enter item price: ")  # str from the user, e.g. "499"
price = float(price_text)  # Convert to float so we can multiply

gst_rate = 0.18  # float stored in a named variable (18 percent)
gst_amount = price * gst_rate  # Multiplication needs numbers, not strings
total = price + gst_amount  # Add only after both values are numeric

print("Price:", price)  # Labelled original price
print("GST amount:", gst_amount)  # Labelled GST
print("Total to pay:", total)  # Labelled final amount
```

**How the code works:**

- If you skip `float(price_text)` and try to multiply the string, Python errors. Types must match the operation.
- Named variables `price`, `gst_rate`, `gst_amount`, and `total` make the bill readable.
- Output under the cell is your console receipt.

### Shorter Conversion — Convert in One Line

```python
# int() used directly on the result of input()
marks_obtained = int(input("Enter marks obtained: "))  # Convert in one step
total_marks = int(input("Enter total marks: "))  # Convert in one step

print("Marks obtained:", marks_obtained)  # Labelled int
print("Total marks:", total_marks)  # Labelled int
print("Type of marks obtained:", type(marks_obtained))  # Confirm it is int
```

**How the code works:**

- `int(input(...))` is two steps in one line: read str, then convert.
- If conversion fails, read the error, fix the typed value, run the cell again.

### Quick Activity: Marks Conversion

Ask for `marks_text` with `input()`. Convert with `int()`. Print `Marks:` and the integer. Then print `type` of both the original text and the converted value.

```python
# Keep the original text so you can compare types
marks_text = input("Enter marks: ")  # str
marks = int(marks_text)  # int

print("Marks:", marks)  # Labelled converted value
print("Original type:", type(marks_text))  # Should be str
print("Converted type:", type(marks))  # Should be int
```

**How the code works:**

- You still have `marks_text` after conversion. Conversion creates a **new** value. It does not rewrite the old box unless you assign back to the same name.

---

## Putting It All Together — Student Snapshot

Combine cells, labelled print, variables, input, types, and conversion in one notebook flow.

**Markdown cell (not Python):**

```text
# Practice: student snapshot
Enter values when the code cell asks. Read every labelled line under the cell.
```

**Code cell:**

```python
# Full practice script for this lesson
print("Student snapshot")  # Labelled title line on the console

full_name = input("Enter full name: ")  # str from the user
age = int(input("Enter age in years: "))  # convert str to int in one step
height_cm = float(input("Enter height in cm: "))  # convert str to float
has_id_card = True  # bool stored in a named variable

print("Name:", full_name)  # labelled str
print("Age:", age, "type:", type(age))  # labelled int plus classification
print("Height cm:", height_cm, "type:", type(height_cm))  # labelled float plus classification
print("Has ID card:", has_id_card, "type:", type(has_id_card))  # labelled bool plus classification
print("Age as text:", str(age))  # int to str conversion
```

**How the code works:**

- The markdown cell is only a heading. The code cell is the program.
- `int(input(...))` and `float(input(...))` convert immediately.
- You now have labelled console output and four types in one snapshot.

### Practice Program: Mini Admission Slip

```python
# Collect admission details from the user
student_name = input("Enter student name: ")  # str
city = input("Enter city: ")  # str
age = int(input("Enter age: "))  # str to int
fees = float(input("Enter fees: "))  # str to float
hostel_required = True  # bool for this practice

# Display a simple slip with labels
print("----- Admission slip -----")  # Heading line
print("Name:", student_name)  # str
print("City:", city)  # str
print("Age:", age, "type:", type(age))  # int plus type
print("Fees:", fees, "type:", type(fees))  # float plus type
print("Hostel required:", hostel_required, "type:", type(hostel_required))  # bool plus type
print("Age as text:", str(age))  # conversion back to str
```

**How the code works:**

- The program uses `input()` for text and numbers. Numbers are converted before they are stored in `age` and `fees`.
- Multiple `print()` calls format a clean slip. Labels make each line readable.

---

## Debugging Tips

When your code shows an error, do not panic — every programmer faces this daily.

- **Read the error message** — the last line usually tells you what went wrong.
- **Check spelling, quotes, and data types** — use `type()` if maths fails unexpectedly.
- **Check the cell type** — Python in a markdown cell will not run.
- **Check `input()`** — a stuck `[*]` often means the box is waiting.
- **Test small pieces first** in Colab before combining into one big cell.
- **Use `print()` to debug** — print variable values mid-program to see what Python is storing.

---

## Key Takeaways

- **Programming** means writing clear step-by-step instructions for a computer. **Python** is a beginner-friendly language widely used in software and AI.
- **Google Colab** lets you write and run Python in the browser. Keep **markdown cells** for notes and **code cells** for Python. Run a cell and read the output **under** it.
- **Variables** store data in named boxes. Follow lowercase names with underscores. `=` means assignment, not maths equality.
- **Data types** `int`, `float`, `str`, and `bool` define what kind of data you are storing. Use `type()` to check.
- **`input()`** always returns text. Use **`int()`**, **`float()`**, and **`str()`** to convert before you calculate. Use **`print()`** with a **label** so the result is readable.

These building blocks prepare you for **operators** and **if / elif / else** in the next lesson, where stored values will be used to calculate and to make decisions, not only to print.

---

## Important Commands, Libraries, and Terminologies

| Term / Command | What It Does |
|----------------|--------------|
| `print()` | Displays a labelled (or plain) result on the console |
| `input()` | Takes one line of text input from the user |
| `type()` | Shows the data type of a value |
| `int()` | Converts a value to a whole number (integer) |
| `float()` | Converts a value to a decimal number |
| `str()` | Converts a value to text |
| **Variable** | A named container that stores a value |
| **Assignment (`=`)** | Stores a value into a variable |
| **int** | Data type for whole numbers (e.g., `42`) |
| **float** | Data type for decimal numbers (e.g., `3.14`) |
| **str** | Data type for text/strings (e.g., `"Hello"`) |
| **bool** | Data type for `True` or `False` |
| **Comment (`#`)** | A note for humans that Python ignores |
| **Google Colab** | Free browser notebook at [colab.research.google.com](https://colab.research.google.com/) |
| **Code cell** | Cell that executes Python |
| **Markdown cell** | Cell for headings and notes; does not execute Python |
| **Console** | Output area under a code cell |
| **Type conversion** | Changing a value from one data type to another |
