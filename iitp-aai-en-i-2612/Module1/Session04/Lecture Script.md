# Lecture Script: Data Structures in Python II: Lists and Dictionaries

**Session duration:** 2 hours (8:00 pm – 10:00 pm)  
**Audience:** Students comfortable with strings, indexing, and basic `if`

**Teach from Lecture Notes** — script is timing and facilitation only.

**Break:** After **lists + append/extend** (~60 min), pause **5–8 minutes**.

---

## 1. Welcome and why collections (6 min)

- Bridge from strings: one value → many values in order.
- Outcomes: list index, append/extend, dict lookup, `.get()`, `in`.
- **Cold-call:** “What type is `[1, 2, 3]`?”

**Bridge:** “First structure: **list**.”

---

## 2. Lists and indexing (14 min)

- **Live:** `subjects` list, `marks[0]`, `marks[-1]`, change one cell.
- **Thumbs up:** everyone prints first and last hobby.
- One deliberate **IndexError** discussion—how to read it.

**Bridge:** “Grow the list without retyping everything.”

---

## 3. append vs extend (14 min)

- **Live:** roster example; then contrast nested `append(list)` vs `extend`.
- **Activity (5 min):** shopping cart—circulate.
- **Cold-call:** when would nested list be intentional? (rare—mention only)

**Break** if clock ~60 min.

---

## 4. Dictionaries and bracket lookup (14 min)

- Contact-card analogy; live `student` dict.
- **Live:** build `profile` from `{}` adding keys.
- **Cold-call:** difference between key and value.

---

## 5. `.get()` and optional fields (12 min)

- **Live:** `fees` dict; show `KeyError` on bracket once (controlled), switch to `.get()`.
- **Activity:** hostel_block optional field.

**Bridge:** “Test presence with **in**.”

---

## 6. `in` on lists and dict keys (12 min)

- **Live:** `allowed_cities`; dict key test vs value misconception.
- **If** example with `pick in subjects_taken`.
- **Thumbs up:** predict `in` before run on dict value vs key.

---

## 7. Nested example and capstone (12 min)

- **Walk through** `class_roll` list of dicts—one chained lookup.
- **Guided:** mini class tracker program from notes.

---

## 8. Close (8 min)

- Key Takeaways; terminology table.
- Forward pointer: **loops** over lists next conceptually in module journey.
- Save notebook.

**Flex:** Shorten block 7 if late; never skip append vs extend contrast.