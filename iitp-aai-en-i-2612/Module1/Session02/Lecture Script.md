# Lecture Script: Operators and Conditional Statements

**Session duration:** 2 hours (8:00 pm – 10:00 pm; 120 minutes)  
**Audience:** Beginners continuing from Colab, variables, types, `input()`, and conversion

**Examples in the Lecture Notes:** The notes include **many** worked examples and practice programs. The **same** document is what you teach from. This script does **not** require covering every example in class. For each topic, pick a **small, well-chosen** set that fits the clock; point learners to the rest for homework.

**How to use this file:** Each block lists *what happens in the room* and its **duration in minutes**. Definitions, code, and tables stay in **Lecture Notes**. Skim headings aloud; let live code carry the structure.

**Break (only pause in this plan):** After **roughly 55–65 minutes** of session clock time (after **operator precedence** and before **comparison operators**), take **one** pause of **5–8 minutes**, then continue. Numbered sections below are teaching or activity only.

---

## 1. Welcome and bridge from last time (6 minutes)

- Greet; confirm everyone has the same Colab notebook or a fresh one saved from last lesson.
- One-line recap: variables hold values; `input()` returns text; `int()` / `float()` unlock maths.
- State outcomes: **arithmetic** including `//` and `%`, **precedence**, **comparisons**, **and/or/not**, **`if` / `elif` / `else`**, and **tracing branches**.
- **Cold-call:** “What does `input()` return even when the user types digits?”
- **Check for thumbs up:** Lecture Notes for this lesson are open.

**Bridge:** “Last time you stored data; today the computer **calculates** and **decides**.”

---

## 2. Arithmetic operators live (14 minutes)

- Flash the **arithmetic table** from the notes—focus on `/` vs `//` vs `%`.
- Bus-seat analogy for `//` and `%`; one numeric example on the board (`53` and `15`).
- **Live / follow-along:** run the **bus seats** activity from the notes together.
- **Pair-share (1 min):** partner explains in one sentence when you need `%` instead of `/`.
- Deliberately show `7 / 2` vs `7 // 2` in one cell with labelled prints.
- **Check for thumbs up:** everyone sees different results for `/` and `//`.

**Bridge:** “Same symbols, different questions—next we learn **which operation runs first** when many symbols sit in one line.”

---

## 3. Operator precedence — predict then run (12 minutes)

- Draw the simplified precedence list on the board; stress **parentheses**.
- **Paper first:** class predicts answers for `10 + 2 * 3` and `(10 + 2) * 3` before running.
- **Live / follow-along:** precedence code block from the notes.
- **Cold-call** two students for `20 // 3 + 1` and `20 % 3 * 2`.
- **Quick activity (4 min):** GST on ₹800—circulate; fix bracket mistakes.
- **Break timing:** this is the natural **end of first half**—take the **5–8 minute** pause after this block.

**Bridge:** “Maths is done; decisions need **True** and **False**—that is comparisons.”

---

## 4. Comparison operators (10 minutes)

- Board `=` vs `==`; one deliberate typo story if you have time.
- **Live / follow-along:** marks vs passing_marks example from notes.
- **Guess-then-run:** `78 == 100`, `78 >= 75`.
- **Cold-call:** “Which operator checks equality without assigning?”

**Bridge:** “One test is rarely enough—rules combine with **and**, **or**, **not**.”

---

## 5. Logical operators and one business boolean (12 minutes)

- Truth table sketch for `and` / `or` on the board (one row each).
- **Live / follow-along:** scholarship `and` example; optional `or` waive-fine lines.
- **Live / follow-along:** sports slot rule (`age` + `consent_signed`).
- **Pair-share (1 min):** rewrite “marks at least 50 and fees paid” as a Python boolean expression.
- **Check for thumbs up:** everyone’s scholarship `print` is `True` or `False`, not a number.

**Bridge:** “You have the questions—now give Python **actions** for each answer with **if**.”

---

## 6. `if` and `else` — pass / fail (12 minutes)

- Railway signal analogy; show indent with 4 spaces in Colab.
- **Live / follow-along:** pass/fail with `input()` for marks—wait on input box so the room sees the pause.
- **Cold-call:** “Which block runs if marks are 39?”
- Show what happens when indent is wrong (one quick broken example, then fix).

**Bridge:** “Two outcomes are not enough for grades—add **`elif`** tiers.”

---

## 7. `elif` ordering and grade bands (14 minutes)

- **Board drill:** why `>= 90` must come before `>= 75`.
- **Live / follow-along:** grade band program from notes.
- **Trace on paper (3 min):** marks = 75, 90, 39—which grade each time?
- **Quick activity (4 min):** train concession (age & fare)—circulate.
- **Check for thumbs up:** student with marks 90 gets **A**, not C.

**Bridge:** “Before every run, experts **predict the branch**—you will too.”

---

## 8. Tracing which branch runs (10 minutes)

- Walk through the **trace table** for `x = 15, 50, 80` from the notes.
- Emphasize: after first true `if`/`elif`, lower branches are **skipped**.
- Optional: show nested fever example only if the room is confident; otherwise assign as reading.
- **Cold-call:** “For `x = 50`, does Python still check `x >= 80`?” (yes, it fails; then checks next)

**Bridge:** “Time to stack **arithmetic**, **input**, and **two rules** in one program.”

---

## 9. Combined merit and pass program (12 minutes)

- **Live / follow-along:** pass + merit certificate program from notes.
- Change marks/attendance live to show four combinations (pass/fail × merit yes/no).
- **Print-the-boolean debug tip:** `print((marks >= 85) and (attendance >= 90))` once.
- **Quick activity (3 min):** overtime hours flag from notes if time allows.

**Bridge:** “One last capstone rule with **three** fare categories—then we wrap.”

---

## 10. Museum fee capstone and close (10 minutes)

- **Guided capstone (6 min):** fee category by age from notes—students type age values you call out (4, 10, 20).
- **Debugging (2 min):** wrong branch → check `==`, types, `elif` order, print booleans.
- Recite **Key Takeaways** from notes (five bullets).
- Point to the **Important Commands, Operators, and Terminologies** table for revision.
- Preview in one line: next topics move into **strings** and **lists**—still using `if` inside programs.
- Thank-you; remind students to save the notebook.

**Sum of numbered teaching segments:** 6 + 14 + 12 + 10 + 12 + 12 + 14 + 10 + 12 + 10 = **112 minutes**, plus **5–8 minutes** break ≈ **117–120 minutes**. If the slot is tight, shorten **9** or **10**.

---

### Timing flex

- **If behind:** Shorten **2** (skip `**` demo), **5** (scholarship only—skip `or` story), or **10** (read fee capstone instead of full live typing). Keep **6** and **7**—first `if` and first `elif` chain are core LOs.
- **If ahead:** Extra **trace table** rows in **8**, or run **nested fever** example live; add **boundary drill** (marks exactly 40, 75, 90) for five minutes.
- **If `input()` slows the room:** Use fixed variables in class (`marks = 72`) and assign `input()` version as homework.
- **If students confuse `/` and `//`:** 3-minute board drill with rupee notes “split exactly” vs “how many whole ₹500 notes fit.”