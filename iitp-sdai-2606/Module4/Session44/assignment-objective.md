# Objective Assignment: Capstone API Endpoints & Security Planning

## Instructions

- Questions 1 to 6 are **MCQs**. Choose **one correct option**.
- Questions 7 to 10 are **MSQs**. Choose **all correct options**.
- The questions are ordered from Easy to Moderate to Hard.

---

## Question 1

**Type:** MCQ  
**Difficulty:** Easy

Riya logs into a food-delivery app with email and password. The server confirms she is Riya. Later, the server checks whether her role may call `PUT /menu`.

Which pair is correct?

A. Confirming she is Riya = authorization; checking menu update = authentication  
B. Confirming she is Riya = authentication; checking menu update = authorization  
C. Both steps are authentication only  
D. Both steps are authorization only  

**Correct Answer:** B

**Answer Explanation:**  
B is correct because authentication proves identity and authorization decides what that identity may do.

A swaps the two terms. C is wrong because the menu check is a permission decision. D is wrong because login identity check is authentication, not authorization.

---

## Question 2

**Type:** MCQ  
**Difficulty:** Easy

A teammate hides the “Delete user” button in the UI for customers. The `DELETE /users/{id}` API still exists on the public internet.

What is the main risk?

A. Customers can never discover the API URL, so the API is safe  
B. Hiding the button is enough because browsers block all direct API calls  
C. Anyone who knows or guesses the URL can still call the API unless the server rejects forbidden callers  
D. The API automatically deletes itself when the button is hidden  

**Correct Answer:** C

**Answer Explanation:**  
C is correct because security must be enforced on the server; UI hiding is not enforcement.

A is wrong because URLs can be discovered or guessed. B is wrong because tools and scripts can call APIs directly. D is wrong because the UI does not remove backend routes.

---

## Question 3

**Type:** MCQ  
**Difficulty:** Easy

On successful signup, the backend must store the user’s password. Which storage choice is correct?

A. Store a password hash and never store the plain password  
B. Store the plain password so support can email it later  
C. Store the password only in frontend `localStorage`  
D. Store the password inside every JWT claim  

**Correct Answer:** A

**Answer Explanation:**  
A is correct because a database leak must not reveal original passwords; hashes are stored and compared on login.

B is unsafe. C does not protect the account on the server. D would expose credentials inside tokens and is not the designed approach.

---

## Question 4

**Type:** MCQ  
**Difficulty:** Easy

After login, the backend returns a JWT. On the next `GET /orders` call, who should verify the token to decide trust?

A. Only the frontend, by reading the token text  
B. The database, by storing every JWT forever without checking a secret  
C. Any random client on the network  
D. The backend, using the server’s secret key  

**Correct Answer:** D

**Answer Explanation:**  
D is correct because the backend verifies the JWT with the private/secret key on protected calls.

A is wrong because the frontend does not make the trust decision by decrypting for the server. B is wrong — JWT verification uses the secret, not “store forever without check.” C is wrong because random clients must not decide trust.

---

## Question 5

**Type:** MCQ  
**Difficulty:** Moderate

Login succeeds. A junior engineer wants to return only `{ "user_id": 42 }` and skip JWTs so the frontend can send `user_id` on later calls.

Why is this unsafe?

A. JSON cannot hold numbers  
B. FastAPI cannot return JSON objects  
C. Anyone can send another person’s `user_id` on the next API call and impersonate them  
D. `user_id` values are never stored in databases  

**Correct Answer:** C

**Answer Explanation:**  
C is correct — a plain id is forgeable; a signed JWT prevents callers from swapping identity without the secret.

A and B are false. D is false because user ids are stored and used, but must not be trusted as bare client-supplied proof alone.

---

## Question 6

**Type:** MCQ  
**Difficulty:** Moderate

A script hits `POST /auth/login` thousands of times per minute with guessed passwords. The team wants a security control planned before coding.

Which response best matches the planned control?

A. Remove the login API  
B. Add rate limiting / throttling and return an error such as 429 when the limit is hit  
C. Store passwords in plain text so comparisons run faster  
D. Put the JWT secret key in the frontend so login can be skipped  

**Correct Answer:** B

**Answer Explanation:**  
B is correct because rate limiting caps requests in a time window and login should be especially strict against password guessing; 429 is the common limit response.

A breaks the product. C weakens security. D exposes the secret and breaks the JWT model.

---

## Question 7

**Type:** MSQ  
**Difficulty:** Moderate

Which statements about the JWT secret / private key are correct?

A. The secret must stay only on the server  
B. If a client receives the secret, they could forge tokens for other users  
C. The frontend should receive the secret so it can create tokens offline  
D. Changing the secret changes the tokens that can be verified with it  

**Correct Answers:** A, B, D

**Answer Explanation:**  
A, B, and D match the JWT security rules from planning: server-only secret, forge risk if leaked, and secret changes affect verification.

C is incorrect because the client must never get the secret.

---

## Question 8

**Type:** MSQ  
**Difficulty:** Moderate

For a multi-role food app, which endpoint plans match the intended design?

A. `POST /auth/login` returns a JWT on success  
B. `POST /auth/refresh` is used to obtain a new token when the old one expires  
C. `POST /ai/chat` sends chat messages in the request body  
D. `GET /ai/chat` is preferred because chat never needs a body  

**Correct Answers:** A, B, C

**Answer Explanation:**  
A, B, and C match the planned auth and AI routes; chat uses POST because messages go in the body.

D is incorrect — chat was planned as POST, not GET.

---

## Question 9

**Type:** MSQ  
**Difficulty:** Hard

A customer JWT is valid. The customer calls `PUT /menu` to change prices. The server has a role × operation table where “update menu” is false for customer and true for restaurant owner.

Which outcomes are correct?

A. Authentication can succeed (token verifies) while authorization still rejects the update  
B. The server should reject the operation for the customer role  
C. Because the JWT is valid, the menu update must always succeed  
D. Hiding the menu editor button in the UI is enough; the API need not check the role  

**Correct Answers:** A, B

**Answer Explanation:**  
A and B are correct: a valid token proves identity; RBAC still blocks forbidden roles.

C is wrong because authorization is a separate check. D is wrong because the API must enforce rules itself.

---

## Question 10

**Type:** MSQ  
**Difficulty:** Hard

Someone changes one character in a stolen JWT and sends it on `GET /user/me`. Separately, another teammate suggests putting rate limits only in the React UI.

Which statements are correct?

A. A tampered JWT should fail verification and the server should reject the request  
B. UI-only rate limiting is enough because attackers cannot call APIs without the UI  
C. Rate limiting belongs on the API/server side because callers can hit the API directly  
D. After password change, systems typically issue a new token rather than forever trusting the old one  

**Correct Answers:** A, C, D

**Answer Explanation:**  
A matches tamper detection on verify. C matches the “don’t rate-limit only on frontend” rule. D matches the plan that password change leads to a new token.

B is incorrect — attackers can call APIs without the UI, so UI-only limits fail.
