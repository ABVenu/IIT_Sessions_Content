# Lecture Script: Data Structures in Python I: Strings

**Session duration:** 2 hours (8:00 pm – 10:00 pm; 120 minutes)  
**Audience:** Beginners with Colab, variables, types, operators, and `if` experience

**Examples in the Lecture Notes:** Pick a **subset** of examples live; rest is homework. Teach from **Lecture Notes**.

**Break rule:** After **~55–65 minutes** (after **indexing**, before **slicing**), one **5–8 minute** pause.

---

## 1. Welcome and why text is different (6 minutes)

- Recap: numbers calculate; `if` decides; today **text** as a first-class data type.
- **Cold-call:** “What type does `input()` return?”
- Outcomes: **f-strings**, **methods**, **indexing**, **slicing**.

**Bridge:** “Names and IDs are strings—let us format them properly.”

---

## 2. Strings recap and immutability (8 minutes)

- Live: `course_name`, `type()`, quotes rule.
- One line on **immutable**—methods return **new** strings.
- **Thumbs up:** everyone runs `type("hello")`.

**Bridge:** “Readable output is f-strings.”

---

## 3. f-strings live (14 minutes)

- **Follow-along:** marks message, then `price * qty` inside braces.
- Show forgotten `f` bug once, fix it.
- **Activity (4 min):** ID card line—circulate.
- **Pair-share:** comma print vs f-string readability.

**Bridge:** “Users type messy text—methods clean it.”

---

## 4. strip, case methods, find (14 minutes)

- **Live:** `raw_name` with `repr` + `strip` + `title`.
- Board table: `upper`, `lower`, `title`—one example each.
- **Follow-along:** email `startswith` / `endswith` / `in`.
- **Activity (3 min):** normalise city name.

**Break** after this block if clock fits; otherwise break after block 5.

---

## 5. Indexing and negatives (12 minutes)

- Number line on board: indices 0..n-1 and -1..-n.
- **Live:** `IITP2612` first/last char.
- **Cold-call:** index of last character with `-1`.
- **Common error:** show one `IndexError` on purpose, fix bounds.

**Bridge:** “One character is not enough—we need slices.”

---

## 6. Slicing — last four digits and extensions (14 minutes)

- Rules `start:stop`, omitted bounds, negative start.
- **Follow-along:** phone last four; filename extension split.
- **Activity (4 min):** domain from email.
- Optional demo `word[::-1]` if room is fast.

**Bridge:** “Combine clean text, slice, and f-string in one report.”

---

## 7. Combined enrolment summary (12 minutes)

- **Guided:** practice program from notes—messy name/roll.
- Change slice positions if roll format discussion comes up—keep bird’s-eye.
- **Debug tip:** `repr()` when spaces look wrong.

---

## 8. Close (10 minutes)

- Key Takeaways (five bullets from notes).
- Point to Important Commands table.
- One-line forward pointer: **lists** hold many values; strings often label them.
- Save notebook reminder.

**Teaching sum:** 6+8+14+14+12+14+12+10 = **90 min** core; expand activities to **~112 min** + break ≈ **120 min**.

### Timing flex

- **Behind:** Shorten block 4 (`find` optional), skip reverse slice demo.
- **Ahead:** Extra slice drills (mask phone as `******3210`), second f-string with `if` label inside braces.