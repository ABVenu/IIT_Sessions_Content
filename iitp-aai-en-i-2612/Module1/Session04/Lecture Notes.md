# Data Structures in Python II: Lists and Dictionaries

## What You Will Learn in This Lesson

You already work with single values in **variables** and with **text** using strings, indexing, and slicing. Real programs usually handle **many values at once**—a class roll, a shopping cart, or a student profile with several fields.

This lesson introduces Python’s first **collections**: **lists** (ordered items) and **dictionaries** (labeled fields). You will read items by **index**, grow lists with **`append`** and **`extend`**, look up dictionary values by **key**, use **`.get()`** safely when a key might be missing, and test membership with **`in`**.

By the end, you will store multiple marks in a list, update a roster, and model a small student record as a dictionary for quick lookup.

---

## Why Collections Matter

- One variable holding one number is not enough when you have five subject marks or ten city names.
- A dictionary maps **labels** (keys) to values—like a form where each field has a name.
- APIs, CSV files, and JSON responses you meet later often arrive as lists and dictionaries.

Strings taught you **indexing** and **order**. Lists extend that idea to a **sequence of any values**. Dictionaries trade strict order for **fast lookup by name**.

---

## What Is a List?

- **Official Definition:** A **list** is an ordered, mutable sequence of elements enclosed in square brackets `[ ]`.
- **In Simple Words:** A list is a ordered row of values—like a train where each coach has a position number.
- **Real-Life Example:** A attendance sheet ordered by roll number, or a playlist queue in a music app.

```python
# A list of subject names for one student
subjects = ["Maths", "Physics", "English", "CS"]  # Square brackets, commas between items

print(type(subjects))  # <class 'list'>
print(subjects)        # Shows all items in order
```

**How the code works:**

- Items can be `str`, `int`, `float`, `bool`, or even other lists.
- Lists are **mutable**—you can change, add, or remove items after creation.
- **Common mistake:** Using `( )` parentheses instead of `[ ]`—parentheses alone do not make a list.

---

## Accessing List Elements by Index

List indexing works like string indexing: **zero-based** from the left, **negative** from the right.

![Lists as an ordered row — index 0 is first, negative indices count from the end; marks[0] and marks[-1] pick first and last](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session04/session04-list-indexing.jpg)

```python
marks = [78, 85, 92, 88]  # Four test scores in order

first_mark = marks[0]   # 78 — first item
second_mark = marks[1]  # 85
last_mark = marks[-1]   # 88 — last item

print("First:", first_mark)
print("Last:", last_mark)
```

**How the code works:**

- `marks[0]` is the element at position 0; `marks[-1]` is the last element.
- **IndexError** happens if you use an index that does not exist—same idea as strings.
- You can **change** an item with assignment: `marks[2] = 95` updates the third score.

### Quick Activity: Your Top Three

```python
hobbies = ["cricket", "music", "reading"]  # Replace with your own three hobbies

print("First hobby:", hobbies[0])
print("Last hobby:", hobbies[-1])
```

Change `hobbies[1]` to a new value and print the whole list.

---

## List Slicing (Short Recap)

You may slice a list to copy a portion—same `[start:stop]` rules as strings.

```python
numbers = [10, 20, 30, 40, 50]  # Sample list

middle_three = numbers[1:4]  # Items at index 1,2,3 → [20, 30, 40]
print(middle_three)

first_two = numbers[:2]      # [10, 20]
print(first_two)
```

**How the code works:**

- Slicing returns a **new list**; the original list is unchanged unless you assign to a slice.
- Omitting `start` or `stop` means “from the beginning” or “to the end.”

---

## Adding Items — `append` and `extend`

- **Official Definition:** **`append(x)`** adds a **single** item to the end of a list. **`extend(iterable)`** adds **each** item from another sequence to the end.
- **In Simple Words:** `append` drops in one box; `extend` pours in many boxes from another container.
- **Real-Life Example:** `append` adds one new student to the roll; `extend` merges another class list into yours.

![append vs extend — append adds one item; extend unpacks another list item by item; appending a whole list nests it](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session04/session04-append-extend.jpg)

```python
roster = ["Aarav", "Meera"]  # Starting class list

roster.append("Rohan")  # Adds one new name as a single item
print(roster)           # ['Aarav', 'Meera', 'Rohan']

more_students = ["Sana", "Vikram"]
roster.extend(more_students)  # Adds each name from more_students
print(roster)                 # ['Aarav', 'Meera', 'Rohan', 'Sana', 'Vikram']
```

**How the code works:**

- `append(more_students)` would add the **whole list as one nested item**—usually not what you want.
- `extend` unpacks the other sequence and appends element by element.
- **Common mistake:** Confusing `append` and `extend` when combining two lists.

```python
# Side-by-side contrast (run and compare)
list_a = [1, 2]
list_b = [3, 4]

list_a.append(list_b)
print("After append nested list:", list_a)  # [1, 2, [3, 4]]

list_c = [1, 2]
list_c.extend(list_b)
print("After extend flat:", list_c)       # [1, 2, 3, 4]
```

### Quick Activity: Shopping List

```python
cart = ["notebook", "pen"]  # Items already in cart

cart.append("eraser")              # One new item
cart.extend(["ruler", "glue"])     # Two more items from a sub-list

print("Final cart:", cart)
```

---

## What Is a Dictionary?

- **Official Definition:** A **dictionary** (`dict`) maps **keys** to **values** using unique keys inside `{ }` curly braces.
- **In Simple Words:** A dictionary is like a contact card—each label (name, phone, city) points to one value.
- **Real-Life Example:** UPI app stored beneficiary: **nickname** (key) → **account details** (value).

```python
student = {
    "name": "Priya Singh",   # key "name" maps to text value
    "roll": 24,              # key "roll" maps to integer
    "city": "Patna",
    "has_laptop": True
}

print(type(student))  # <class 'dict'>
print(student["name"])  # Priya Singh — lookup by key
```

**How the code works:**

- Keys are usually strings; values can be any type.
- Use `dict[key]` to read a value when you are sure the key exists.
- **KeyError** occurs if the key is missing—use `.get()` when unsure (next section).

---

## Building and Updating a Dictionary

```python
# Empty dict, then add keys one at a time
profile = {}  # Empty dictionary

profile["email"] = "priya@college.edu"  # Add new key-value pair
profile["phone"] = "9876543210"
profile["year"] = 2

print(profile)

# Change an existing value
profile["year"] = 3
print("Updated year:", profile["year"])
```

**How the code works:**

- Assignment with a **new** key adds an entry; assignment with an **existing** key updates the value.
- Keys must be **hashable**—in this course, use strings, numbers, or tuples as keys.

---

## Safe Lookup with `.get()`

- **Official Definition:** **`dict.get(key, default)`** returns the value for `key`, or `default` if the key is absent (without raising KeyError).
- **In Simple Words:** `.get()` is a polite lookup—it answers “not found” with a fallback you choose.
- **Real-Life Example:** If a optional **middle name** field is blank, show `"—"` instead of crashing the form.

![Dictionaries map keys to values — student['name'] looks up a field; .get() returns a fallback when the key is missing](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-aai-en-i-2612/module1/session04/session04-dict-get.jpg)

```python
fees = {
    "tuition": 45000,
    "lab": 3500,
    "hostel": 12000
}

# Key that exists
print(fees.get("tuition"))        # 45000

# Key that might be missing
print(fees.get("transport", 0))   # 0 — default because "transport" not in fees
print(fees.get("sports"))         # None — default is None when omitted

# Bracket access would fail on missing key:
# print(fees["transport"])  # KeyError
```

**How the code works:**

- Second argument to `.get()` is the **fallback** returned when the key is missing.
- Use `.get()` in user-facing code when keys depend on optional form fields.
- Use `[key]` when the key **must** exist by design and a missing key is a bug.

### Quick Activity: Optional Field

```python
record = {"name": "Arjun", "roll": 19}

hostel_block = record.get("hostel_block", "Not assigned")
print("Hostel block:", hostel_block)
```

Add `"hostel_block": "B2"` to `record` and run again.

---

## Membership with `in`

- **Official Definition:** The **`in`** operator tests whether a value appears in a collection, returning `True` or `False`.
- **In Simple Words:** `in` answers “Is this item inside the container?”
- **Real-Life Example:** Check if a subject code is in your registered list before allowing exam entry.

### `in` with lists

```python
allowed_cities = ["Patna", "Delhi", "Mumbai", "Bengaluru"]

user_city = "Patna"
print(user_city in allowed_cities)  # True

user_city = "Kolkata"
print(user_city in allowed_cities)  # False
```

### `in` with dictionaries

For dictionaries, `in` checks **keys**, not values, by default.

```python
student = {"name": "Ravi", "roll": 41, "program": "Applied AI"}

print("roll" in student)      # True — "roll" is a key
print("Ravi" in student)      # False — values are not tested this way
print("program" in student)   # True
```

**How the code works:**

- List membership scans items in the sequence.
- Dict membership checks **keys**—use `.values()` or loops later if you need to search values.
- Combine with `if`: `if city in allowed_cities: ...`

```python
subjects_taken = ["Maths", "Physics", "English"]
pick = "CS"

if pick in subjects_taken:
    print(pick, "is already registered")
else:
    print(pick, "can be added")
```

---

## Lists and Dictionaries Together

Real notebooks often mix both: a **list of dictionaries** (many student records) or a **dict of lists** (course → list of students).

```python
# List of student dictionaries (simple class roster)
class_roll = [
    {"name": "Asha", "marks": 88},
    {"name": "Binod", "marks": 76},
    {"name": "Chitra", "marks": 91}
]

# Access second student's name
print(class_roll[1]["name"])  # Binod

# Dict mapping course code to list of topics
syllabus = {
    "PY101": ["variables", "types", "input"],
    "PY102": ["lists", "dicts", "loops"]
}

print("PY102 topics:", syllabus["PY102"])
print("loops" in syllabus["PY102"])  # True
```

**How the code works:**

- `class_roll[1]` selects a dict; `["name"]` reads inside that dict—**chained lookup**.
- Start simple with one list and one dict before nesting deeply.

---

## Common Beginner Mistakes

- Using `list.append(other_list)` when you meant **`extend`**.
- Assuming `in` searches **values** in a dict—it searches **keys**.
- Off-by-one index errors—remember **0** is the first position.
- Using mutable objects as dict keys (lists cannot be keys).
- Forgetting quotes around string keys: `student[name]` vs `student["name"]`.

---

## Practice Program: Mini Class Tracker

```python
# List of names (ordered attendance)
attendance = ["Meera", "Rahul", "Sana"]

attendance.append("Vikram")
attendance.extend(["Asha", "Binod"])

print("Attendance list:", attendance)
print("First student:", attendance[0])
print("Is Rahul present today?", "Rahul" in attendance)

# Dictionary of roll numbers keyed by name
roll_map = {
    "Meera": 1,
    "Rahul": 2,
    "Sana": 3,
    "Vikram": 4,
    "Asha": 5,
    "Binod": 6
}

lookup_name = "Sana"
roll = roll_map.get(lookup_name, "Not found")
print(f"{lookup_name} roll number:", roll)

lookup_name = "Unknown"
roll = roll_map.get(lookup_name, "Not found")
print(f"{lookup_name} roll number:", roll)
```

**How the code works:**

- List holds **order** of names; dict maps **name → roll** for quick lookup.
- `.get()` handles students not yet added to `roll_map` without crashing.

---

## Key Takeaways

- **Lists** store ordered, changeable sequences; index and slice like strings.
- **`append`** adds one item; **`extend`** merges another sequence item by item.
- **Dictionaries** map keys to values for labelled records and settings.
- **`.get(key, default)`** avoids **KeyError** when a key may be missing.
- **`in`** tests membership in lists; for dicts it tests **keys**.

Loops and functions will soon repeat actions over every item in a list—today’s structures are the containers those loops walk through.

---

## Important Commands, Methods, and Terminologies

| Item | Kind | Quick meaning |
| --- | --- | --- |
| `[ ]` | Literal | Create a list |
| `{ key: value }` | Literal | Create a dictionary |
| `list[i]` | Index | Read or set item by position |
| `list[start:stop]` | Slice | Copy a sub-list |
| `.append(x)` | List method | Add one item at end |
| `.extend(iterable)` | List method | Add many items from sequence |
| `dict[key]` | Lookup | Value when key exists |
| `.get(key, default)` | Dict method | Safe lookup with fallback |
| `in` | Operator | Membership test (keys in dict) |
| `len(seq)` | Built-in | Count items (lists and dicts) |