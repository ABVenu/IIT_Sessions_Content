# Capstone Project Planning – API Endpoints & Security

In the previous lesson you started the **capstone**: problem statement, high-level design, **database schema**, goals, non-goals, and core features for a multi-role food app (**CampusBite**-style: customer, restaurant owner, delivery partner, admin).

This lesson turns that design into **API planning** and **security thinking**. Before you write FastAPI routes, you decide **who may call what**, how **login** proves identity with a **JWT**, and how **rate limiting** protects the server.

You already stored **password hashes** in earlier work. Today you connect that idea to a full **authentication** and **authorization** flow, then list the main **endpoints** your backend will expose.

## What you will learn in this lesson

- **Authentication vs authorization** — who you are vs what you may do
- **JWT** — signed token, secret key, claims, expiry, and reuse on later APIs
- **Password hashing** — store and verify hashes, never plain passwords
- **Role-based access** — customer, restaurant owner, delivery partner, admin
- **API endpoint planning** — auth, users, restaurants, menu, orders, delivery, reviews, AI
- **Security basics** — open APIs need checks; **rate limiting** / throttling

Connecting idea: Schema told you **what data** exists; today you plan **which doors** open for which role, and which key (**JWT**) unlocks them.

---

## Why open APIs need authentication and authorization

As soon as your backend is on the internet, **anyone** can hit a URL like `DELETE /students` or `GET /sales`. The route exists — the question is whether that caller is **allowed**.

- A class teacher must not remove a student from college; a dean might.
- A bank cashier must not approve a loan alone; a senior authority does.
- Sales data must not be public to every customer.

So every sensitive API must answer two questions: **Who is calling?** and **Is this role allowed to do this action?**

---

## Authentication and authorization

- **Official Definition:** **Authentication** verifies identity; **authorization** decides whether that identity may perform an action on a resource.
- **In Simple Words:** Login proves **who** you are; roles prove **what** you’re allowed to touch.
- **Real-Life Example:** College ID at the gate (authentication) vs hostel wing access for students only (authorization). Club entry with a pass is authentication; VIP lounge access is authorization.

| Term | Meaning for the capstone |
| --- | --- |
| **Credential** | Email + password at signup/login |
| **Token** | **JWT** issued after successful login |
| **Principal** | The user id inside the token |
| **Role** | `customer`, `restaurant_owner`, `delivery_partner`, or `admin` |
| **Resource** | An order, menu row, user profile, restaurant |

**Need:** A delivery partner must not update another restaurant’s menu even if they guess the URL.

**Common mistake:** Hiding a button in the UI and assuming the API is safe. The API must reject forbidden callers itself.

### Activity — two failures

Write one sentence each: what should the API do if (a) the token is missing, (b) the token is valid but the role is `customer` calling an owner-only route.

---

![Login returns a signed JWT; protected routes validate Bearer tokens before handlers run](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/module4/session44/session44-01-jwt-flow.png?v=20261028)

## How login authentication works (end-to-end story)

Think of a site like Netflix as a teaching example for the same pattern your capstone will use.

1. User opens the **signup** form, enters **email** and **password**, and the frontend hits a **signup/register** API.
2. Backend creates a user row with role (for public signup, usually a normal **customer**) and stores a **password hash** — not the plain password.
3. User later hits **login** with email + password.
4. Backend loads the stored hash, hashes the incoming password, and **compares**.
5. If they match, login is successful — but returning only a raw `user_id` is unsafe: anyone could send someone else’s id on the next call.
6. Backend instead builds a small **JSON** (claims) with at least **user id**, often **role**, and **expiry**, then **encrypts/signs** it with a **private secret key** known only to the server. That string is the **JWT**.
7. Frontend keeps the token and sends it with later API calls (for example search or order APIs).
8. Backend **decrypts/verifies** the token with the same secret. If verification fails (tampered or wrong key), the request is rejected. If it succeeds, the server knows **who** is calling.

**Important rules from class**

- The **private/secret key never goes to the client**. If a client had the key, they could forge tokens for any user.
- The **frontend does not decrypt** the JWT for trust decisions; the **backend** verifies it on each protected call.
- If even one character of the token is changed, verification fails — the server rejects the request.
- Tokens have an **expiry**. When expired, the client can use a **refresh** flow to get a new token.
- Changing password typically means issuing a **new** token.

Connecting idea: Authentication answers “who”; next you store **role** so authorization can answer “what”.

---

## JWT (JSON Web Token)

- **Official Definition:** A **JWT** is a compact, signed string encoding **claims** (JSON fields) so the server can verify integrity without trusting a plain user id from the client.
- **In Simple Words:** A tamper-evident **pass** the server issued; you show it on each request.
- **Real-Life Example:** A laminated fest pass with your name and an expiry date printed on it — changing the name invalidates the pass.

**Typical claims you plan for the capstone**

| Claim / field | Purpose |
| --- | --- |
| User id | Who is calling |
| Role | Used for authorization checks |
| Expiry | When the token stops being valid |

**Algorithm note:** Many systems sign JWTs with **HS256**. The secret is a long private string. Changing the secret changes the token. Brute-forcing a strong secret is not practical.

**You can inspect the idea** on a JWT debugger site (encoder/decoder): put claims + secret → get a token; decode with the same secret → see the payload again. Without the correct secret, you cannot forge a trusted token for that server.

**Capstone plan:** In **FastAPI**, after successful login, create and return a JWT. Protected routes read the token, verify it, then load the user/role.

**Common doubt:** “Can an AI tool decode my JWT?” — Anyone can *look* at the three parts of a JWT string, but they cannot forge a valid token for your server without your **secret key**. Never share that key.

---

## Password security

| Rule | Why |
| --- | --- |
| Never store plain password | A database leak must not reveal real passwords |
| Store **password hash** on register | Hash is not meant to be reversed to the original password |
| On login, hash the input and compare | Same idea you used when studying hashing earlier |
| Never log passwords | Not even in debug prints |

**Common mistake:** Returning the password hash in a “get my profile” API response.

---

![Map each role—customer, owner, partner, admin—to allowed actions before coding guards](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/module4/session44/session44-02-rbac-matrix.png?v=20261028)

## Authorization with roles (RBAC idea)

- **Official Definition:** **Authorization** checks permissions after identity is known; **RBAC** (role-based access control) grants permissions by role.
- **In Simple Words:** First know who is calling; then check a rule table for that role.
- **Real-Life Example:** A normal user cannot update restaurant menu; a restaurant owner can; a delivery partner cannot.

**Planning artefact — role × operation table**

Keep a simple table in your team notes. Example from class:

| Role | Update menu? | Notes |
| --- | --- | --- |
| Normal user / customer | No | Can browse and order |
| Restaurant owner | Yes | Owns menu for their restaurant |
| Delivery partner | No | Focus on assigned deliveries |
| Admin | Yes (and more) | Highest access defined in your code |

**How a protected update works**

1. Client hits something like `PUT /menu` with a JWT.
2. Server authenticates the token → learns user id and role.
3. Server looks up whether that role may **update menu**.
4. If false → reject; if true → run the update logic.

Whoever has access to the **backend code** defines these rules. That is why authorization is designed carefully before implementation.

### Activity — one row

Add one row for **assign delivery partner to an order**: which roles may call it, and why.

---

![Group REST endpoints by resource so the team shares one index during implementation](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/module4/session44/session44-04-endpoint-index.png?v=20261028)

## API endpoint planning (capstone index)

You decide APIs from **requirements**: every core feature needs routes that create, read, update, or delete the right data. Paths below are a **planning list** — names can be refined when you code.

### Auth APIs

| Method & path | Purpose |
| --- | --- |
| `POST /auth/register` | Signup — email, password; creates a normal user |
| `POST /auth/login` | Login — returns JWT on success |
| `POST /auth/refresh` | Give old/expired token context; receive a new token |

### User APIs

| Method & path | Purpose |
| --- | --- |
| `GET /user/me` | Current user’s profile (requires token) |
| `GET /users/{id}` | Admin can fetch any user |
| `PATCH /users/{id}` | Admin update |
| `DELETE /users/{id}` | Admin delete |

### Restaurant APIs

| Method & path | Purpose |
| --- | --- |
| `POST /restaurant` | Admin creates a restaurant |
| `PATCH /restaurant/{id}` | Admin update |
| `DELETE /restaurant/{id}` | Admin delete |
| `GET /restaurant/{id}` | Fetch restaurant data |

### Menu APIs

| Method & path | Purpose |
| --- | --- |
| `GET /restaurant/{id}/menu` | Menu for that restaurant |
| `GET .../menu/{id}/items` (plan name carefully) | Items under a menu |
| `POST` / `PATCH` / `DELETE` on menu resources | Create/update/delete (owner/admin as per RBAC) |

### Orders APIs

| Method & path | Purpose |
| --- | --- |
| `GET /orders` | List orders for the caller’s context |
| `POST /orders` | Create an order |
| `PATCH` / `DELETE` on order | Update or remove as rules allow |
| `GET /orders/{id}/status` (or status field on get) | Current order status |

### Delivery APIs

| Method & path | Purpose |
| --- | --- |
| `GET /deliveries/availability` | Which partners are available |
| `POST /deliveries/assign` | Body includes **delivery partner id** and **order id** |
| `GET /delivery/{id}` | Delivery details |
| `GET /delivery/{id}/status` | Delivery status |

### Reviews and AI APIs

| Method & path | Purpose |
| --- | --- |
| `POST /review` | Create a review for an order |
| `GET /ai/recommendations` | Product/restaurant recommendations |
| `POST /ai/chat` | Chat-style AI (body carries messages; not a GET) |

**Request/response habit:** Agree on clear paths, HTTP methods, and the main body fields for each route before coding. Full field-by-field contracts and pagination details will tighten during implementation. **Request validation** still matters — verify incoming data before writing to the database.

### Activity — draft two contracts

On paper, write request fields and a short success response for:

1. `POST /auth/login`
2. `POST /deliveries/assign`

---

## Rate limiting (security plan)

- **Official Definition:** **Rate limiting** (throttling) caps how many requests a client may make in a time window.
- **In Simple Words:** “Only this many API calls per second/minute — then wait.”
- **Real-Life Example:** An ATM locks after too many wrong PIN attempts.

**Why it matters for the capstone**

- One bad client sending millions of requests can take the server down.
- Production APIs almost always have limits.
- **Login** should be especially strict to slow **password guessing** / brute-force style attacks.

When the limit is hit, the API should return an error (commonly **429 Too Many Requests**) instead of processing more work.

**Common mistake:** Limiting only in the frontend. Attackers can call the API directly.

---

## Security checklist (team sign-off)

| Item | Done? |
| --- | --- |
| AuthN vs AuthZ understood by the team | |
| JWT claims planned (user id, role, expiry) | |
| Password hashing chosen; no plain passwords | |
| Role × operation table drafted | |
| Auth + core resource endpoints listed | |
| Rate limiting planned (especially login) | |
| Token refresh approach noted | |

---

## Hands-on checklist

1. Write AuthN vs AuthZ in two lines with your own college or bank example.
2. Sketch the signup → hash → login → JWT → next API call flow.
3. Fill a role × operation table for update menu, place order, and assign delivery.
4. List auth, order, and delivery endpoints your team will implement first.
5. Note why login needs a stricter rate limit than a public restaurant list.

---

## Key Takeaways

- **Authentication** proves identity; **authorization** enforces role permissions on each API.
- **JWT** is a signed token from login — verified on the server with a **secret key** the client never receives.
- Capstone APIs are planned by resource: **auth, users, restaurants, menu, orders, delivery, reviews, AI**.
- **Rate limiting** and password hashing are security basics you design before coding.
- Upcoming lessons **implement** these plans in the FastAPI backend and frontend clients.

## Important Commands, Libraries, Terminologies used

| Name | Meaning in this lesson |
| --- | --- |
| **Authentication (AuthN)** | Proving user identity |
| **Authorization (AuthZ)** | Permitting actions on resources |
| **JWT** | Signed token with claims |
| **Secret / private key** | Server-only key used to sign/verify JWTs |
| **HS256** | Common JWT signing algorithm |
| **Claims** | Fields inside the token (user id, role, expiry) |
| **Password hash** | Stored form of password; not reversible to plain text |
| **RBAC** | Role-based access control |
| **`POST /auth/register`** | Signup endpoint |
| **`POST /auth/login`** | Login endpoint that returns JWT |
| **`POST /auth/refresh`** | Issue a new token from an existing one |
| **`GET /user/me`** | Current profile using the token |
| **Rate limiting / throttling** | Cap requests per time window |
| **429 Too Many Requests** | Typical response when rate limit is hit |
| **FastAPI** | Backend framework where JWT auth will be implemented |
| **CampusBite** | Cohort capstone product style (multi-role food app) |
