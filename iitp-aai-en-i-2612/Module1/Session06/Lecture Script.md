# Lecture Script: Functions, Parameters, Return Values and Function Composition

**Session duration:** 2 hours (8:00 pm – 10:00 pm; 120 minutes)  
**Audience:** Beginners who can use loops, lists, and `if` in Colab

**Examples in the Lecture Notes:** Teach from the **same** document. Pick a **small** set per topic.

**How to use this file:** Timing and facilitation only.

**Break (only pause in this plan):** After **roughly 55–65 minutes** (after **defaults** / start of **scope**), take **one** pause of **5–8 minutes**.

---

## 1. Welcome and why functions (6 minutes)

- Recap: loops repeat; copy-paste still duplicates GST maths.
- Outcomes: `def` + `return`, positional vs keyword, defaults, local scope, refactor, composition.
- **Cold-call:** “What is the difference between defining a function and calling it?”
- **Thumbs up:** notes open.

**Bridge:** “A function is a named machine.”

---

## 2. `def`, parameters, return (16 minutes)

- Flash the **GST machine** image.
- Board: parameter vs argument vs return.
- **Live:** `gst_amount(1000, 0.18)`; store in `bill_tax`.
- Show a version that only `print`s — then `x is None`.
- **Follow-along:** `is_pass`.
- **Cold-call:** “Does `def` run the body immediately?”

**Bridge:** “Same machine, different ways to pass the parts.”

---

## 3. Positional and keyword calls (12 minutes)

- Flash the **args** image (left two cards).
- **Live:** `greet("Ananya", "Patna")` vs keywords swapped.
- Show the **SyntaxError** of positional after keyword — one slide of the error, then fix.
- **Pair-share:** rewrite `full_name` as keywords.

**Bridge:** “Skip an argument when there is a sensible default.”

---

## 4. Defaults (12 minutes)

- **Live:** `greet(name, city="Patna")`.
- Rule: defaults **after** required parameters.
- **Activity (4 min):** `total_fee` with optional late fine.
- **Break timing:** pause **5–8 minutes** after this block if ~60 on the clock.

**Bridge:** “Names inside the function are not names in your notebook.”

---

## 5. Local scope (14 minutes)

- Flash the **scope** image.
- **Live:** `record_score`; uncomment `print(score)` and read **NameError**.
- Contrast: `return` then outer `result`.
- Reading outer `cutoff` inside `is_pass` — allowed in this lesson; do **not** teach `global`.
- **Predict-the-error** activity on `tag`.

**Bridge:** “Now delete the copies.”

---

## 6. Refactor the GST copies (12 minutes)

- Show the **before** two-item copy-paste from notes.
- **Live:** replace with `gst_amount` + `print_item_gst`.
- **Cold-call:** “If GST becomes 12%, how many lines do we change?”
- **Thumbs up:** both items print via the function.

**Bridge:** “Small functions plug into larger ones.”

---

## 7. Composition (12 minutes)

- **Live:** `discount_price` → `gst_amount` → `final_bill`.
- Predict `final_bill(1000, 10)` on paper (900 then 18% → 1062).
- Optional: `list_total` if the room is fast — one loop inside a function.
- **Pair-share:** name two functions in the marks report (`is_pass`, `grade_band`).

**Bridge:** “Capstone uses the same helpers.”

---

## 8. Capstone and close (10 minutes)

- **Guided:** `report_line` over the three students — or talk through if late.
- Key Takeaways; table.
- Forward: files, exceptions, type hints reuse this shape.
- Save notebook.

**Flex:** Skip `list_total`. Never skip `return` vs `print` or the **NameError** on a local name.
