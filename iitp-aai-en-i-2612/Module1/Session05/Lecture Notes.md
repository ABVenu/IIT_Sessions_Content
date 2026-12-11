# Control Flow in Python: Loops

## What You Will Learn in This Lesson

You already store many values in **lists** and labelled fields in **dictionaries**. You also **branch** with **`if` / `elif` / `else`**. Those tools still do each action **once**.

Real work repeats: print every name on a roll, add every mark, keep asking until the user types a valid city. That is what a **loop** does.

In this lesson you will write a **`for`** loop over a sequence, **trace** how a variable changes on each round, write a **`while`** loop that **stops** on a clear condition, spot what makes a loop **never end**, use **`break`** and **`continue`**, and **choose** `for` or `while` depending on whether you already know how many times to repeat.

By the end, you will walk a class list, total a bill, and stop reading input when a sentinel value appears.

---

## Why Loops Matter

- Copy-pasting the same `print` ten times is slow and error-prone. A loop writes the idea **once**.
- Lists and dictionaries you built earlier become useful when you can **visit every item**.
- Later, APIs and tables will return hundreds of rows. You will still use the same loop idea.

`if` answers “which path?”. A loop answers “how many times, and over which items?”

---

## What Is a Loop?

- **Official Definition:** A **loop** is a control-flow structure that repeats a block of statements while a rule holds, or once for each item in a sequence.
- **In Simple Words:** A loop is “do this again” written as code, with a stop rule.
- **Real-Life Example:** Checking attendance: you look at each name on the list until the list ends.

Python’s two everyday loops are **`for`** (walk a known collection) and **`while`** (repeat until a condition becomes false).

---

## The `for` Loop — Walk Every Item

- **Official Definition:** A **`for`** loop iterates over a **sequence** (list, string, `range`, and similar), binding one item at a time to a loop variable.
- **In Simple Words:** `for` means “for each thing in this box, run the indented lines.”
- **Real-Life Example:** For each student on the hostel list, send one WhatsApp reminder.

![for loop walks every item — each name in the list is visited once and printed](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session05/session05-for-loop.jpg)

```python
names = ["Aarav", "Meera", "Rohan"]  # Ordered list of students

for name in names:  # name takes each item, one round at a time
    print("Present:", name)  # Runs once per item
```

**How the code works:**

- Round 1: `name` is `"Aarav"`. Round 2: `"Meera"`. Round 3: `"Rohan"`.
- The indented block is the **body**. Indentation is required, same as `if`.
- **Common mistake:** Forgetting the colon after `for name in names:`.

### Quick Activity: Print Your Subjects

```python
subjects = ["Maths", "Physics", "English"]  # Replace with your subjects

for subject in subjects:  # Walk each string
    print("Studying", subject)  # Labelled line per subject
```

---

## `for` Over a String and Over `range`

A **string** is also a sequence of characters. **`range(n)`** is a sequence of integers `0` to `n-1`.

```python
code = "IITP"  # Short string

for ch in code:  # Each character
    print("Letter:", ch)  # I then I then T then P

for i in range(4):  # 0, 1, 2, 3 — four integers
    print("Index", i)  # Useful when you need a counter
```

**How the code works:**

- `range(4)` does **not** include `4`.
- `range(1, 4)` is `1, 2, 3`.
- **Common mistake:** Expecting `range(5)` to include `5`.

Use `range(len(items))` only when you **need the index**. Prefer `for item in items` when you only need the value.

```python
marks = [78, 85, 92]  # Three scores

for i in range(len(marks)):  # i is 0, 1, 2
    print("Paper", i + 1, "score", marks[i])  # Human-friendly paper number
```

---

## Tracing a Variable Across Iterations

**Tracing** means writing down the value of a variable **after every round**, before you run the cell.

```python
total = 0  # Running sum starts at zero
marks = [40, 50, 10]  # Three numbers to add

for m in marks:  # m is 40, then 50, then 10
    total = total + m  # Add this mark into the running sum
    print("After adding", m, "total is", total)  # Trace line
```

**How the code works:**

| After round | `m` | `total` |
| --- | --- | --- |
| start | — | 0 |
| 1 | 40 | 40 |
| 2 | 50 | 90 |
| 3 | 10 | 100 |

- The **same name** `total` is rewritten each time. That is how a running total works.
- **Common mistake:** Putting `total = 0` **inside** the loop — the sum resets every round.

### Quick Activity: Trace on Paper First

```python
count = 0  # How many names we have seen
names = ["Sana", "Vikram", "Asha"]  # Three names

for n in names:  # Walk the list
    count = count + 1  # One more name
    print(count, n)  # Trace count beside the name
```

Predict the three printed lines, then run.

---

## The `while` Loop — Repeat Until False

- **Official Definition:** A **`while`** loop repeats its body as long as its **condition** evaluates to `True`.
- **In Simple Words:** `while` means “keep going while this test is still true.”
- **Real-Life Example:** Keep filling water bottles **while** the tank is not empty. You do not know the count in advance if the tank size varies.

![while repeats until the condition is false — the counter must change or the loop never ends](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session05/session05-while-loop.jpg)

```python
count = 0  # Start of the counter

while count < 3:  # Condition checked before each round
    print("Round", count)  # Body
    count = count + 1  # Move toward stopping
```

**How the code works:**

- Check `count < 3`. If true, run the body, then check again.
- After `count` becomes `3`, the condition is false and Python **leaves** the loop.
- You must **change** something the condition depends on. Here that is `count`.

### `while` until a sentinel

A **sentinel** is a special value that means “stop.”

```python
# Type city names; type STOP (all caps) to finish
cities = []  # Empty list we will fill
city = input("City (STOP to end): ")  # First read before the loop

while city != "STOP":  # Keep going until the sentinel
    cities.append(city)  # Save this city
    city = input("City (STOP to end): ")  # Next read — required to progress

print("You entered:", cities)  # Shows the list after the loop
```

**How the code works:**

- If the first input is `STOP`, the body never runs — that is valid.
- The **update** is the next `input()`. Without it, `city` never changes.

---

## What Prevents a Loop from Terminating?

A loop **does not terminate** when the stop condition can never become false.

```python
# Do not run this as written — it never ends
n = 5  # Starting value
# while n > 0:
#     print(n)
#     # missing: n = n - 1
```

Typical causes:

- **Forgotten update** — counter never changes (`n` stays `5`).
- **Wrong direction** — you add when you meant to subtract, so the test stays true.
- **Condition always true** — `while True:` with no `break`.
- **Sentinel never reached** — user is never asked again, or you compare to the wrong string (`"stop"` vs `"STOP"`).

In Colab, an infinite loop looks like the cell **never finishes**. Use **Interrupt** (stop square) on the cell, fix the update, and run again.

### Quick Activity: Spot the Bug

```python
# Which line is missing so this can finish?
left = 3  # Tickets remaining

while left > 0:  # Should stop when left is 0
    print("Tickets left:", left)  # Show remaining
    left = left - 1  # This update is the terminator — remove it to see the hang (then put it back)
```

Say out loud: the condition that **prevents** stopping is “`left` never becomes `0`.”

---

## `break` and `continue`

- **Official Definition:** **`break`** exits the nearest loop immediately. **`continue`** skips the rest of **this** iteration and starts the next check or next item.
- **In Simple Words:** `break` is “leave the loop now.” `continue` is “skip this round, try the next.”
- **Real-Life Example:** Scanning a list of trains: `continue` skips a cancelled train; `break` stops when you find the first seat.

![break leaves the loop now; continue skips this round and goes to the next item](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session05/session05-break-continue.jpg)

```python
numbers = [1, 2, 3, 4, 5]  # Sample sequence

for n in numbers:  # Walk 1 through 5
    if n == 3:  # Skip this one number
        continue  # Jump to next n
    if n == 4:  # Stop when we reach 4
        break  # Leave the for loop
    print("Keeping", n)  # Runs for 1 and 2 only
```

**How the code works:**

- `1` and `2` print. `3` is skipped. `4` triggers `break`, so `5` is never visited.
- **Common mistake:** Thinking `continue` ends the whole loop — it does not.

### Search-and-stop with `break`

```python
roll = ["Meera", "Rahul", "Sana", "Vikram"]  # Attendance
target = "Sana"  # Who we are looking for
found = False  # Flag before the search

for person in roll:  # Walk names
    if person == target:  # Match
        found = True  # Record success
        break  # No need to scan the rest

print("Found:", found)  # True in this data
```

---

## Choosing `for` vs `while`

Pick the loop from **whether you already know the items or the count**.

| Situation | Better fit | Why |
| --- | --- | --- |
| Walk every item in a list or string | `for` | The sequence **is** the stop rule |
| Repeat `n` times | `for i in range(n)` | Count is known |
| Repeat until the user types STOP | `while` | Count is **unknown** |
| Repeat while a sensor/flag stays true | `while` | Stop depends on a **condition**, not a list |

```python
# Known count — for
for i in range(3):  # Exactly three reminders
    print("Reminder", i + 1)  # 1, 2, 3

# Unknown count — while
tries = 0  # Attempts so far
pin = ""  # Empty until the user types
correct = "2612"  # Expected PIN as text

while pin != correct and tries < 3:  # Stop on success or after 3 tries
    pin = input("Enter PIN: ")  # New attempt
    tries = tries + 1  # Count this try

if pin == correct:  # Check after the loop
    print("Access granted")  # Success path
else:
    print("Too many tries")  # Failure path
```

**How the code works:**

- The PIN loop cannot be a simple `for item in list` because the next value comes from **`input()`**, not from a ready list.
- Combining `while` with `and tries < 3` is a **safety cap** so the loop cannot run forever.

### Quick Activity: Justify the Choice

Write one sentence for each task: `for` or `while`, and why.

1. Print every mark in `marks = [70, 80, 90]`.
2. Keep asking for a city until the user types `Patna`.

---

## Nested Loop (Short Look)

One loop inside another is **nested**. Use it when each outer item has an inner list.

```python
batches = [  # List of lists
    ["Aarav", "Meera"],  # Group A
    ["Rohan", "Sana"]  # Group B
]

for group in batches:  # Outer: each group
    for student in group:  # Inner: each name
        print("Student:", student)  # Four prints in total
```

**How the code works:**

- For each `group`, the inner loop finishes fully before the next group.
- Keep nesting shallow in this course. Prefer one `for` over a list of dicts when that is enough.

---

## Common Beginner Mistakes

- Resetting the running total **inside** the loop.
- Using `for` when the next value comes from **`input()`** with no list ready.
- Comparing `"STOP"` to `"stop"` — strings are case-sensitive.
- `while True` with no `break`.
- Off-by-one with `range`: `range(5)` is five values, last is `4`.

---

## Practice Program: Class Totals and a Valid Mark

```python
marks = [78, 85, 40, 92]  # Known list — use for
total = 0  # Running sum
passed = 0  # How many scored 40 or more

for m in marks:  # Walk every mark
    total = total + m  # Trace this in your head: 78, 163, 203, 295
    if m < 40:  # Fail — skip counting as pass
        continue  # Next mark
    passed = passed + 1  # Count a pass

print("Total:", total)  # 295
print("Passed count:", passed)  # 4 in this data (40 counts as pass)

# Unknown how many attempts until a valid mark
raw = ""  # Start empty
while True:  # Repeat until break
    raw = input("Enter a mark 0-100 (or Q to quit): ")  # User text
    if raw == "Q":  # Sentinel
        print("No mark saved")  # Exit message
        break  # Leave while
    mark = int(raw)  # Convert after the quit check
    if 0 <= mark <= 100:  # Valid range
        print("Saved mark:", mark)  # Success
        break  # Leave while
    print("Try again")  # Invalid — loop continues
```

**How the code works:**

- The **`for`** block has a known list. The **`while True`** block stops only via **`break`** (quit or valid mark).
- `int(raw)` sits **after** the `Q` check so quitting does not crash.

---

## Key Takeaways

- **`for`** walks a sequence; the list (or `range`) already knows when to stop.
- **Trace** running totals by writing the variable after each round; do not reset inside the loop.
- **`while`** repeats while a condition is true; the body must **update** that condition.
- A missing update, or a condition that stays true, **prevents termination**.
- **`break`** leaves the loop; **`continue`** skips this round.
- Choose **`for`** when the count or items are known; choose **`while`** when you wait on a condition.

Functions in the next lesson will wrap these loops so you can reuse a total or a search without copying the block.

---

## Important Commands, Methods, and Terminologies

| Item | Kind | Quick meaning |
| --- | --- | --- |
| `for x in seq:` | Loop | One round per item |
| `range(n)` | Sequence | Integers `0` .. `n-1` |
| `while cond:` | Loop | Repeat while `cond` is true |
| `break` | Keyword | Exit the nearest loop |
| `continue` | Keyword | Skip to the next iteration |
| Sentinel | Idea | Special value that means stop |
| Trace | Skill | Record a variable after each round |
