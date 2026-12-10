# Lecture Script: Introduction to Programming, Data Types and Type Conversion

**Session duration:** 2 hours (8:00 pm – 10:00 pm; 120 minutes)  
**Audience:** Absolute beginners (Indian students; any background, not necessarily tech)

**Examples in the Lecture Notes:** The notes include **many** worked examples and practice programs. The **same** document is what you teach from. This script does **not** require covering every example in class. For each topic, choose a **small, well-chosen** set that fits the clock—enough to make the idea click; point learners to the rest in the notes for homework.

**How to use this file:** Each block lists *what happens in the room* and its **duration in minutes**. This is timing and facilitation only—definitions, code, and tables stay with your **Lecture Notes** (Colab, board, or shared notes). Skim headings aloud; let live code carry the structure.

**Break (only pause in this plan):** After **roughly 55–65 minutes** of session clock time (after the **data types** segment), take **one** pause of **5–8 minutes**, then continue. Every numbered section below is **teaching or activity**—there are **no** “break” rows in the numbered list.

---

## 1. Welcome and what programming really means (8 minutes)

- Greet; confirm everyone has a laptop with a browser and a Google account.
- State outcomes: understand **programming** and **Python**, run code in **Google Colab**, separate **markdown** and **code** cells, use **variables** and **data types**, **input()**, and **type conversion**.
- One-line definition: programming = step-by-step instructions a computer follows exactly—no guessing.
- Recipe analogy from the notes; ask: *“What happens if you forget a step in a recipe?”* Cold-call 2 students.
- Quick poll: *“Name one app you used today that probably runs on code.”* (UPI, WhatsApp, train booking—validate any answer.)
- **Check for thumbs up:** everyone can open the Lecture Notes for this lesson.

**Bridge:** “You don’t need to install Python today—we’ll use Colab in the browser, and here’s why that language fits beginners.”

---

## 2. Why Python and what Google Colab is (8 minutes)

- One sentence each: **Python** = readable language for humans and computers; used in software, data science, and AI.
- Define **Google Colab** in one line: notebook in the browser, click run, see output under the cell—no install.
- Define **cell**: **code cell** runs Python; **markdown / text cell** is notes only.
- Screen-share [colab.research.google.com](https://colab.research.google.com/) → New notebook → rename file.
- **Pair-share (1 min):** partner explains why mixing `print` into a markdown cell fails.

**Bridge:** “Let’s add both cell types together and run the most famous first program in coding history.”

---

## 3. Colab walk-through, cells, and Hello, World! (14 minutes)

- Live: **+ Text** with heading `My first notebook`; **+ Code** below it.
- Point out **Shift + Enter**, play button, output **under** the cell, `[1]` vs `[*]`.
- If anyone is on phone-only, say Colab is usable but a laptop is better for typing quotes and Shift+Enter.
- **Live / follow-along:** type and run Hello, World:

```python
# This is my very first Python program
print("Hello, World!")
```

- Narrate: `#` comments are for humans; `print()` shows text; Python runs **top to bottom**.
- Deliberately type `Print` once to show **case-sensitive** error, then fix.
- Warn about **smart quotes** from WhatsApp/Word—type straight `"` from the keyboard.
- **Check for thumbs up:** everyone’s output shows `Hello, World!` under the **code** cell.

**Bridge:** “You’ve run code—now change it so it says something about *you*, on two lines.”

---

## 4. Hello with your name — activity and beginner mistakes (8 minutes)

- **Quick activity (4 min):** students print **name** and **city** on two separate lines (see notes); spot-check screens / 2 share-screens.
- Screen-share the **common beginner mistakes** list—30 seconds each: forgot Run, code in markdown, stuck `[*]`, wrong `print` spelling, curly quotes.
- **Cold-call:** “What key combination makes Python actually execute the cell?”
- Remind: save the notebook (Google account) so work is not lost.

**Bridge:** “A bare number on screen is incomplete—next we always add a **label**.”

---

## 5. Labelled print (8 minutes)

- Live-code `print("Welcome to Python")` and `print("Total marks:", 85)`.
- ATM / fee-receipt analogy: `Balance: 2500`, not a naked number.
- **Pair-share (1 min):** rewrite one unlabelled print as labelled; cold-call one example.
- **Check for thumbs up:** everyone has a labelled name print.

**Bridge:** “Fixed text is nice—but programs get useful when they **remember** values. That’s variables.”

---

## 6. Variables — storing and changing information (14 minutes)

- Analogy: labelled dabba / kirana bag—**name** is the label, **value** is what’s inside.
- Stress `=` means **assignment** (“is assigned to”), not maths equality.
- **Live / follow-along:** `age = 22`, `name = "Priya"`, labelled `print`.
- On board: naming rules—no leading digit, case-sensitive, underscores, no spaces, avoid `print` as a name.
- Write two invalid names on the board (`1score`, `total marks`) and ask the room why each fails.
- Show `print(age)` vs `print("age")`.
- **Live / follow-along:** wallet `balance = 500`, then `balance = balance - 120`, labelled print → 380.
- **Cold-call:** “Can a variable’s value change after you create it? Show me with `balance`.”

**Bridge:** “Create three variables about yourself, print them with labels, then we’ll name *what kind* of data each box holds.”

---

## 7. Personal info card activity (7 minutes)

- **Quick activity (4 min):** `my_name`, `my_age`, `fav_subject`, three labelled `print()` lines; circulate.
- Optional extra if ahead: `city`, `pincode`—do not start types yet if the room is slow.
- **Cold-call** one student to read their three lines.
- **Check for thumbs up:** everyone has three labelled lines under a code cell.

**Bridge:** “Age and name are both stored—but they are not the same *kind* of information.”

---

## 8. Data types — int, float, str, bool (12 minutes)

- One sentence: **data type** = what kind of value is stored (whole number, decimal, text, true/false).
- Flash the **core data types** table—`int`, `float`, `str`, `bool`—do not read every cell; ask which type fits “hostel required: yes/no.”
- **Live / follow-along:** `age`, `fees`, `course`, `has_laptop` + `type()` for each.
- Show `"18"` vs `18`—same looking digits, different type.
- **Guess-then-run:** `0`, `0.0`, `"0"`, `False`.
- **Cold-call mismatches.**
- **Break timing:** this is the natural **end of first half**—after this section, take the **5–8 minute** pause per the rule at the top.

**Bridge:** “After the break we’ll **ask the user** for values—and then **convert** text into numbers so maths can work.”

---

## 9. input() and labelled output (12 minutes)

- Analogy: railway counter—user speaks (input), clerk prints ticket (output).
- **Live / follow-along:** `student_name = input("Enter your name: ")`, `city = input(...)`, labelled prints.
- Wait on the Colab box so students see the pause.
- Stress: **`input()` always returns a string**—even if they type `20`.
- **Quick activity (4 min):** `full_name` and `email`; circulate; fix stuck `[*]` cells.
- **Check for thumbs up:** two labelled prints after two inputs.

**Bridge:** “The form always gives text. Age and fees need numbers—that’s conversion.”

---

## 10. Type conversion — int, float, str (14 minutes)

- Board the safe conversion table from the notes. Show `int("18.5")` **failing on purpose**, then `float("18.5")`.
- State: `int(18.9)` **truncates**, does not round.
- **Live / follow-along:** `age_text` → `int`, `fees_text` → `float`, print values and `type()`.
- Demo `"22" + 5` error vs `22 + 5`.
- One sentence: conversion creates a **new** value; `marks_text` stays `str` unless you overwrite it.
- **Live / follow-along:** GST bill (`price`, `gst_rate`, `gst_amount`, `total`) **or** skip to marks conversion if late (see Timing Flex).
- **Quick activity (4 min):** `marks_text` → `int` → print original type vs converted type.
- **Cold-call:** “Why does `int("18.5")` fail?”

**Bridge:** “Let’s assemble one notebook: markdown heading plus one code cell that uses everything from today.”

---

## 11. Combined snapshot / admission slip and close (10 minutes)

- **Guided capstone (5 min):** start **student snapshot** together—markdown heading + code cell with name, `int` age, `float` height, `bool` flag, labelled prints + `type()` + `str(age)`.
- Point to **mini admission slip** in notes as homework if not done live.
- **Debugging (2 min):** read the **last line** of an error; check cell type, quotes, `type()`; stuck `[*]` = waiting input.
- Recite **Key Takeaways** from notes as a **five-bullet** closing strip (programming/Python, Colab cells, variables, four types, input + conversion + preview **operators and conditionals** next).
- Point to the **Important Commands, Libraries, and Terminologies** table at the end of the notes for revision.
- Thank-you; remind students to keep the Colab file.

**Sum of numbered teaching segments:** 8 + 8 + 14 + 8 + 8 + 14 + 7 + 12 + 12 + 14 + 10 = **115 minutes** of teaching, plus **5–8 minutes** break ≈ **120–123 minutes**. If the slot is exactly 120 minutes, trim Q&A in block 11 or shorten block 6.

---

### Timing flex

- **If behind:** Shorten **2** (skip extended Colab feature tour), **6** (skip extra reassignment story after `balance`), or **10** (age + fees only—skip GST). Keep **3** and **9**—first run and first `input()` are non-negotiable.
- **If ahead:** Add **4 minutes** in **11** (full **admission slip** live) or **3 minutes** in **8** (extra `type()` cold-calls). Run a deliberate **smart-quote** or `Print` typo fix as a 2-minute debug clinic.
- **If Colab sign-in slows the room:** Let students run Hello World first; assign account save before the next lesson.
- **If `input()` is slow in a large room:** Demo conversion with pre-set strings (`age_text = "20"`), then say “swap in `input()` for homework.”
- **If students struggle with `=` vs quotes:** Pause in **6** for a **60-second** board drill—`print(age)` vs `print("age")`, class shouts “value” or “letters.”
