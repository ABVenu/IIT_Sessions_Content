# Subjective Assignment: What Would You Do? — API Security Decisions

## Practical Task

**Difficulty:** Medium  
**Type:** Applied theory (scenario decisions)

---

## Scenario

You are planning the backend for a campus food app with roles: **customer**, **restaurant owner**, **delivery partner**, and **admin**.

Answer each situation in clear, short English. Say **what you will do** and **why** (2–4 sentences per part).

---

## Task

### Part A

**What will you do if** a customer’s JWT is missing on `GET /user/me`?

### Part B

**What will you do if** the JWT is valid, but the role is `customer` and the call is `PUT /menu`?

### Part C

**What will you do if** a teammate wants login to return only `{ "user_id": 17 }` with no JWT?

### Part D

**What will you do if** someone proposes storing plain passwords in the database “for easy support resets”?

### Part E

**What will you do if** a bot hits `POST /auth/login` with thousands of password guesses per minute?

### Part F

Draft a small plan for **one** assign-delivery call:

1. Method and path you will use  
2. Two body fields you will require  
3. Which roles may call it (and which must not)

---

## Submission Instructions

- Type the answer in the answer box  
- Label parts clearly as **A** to **F**  
- Keep each part short and direct — no essay, no code required  

---

## Answer Explanation

### Ideal solution walkthrough

**Part A:** Reject the request (unauthorized). Do not return profile data without a verified token. Ask the client to log in again and send a valid JWT.

**Part B:** Token proves identity, but RBAC still blocks the action. Reject the update for `customer`. Only restaurant owner (or admin, per your rules) may update menu.

**Part C:** Refuse that design. A bare `user_id` can be forged on later calls. Issue a signed JWT with user id, role, and expiry; verify it on the server with a secret that never leaves the backend.

**Part D:** Refuse plain-password storage. Store a password hash on register; on login, hash the input and compare. Never return the hash from profile APIs.

**Part E:** Apply rate limiting / throttling on login (stricter than public list APIs). When the limit is hit, return an error such as **429 Too Many Requests**. Do not rely on frontend-only limits.

**Part F (sample plan):**

1. `POST /deliveries/assign`  
2. Body: `delivery_partner_id`, `order_id`  
3. Allow **admin** and/or **restaurant owner** (as your product rules define); do **not** allow a random **customer** to assign deliveries.

### Alternative approaches

- Part B may return a forbidden-style error vs a not-found-style error; either is fine if unauthorized customers cannot change the menu.  
- Part F may name the path slightly differently (`/delivery/assign`), as long as method, body fields, and role rules are clear and consistent.
