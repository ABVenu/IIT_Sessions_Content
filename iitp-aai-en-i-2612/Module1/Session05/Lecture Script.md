# Lecture Script: Control Flow in Python: Loops

**Session duration:** 2 hours (8:00 pm – 10:00 pm; 120 minutes)  
**Audience:** Beginners who can use lists, dicts, and `if` in Colab

**Examples in the Lecture Notes:** The notes include **many** worked examples. Teach from the **same** document. Pick a **small** set per topic; leave the rest for homework.

**How to use this file:** Timing and facilitation only. Definitions and code stay in **Lecture Notes**.

**Break (only pause in this plan):** After **roughly 55–65 minutes** (after **tracing** / start of **`while`**), take **one** pause of **5–8 minutes**. Numbered sections are teaching or activity only.

---

## 1. Welcome and why loops (6 minutes)

- Recap: lists hold many values; `if` runs a path **once**.
- Outcomes: `for`, tracing, `while`, infinite-loop causes, `break` / `continue`, choosing `for` vs `while`.
- **Cold-call:** “If you have 50 names, why not write 50 print lines?”
- **Thumbs up:** Lecture Notes open.

**Bridge:** “First loop: **for each item**.”

---

## 2. `for` over a list (14 minutes)

- Flash the **for-loop** image.
- **Live:** `names` example; indent visible in Colab.
- **Follow-along:** subjects activity.
- One missing-colon error, then fix.
- **Cold-call:** “How many times does the body run for three names?”

**Bridge:** “Sometimes you need a counter, not the item.”

---

## 3. `range`, strings, and tracing (16 minutes)

- **Live:** `for ch in "IITP"` then `range(4)` — last number is 3.
- Board a **trace table** for `total` with `[40, 50, 10]`.
- Class predicts on paper, then run.
- Show the bug: `total = 0` **inside** the loop.
- **Pair-share (1 min):** partner explains why the reset is wrong.
- **Activity (4 min):** count names; circulate.

**Bridge:** “When the list is not ready — user keeps typing — we need **while**.”

---

## 4. `while` with a counter (12 minutes)

- Flash the **while** image; stress the **update**.
- **Live:** `count < 3` with increment.
- **Thumbs up:** everyone sees three rounds, then stop.
- **Break timing:** pause **5–8 minutes** after this block if the clock is ~60.

**Bridge:** “Same idea, input as the update.”

---

## 5. Sentinel `while` and non-termination (14 minutes)

- **Live:** city / `STOP` pattern (you can demo with a few typed values).
- List the **four hang causes** from notes.
- Show Interrupt in Colab; do **not** leave a live infinite loop running.
- **Cold-call:** “What condition never becomes false if we forget `left = left - 1`?”
- **Spot-the-bug** activity.

**Bridge:** “Sometimes you skip an item or leave early — **continue** and **break**.”

---

## 6. `break` and `continue` (12 minutes)

- Flash the **break vs continue** image.
- **Live:** numbers 1–5 example; predict prints before run.
- **Live:** search `Sana` and `break`.
- **Cold-call:** “Does continue end the whole loop?”

**Bridge:** “Last skill: **which** loop to write.”

---

## 7. Choose `for` vs `while` (12 minutes)

- Table on the board: known sequence vs unknown count.
- **Live:** `range(3)` reminders vs PIN `while` with max tries.
- **Activity:** two justification sentences (marks list vs ask until Patna).
- Nested loop **only if time** — one list-of-lists demo, then stop.

**Bridge:** “Put it together.”

---

## 8. Capstone and close (10 minutes)

- **Guided:** class totals + valid mark program — skip the long `input` loop if late; keep the `for` + `continue` half.
- Key Takeaways; terminology table.
- Forward: **functions** will wrap these loops.
- Save notebook.

**Flex:** Drop nested loop and shorten capstone `while`. Never skip tracing or the missing-update hang.
