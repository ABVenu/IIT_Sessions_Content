# Masterclass: How LLM Learns

In the previous lesson you saw that a **backend** holds shared facts, and a **transaction** keeps related updates all-or-nothing. Those systems are **rule-based**: a programmer writes what to store, and the database keeps it exact.

Chat products do a different job. You type an ordinary sentence, and a **Large Language Model (LLM)** replies in language. Nobody wrote a separate rule for every possible question.

This lesson is **how that model learns**. You will not train a model, install a library, or call an API. You will trace the ideas on paper: tokens, next-token guesses, the training loop, and the stages that turn a base model into a chat assistant.

## What You Will Learn in This Lesson

In this lesson, you will learn:

- Why **rule-based software** cannot freely handle ordinary language
- What a **Large Language Model** is, in beginner terms
- **Next-token prediction** as the core learning goal
- **Tokens** and **tokenization**, including Hindi–English mix and code
- What **training data** is, and what “the model has read” does **not** mean
- **Parameters** as the learned numbers, not a copy of the internet
- The **training loop**: predict, compare, adjust
- **Attention** and the **Transformer** at a high level
- **Pre-training**, **instruction fine-tuning**, and **alignment**
- **Training** versus **inference**
- The **context window** as working memory for one request
- **Temperature** as a generation setting, not a learning setting
- **Hallucinations**, **cutoff**, and what the model does **not** store

By the end, you will be able to walk one chat reply on paper — from typed sentence to tokens to next-piece guesses — and explain why a fluent answer is still not a database fact.

---

## Why Rule-Based Software Cannot Freely Handle Language

You already know software that follows **fixed steps**. A search on a sorted list, a sort that shifts elements, a web backend, and a database **commit** or **rollback** all run written rules.

Language is not that kind of problem. People ask the same thing in many wordings, mix Hindi and English, make typos, and invent new questions every day.

- **Official Definition:** **Rule-based software** follows explicit instructions written by a programmer. Every handled case is defined in advance.
- **In Simple Words:** A person writes the rules. The computer only executes them.
- **Real-Life Example:** A lift goes to floor 3 when you press **3**. A fee calculator uses a formula. Neither “understands” a new sentence you type.

**Need:** Products now expect you to **ask in ordinary language** — “summarise this circular,” “draft a polite WhatsApp,” “explain ACID in two lines.” A giant `if-else` list cannot cover every sentence Indians will type.

**Logic:** Language has too many valid forms. “Train late hai,” “The Patna train is delayed,” and “running late for 12393” can mean the same need. Writing a separate rule for each wording does not scale.

| What the system faces | Rule-based approach | Why it breaks for free language |
|---|---|---|
| A known, closed case | Write the rule once | Works when inputs are few and stable |
| A new wording of the same ask | Add another rule | You cannot list every sentence |
| A mix of Hindi, English, and typos | Extra keyword lists | People invent new mixes daily |
| A question nobody planned | No matching rule | The program has nothing useful to do |

**Common doubt:** “Can I just search for keywords like `late` and `train`?”  
Keyword rules miss sarcasm, order of words, and new phrases. They also fire on the wrong sentence: “I am never late for the train” contains `late` and `train`.

**Common doubt:** “My phone keyboard already suggests the next word. Is that an LLM?”  
The **habit** is similar — guess the next piece of text. An LLM does that at a **much larger scale**, for whole replies, not only three keyboard suggestions.

![Rules vs language learning — left, programmer-written if-else on a UPI amount; right, an LLM learns patterns from lots of text and guesses the next piece of a reply](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-01-rules-vs-llm.png?v=20261125)

**Activity — Same meaning, many sentences:**  
Write **five** different sentences that all mean “please reschedule tomorrow’s meeting.” Mix formal English, casual English, and Hinglish if you use it. Then write one line: could you honestly list a keyword rule for every version your friends might send? This is why language products moved from **only rules** to **learning from examples**.

Once you see that gap, you need a name for the engine behind ChatGPT, Gemini, Claude, and similar chat products. That engine is a **Large Language Model**.

---

## What Is a Large Language Model?

A **Large Language Model** is not a website, not a database, and not a person inside the computer. It is a **trained model** that continues text in a useful way.

- **Official Definition:** A **neural network** is a computing model made of many connected units (loosely inspired by brain cells) that learn patterns by adjusting internal numbers.
- **In Simple Words:** A large net of tiny calculators. Training teaches the net which connections matter.
- **Real-Life Example:** A very large office of clerks passing notes. No single clerk holds the whole language. Together they become good at “what usually comes next.”

- **Official Definition:** A **Large Language Model (LLM)** is a neural network trained on a vast amount of text to estimate the probability of the **next token** given the tokens that came before.
- **In Simple Words:** The model has practised “what usually comes next” on enormous amounts of language, so it can continue what you type.
- **Real-Life Example:** A clerk who has read lakhs of office letters can finish a sentence you start. The clerk has not memorised every letter by file number. An LLM is closer to that **habit of language** than to a filing cabinet.

**GPT** is a common family name you will see on products.

- **Official Definition:** **GPT** stands for **Generative Pre-trained Transformer** — a model that **generates** text, was **pre-trained** on lots of text, and uses the **Transformer** design.
- **In Simple Words:** Generate = write. Pre-trained = it learned before you opened the chat. Transformer = the internal design (you will meet it later in this lesson).
- **Real-Life Example:** ChatGPT is a **product**. GPT is the **kind of model** under many such products. Gemini and Claude are other products with their own model families. The **learning idea** you study today is shared.

**“Large” refers to three things together:**

- **Model size** — billions of **parameters** (learned numbers inside the network)
- **Training data** — a huge collection of text, and sometimes code
- **Compute** — specialised computers run for a long time during training; you usually **use** a finished model through an app

**What an LLM is good at:**

- Drafting and rewriting text in many languages
- Summarising a long circular into short points
- Explaining a concept in simpler words
- Suggesting a first draft of an email, notice, or comment when the request fits learned patterns

**What an LLM is weak at without extra design:**

- Guaranteed factual accuracy — it **predicts language**, it does not **look up** a ledger
- Private facts it never saw — your local database rows are not inside the model
- Exact long arithmetic unless a tool or a careful check is added
- Live events after its **training cutoff** unless the product also searches the web

**Logic to remember:** Treat an LLM as a **strong language predictor**, not as a replacement for the **database** you studied earlier. A UPI balance belongs in a database with **transactions**. A draft explanation of ACID can come from an LLM — then a human still checks it.

**Common doubt:** “Does the model store a copy of the whole internet?”  
No. Training **compresses patterns** into parameters. It is not a searchable backup of every webpage.

**Common doubt:** “Is ChatGPT the same as Gemini?”  
Different products, policies, and model families. Most modern chat models share the same broad recipe: **tokenization + Transformer + next-token prediction**, plus extra training to behave as an assistant.

**Activity — Label the claim:**  
For each line, write **True**, **False**, or **Partly true**, and one short why:

1. An LLM is a website.
2. An LLM can draft a polite email because it learned how emails usually sound.
3. Deleting a row in a college database automatically changes what a public chat model “knows.”
4. ChatGPT, Gemini, and Claude are products that **use** large language models.

Expected direction:
- (1) False — the website is the product window.
- (2) True — language patterns.
- (3) False — your database is not the model’s weights.
- (4) True.

Connecting idea: If the model is a language predictor, you next need the exact habit it was trained to perform: **guess the next piece of text**.

---

## The Learning Goal: Predict the Next Token

Everything in this lesson hangs on one job. During learning, the model is not asked “be wise.” It is asked, again and again, **what comes next?**

- **Official Definition:** **Next-token prediction** is the task of estimating which token is most likely to follow a given sequence of tokens.
- **In Simple Words:** Cover the next piece of a sentence. Guess it. Check. Repeat.
- **Real-Life Example:** Your phone keyboard offers `going`, `fine`, or `sorry` after you type `I am`. An LLM does the same kind of guess for a **whole reply**, one piece at a time.

The model does **not** jump to a finished paragraph in one shot. It writes **one token**, adds it to the text, then guesses again.

### A worked trace — one sentence

Start with what a person typed:

`The train to Patna is`

The model only chooses the **next piece**. From language it was trained on, trains to a city often continue with delay, crowd, or weather. Its top guesses might look like this (numbers are **teaching examples**, not a live model dump):

| Rank | Next piece | Relative strength (teaching picture) |
|---|---|---|
| 1 | late | strongest |
| 2 | crowded | close |
| 3 | cancelled | possible |
| 4 | empty | weaker |

Suppose it picks **late**. The text is now:

`The train to Patna is late`

It runs the same guess again. After “late,” a word like **today** may be strong. Then **because**, then **of**, then **fog**.

```text
The train to Patna is
        → late
        → today
        → because
        → of
        → fog.
```

A long answer is this loop hundreds of times. A poem, a summary, and a block of code are produced the **same** way: **one next piece, then the next.**

![One next piece at a time — the prompt “The train to Patna is” ranked against late, crowded, cancelled, empty, then grown token by token into a full sentence](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-02-next-token-loop.png?v=20261125)

**Strategic point:** Every chat reply is a chain of local guesses, not one planned essay. Training teaches this habit. Truth is a separate job.

**Need:** This single habit is what training teaches. Later “chat” behaviour is this habit, shaped so the continuation looks like a helpful answer.

**Logic:** Fluency comes from repeating a local guess. Truth is **not** guaranteed, because the training target was “likely next piece,” not “check the IRCTC live board.”

**Common doubt:** “Then how does it answer a question instead of only finishing my sentence?”  
Your question is the **start of the text**. After extra training (later in this lesson), the likely continuation of a question is an **answer**, not a second question.

**Common doubt:** “Does it plan the whole paragraph first?”  
From the outside it looks planned. Internally, each new piece is a guess given **everything already written**, including your prompt and the tokens it just produced.

**Activity — Be the next-token model:**  
Complete this stem **three** different ways, writing **only the next word** each time, then the word after that, until you have a full sentence:

`After the UPI beep, I`

For each version, circle the first word you chose and write why it felt likely (habit, story, or joke). This is the student’s version of next-token prediction: you are not looking up a bank ledger; you are continuing language.

Connecting idea: The “piece” in “next piece” is usually not a full dictionary word. The model reads **tokens**.

---

## Tokens: How Text Becomes Pieces

Computers inside the model do not store your handwriting. They store **numbers**. **Tokenization** is the bridge from a sentence to those numbers.

- **Official Definition:** A **token** is a chunk of text — a word, a subword, a punctuation mark, or a symbol — that the model treats as one unit.
- **In Simple Words:** A token is a puzzle piece of language, not always a whole English word.
- **Real-Life Example:** `"ChatGPT"` may split into pieces such as `Chat`, `G`, `PT`. `"Mumbai"` may stay one piece. `"Riyansh"` may split because the full name is rarer.

- **Official Definition:** **Tokenization** splits raw text into tokens and maps each token to an integer **token ID** using a fixed **vocabulary**.
- **In Simple Words:** Cut the sentence into the pieces this model was trained on, and give each piece a serial number.
- **Real-Life Example:** A pantry labels jars (`dal`, `chana`, `haldi`) instead of dumping whole sacks. The model reads labelled jars, not your handwriting on a bag.

- **Official Definition:** A **vocabulary** is the closed list of tokens a given tokenizer knows, each with an ID.
- **In Simple Words:** The model’s dictionary of allowed pieces.
- **Real-Life Example:** If a rare village name is not in the list as one piece, it is built from smaller pieces, the way a long Hindi name might be typed in parts.

**Why subwords exist:**

- A vocabulary cannot list every name, typo, and future word as one entry.
- Rare words split into smaller pieces so the list stays finite.
- English, Hindi in Roman script, digits, emoji, and code can share some pieces; others are family-specific.

**Effects you will notice in real typing:**

| Text you type | Typical observation | Why it matters |
|---|---|---|
| Short English words | Often one token each | Cheap in the context window |
| Names like `Riyansh`, `Guwahati` | May split | More tokens for the same letters |
| Hinglish (`kal milte hai`) | Mix of whole words and pieces | Count is not “number of English words” |
| Code (`if`, `=`, `{`) | Symbols are tokens too | A short program can be many tokens |
| Emoji | One or more tokens | Counts toward the same window |

Token IDs are **serial numbers**, not meanings. In a teaching diagram, `500` the word and `500` an ID can look similar — they are not the same kind of thing. The ID is just the jar’s barcode.

![Text becomes tokens, tokens become IDs — “Pay Riya 500 rupees” split into subword chips, each mapped to a vocabulary ID the model can read as a number](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-03-tokenization.png?v=20261125)

**Need:** Training and reply generation both run on tokens. If you think in “words,” you will miscount length, cost, and what the model actually saw.

**Logic:** Two models can split the **same** sentence differently because they were trained with different vocabularies. There is no single universal token list.

**Common doubt:** “Is a token always a word?”  
No. Punctuation, spaces (in some schemes), subwords, and symbols all count.

**Common doubt:** “If I type faster, do I create fewer tokens?”  
Speed does not change tokenization. The **characters you send** do.

**Activity — Split on paper (not with a program):**  
Take this sentence:

`Kal 7 baje IRCTC pe seat check karna`

1. Underline what you think might stay as **whole words**.
2. Circle what might **split** (names, digits, mixed spellings).
3. Count your guessed token total, then write: “My word count is ___; my token guess is ___.”

There is no single perfect student answer — that is the point. Tokenization is **model-specific**. You are practising the idea, not matching a live tokenizer.

Connecting idea: Tokens are the alphabet of learning. The **text the model practised on** is the library.

---

## Training Data: What the Model Reads

Learning needs examples. For an LLM, those examples are **text** (and, in newer systems, images or audio too). This lesson stays with text.

- **Official Definition:** **Training data** for an LLM is a large **corpus** of text used to practise next-token prediction.
- **In Simple Words:** The reading material the model was shown, billions of times, in pieces.
- **Real-Life Example:** Board-exam preparation from many past papers teaches how questions and answers usually sound. It does not mean the student photocopied every paper into a bag.

Typical sources in public descriptions of large models include books, websites, Wikipedia-style pages, code repositories, and other licensed or publicly available text. Exact mixes differ by company and are often only partly disclosed.

**What “the model has read” means:**

- It **saw patterns** in that corpus during training.
- Those patterns were **compressed** into parameters.
- A sentence in the corpus is **not** guaranteed to be stored word-for-word like a file.

**What it does not mean:**

- It does not mean the model can open your **college database**.
- It does not mean it watched **yesterday’s** UPI ledger.
- It does not mean it has a live IRCTC seat map unless the **product** adds a search or a tool.

- **Official Definition:** A **training cutoff** (or knowledge cutoff) is the date after which new public events were **not** in the training corpus.
- **In Simple Words:** The library closed on a date. News after that date is not inside the weights.
- **Real-Life Example:** A textbook printed in 2023 cannot, by itself, describe a 2026 exam circular. The chat product might search the web — that is an **add-on**, not the weights “updating themselves.”

**Need:** A fluent reply often feels like a live lookup. Cutoff and corpus limits explain many confident mistakes about recent events.

**Logic:** If a fact was rare, missing, or wrong in the corpus, the model’s next-token habit can repeat that gap.

**Common doubt:** “If it saw my public blog, can it quote me exactly?”  
Sometimes a model reproduces a familiar phrase. That is not the same as a database `SELECT`. Do not build a product that **depends** on exact recall of one webpage.

**Activity — Corpus vs live register:**  
Draw two boxes. Label the first **Training corpus** and list three kinds of text that might be in it (news article, recipe, Python tutorial). Label the second **Live system** and list three things that must stay in a database (wallet balance, exam seat, last UPI). Draw a cross between “wallet balance” and “training corpus.” Write one line: the LLM can **talk about** UPI; it cannot **be** the UPI ledger.

Connecting idea: If the corpus is the reading material, **parameters** are what the student actually retains.

---

## Parameters: What Gets Learned

After training, you do not ship the whole corpus with the app. You ship a file of **learned numbers**.

- **Official Definition:** **Parameters** (also called **weights**) are the adjustable numbers inside the neural network that are updated during training so next-token guesses improve.
- **In Simple Words:** Knobs. Training turns the knobs. After training, the knobs stay mostly fixed while you chat.
- **Real-Life Example:** A radio has many small dials. Once they are set for a station, you listen — you do not rebuild the radio each time you want a song.

**How to picture “large”:**

- A small student project might have thousands of parameters.
- A modern LLM has **billions** or more.
- More knobs can store richer patterns — and need more data and more computers to set.

**Parameters are not:**

- A folder of every webpage
- Your chat history
- A table of true facts with **ACID** guarantees

**Parameters are:**

- A compressed summary of **what usually follows what** in the training text
- Shared across all users of that model version
- Changed only when the lab **trains or updates** the model, not when you send one WhatsApp-style prompt

**Need:** This distinction stops a dangerous design idea: “the model will remember our customers.” Memory of customers belongs in a **database** with access rules. The model can **word** a reply if you pass the allowed facts in the prompt.

**Common doubt:** “If parameters store knowledge, is that knowledge always true?”  
Parameters store **statistical patterns**, including errors, bias, and fiction that appeared in the corpus.

**Activity — Knob vs file cabinet:**  
In your notebook, draw a **file cabinet** (database) and a **mixer board of knobs** (parameters). Write one fact under the cabinet: `Riya wallet = 1000`. Write one pattern under the knobs: `after “Dear Sir,” a formal letter often continues politely`. Then answer: if Riya spends ₹200, which drawing must change for the product to stay honest?

Connecting idea: You now have pieces (tokens), reading material (data), and knobs (parameters). The **training loop** is how the knobs get turned.

---

## The Training Loop: Predict, Compare, Adjust

Training is repetitive practice. The model is shown text where the next token is known, and it is nudged whenever its guess is wrong.

- **Official Definition:** The **training loop** repeatedly lets the model **predict** the next token, **compares** that prediction with the true next token, computes a **loss**, and **adjusts** parameters to reduce future loss.
- **In Simple Words:** Guess. See the real next piece. Measure how wrong. Turn the knobs a little. Repeat millions of times.
- **Real-Life Example:** A spelling practice book shows “nec__sary.” You guess. The book shows “necessary.” You feel the miss and try to remember the pattern for next time.

Keep four words in order:

1. **Predict** — given the tokens so far, score every token in the vocabulary as a possible next piece.
2. **Compare** — the training text already knows the true next token.
3. **Loss** — a number for “how surprised the model should be”; high when the guess was poor.
4. **Adjust** — change parameters slightly so the true token would have scored better.

- **Official Definition:** **Loss** (in this setting) is a measure of mismatch between the model’s predicted next-token probabilities and the actual next token in the training text.
- **In Simple Words:** A “how wrong was that guess?” score. Training tries to make this score smaller on average.
- **Real-Life Example:** Marks lost on a fill-in-the-blank. You do not need the formula to understand the job: fewer lost marks over time.

![The training loop — predict the next word, compare guess with the true next token, measure loss, adjust parameters, then repeat](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-04-training-loop.png?v=20261125)

**Strategic point:** Learning is not copying files into a cabinet. It is turning knobs so the next guess gets less wrong, over huge amounts of text.

**Need:** Without this loop, “learning” would only mean storing files. The loop is why the model **generalises** to sentences it has not seen in that exact form.

**Logic:** One adjustment is tiny. Strength comes from **scale** — many examples, many steps, many knobs.

You are not writing training code or running this loop on a laptop. Labs do that on large clusters before a product exists.

**Common doubt:** “Does the model get a tick or a cross like an MCQ?”  
The idea is similar, but the “tick” is a **soft score** over the whole vocabulary, not a single yes/no. Many almost-right tokens can share some credit.

**Common doubt:** “If it trains on a sentence once, does it memorise it?”  
Sometimes frequent text leaves a strong mark. The design goal is still **pattern**, not a guaranteed photocopy of each line.

**Activity — You are the model for five blanks:**  
Copy this stem:

`Please find attached the`

Without looking ahead, write your **first guess** for the next word. Then reveal a “true” continuation used in many office mails: `Please find attached the invoice`.

In your notebook fill:

- My guess: ______
- True next word: **invoice**
- Would I turn my mental knob toward “invoice” after office mails? Yes / No
- A second likely office word I might still expect: ______ (for example `report`, `resume`)

You just acted the four steps: predict, compare, feel the miss, adjust your expectation.

Connecting idea: Why did this loop suddenly work so well for language after 2017? The design that made long text practical is the **Transformer**, and its key habit is **attention**.

---

## Attention and the Transformer, at a High Level

Older language systems read a sentence mostly **in order** and easily lost the start by the time they reached the end. A long paragraph was a leaky bucket.

- **Official Definition:** A **Transformer** is a neural-network design that processes a sequence mainly through **attention**, allowing each token to draw information from other tokens in the current context.
- **In Simple Words:** Instead of walking the sentence like a single-file queue that forgets the back, the model looks across the current window and asks which words matter **for this next guess**.
- **Real-Life Example:** In a crowded railway announcement, you ignore most chatter and **attend** to your train number and platform. Attention is that focusing, done for every token.

- **Official Definition:** **Attention** (in Transformers) computes how much each token should **weight** other tokens when building a new representation for the next prediction.
- **In Simple Words:** “For guessing the next piece, which earlier words should I care about more?”
- **Real-Life Example:** In `The keys to the cupboard are`, the verb **are** should agree with **keys**, not **cupboard**. Attention can keep **keys** loud even though **cupboard** is nearer.

![Attention — in “Aman told Riya that the wallet PIN, not the UPI ID, must stay secret,” wallet PIN and secret stay loud for the next guess while nearby UPI ID stays quieter](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-07-attention.png?v=20261125)

**Strategic point:** **Near** is not the same as **important**. Attention is a weighting over tokens in this window, not a person “caring.”

**Why this matters for learning:**

- Long instructions stay usable, up to the **context window**.
- Words that belong together — subject and verb, name and city, `if` and matching code — can influence each other without sitting side by side.
- The same design became the backbone of GPT-style models and most modern chat LLMs.

You do **not** need the matrix algebra in this lesson. Hold this stack as a story:

1. Tokens become numbers (**IDs**), then vectors (**embeddings** — a list of numbers per token).
2. Many **layers** of attention + a small feed-forward network refine those vectors.
3. A final step scores the whole vocabulary: “which token should come next?”

- **Official Definition:** An **embedding** is a numeric vector that represents a token so the network can compute with it.
- **In Simple Words:** The token’s “address in meaning-space,” learned during training — not a dictionary definition you can read as English.
- **Real-Life Example:** Two spices that are used together in recipes might sit nearer in a cook’s head than a spice and a bus ticket. Embeddings place tokens in a space where “near” is useful for prediction.

**Need:** Product pages repeat the word **Transformer**. The useful idea is **attention over the current tokens**, not a brand name.

**Logic:** Attention is still **inside one request’s context**. It is not lifelong memory of your last month of chats unless the **app** resends that history.

**Common doubt:** “Does attention mean the model understands like a person?”  
No. It means some tokens get **higher weight** in the next guess. That can look like understanding and still be a statistical focus.

**Common doubt:** “Is GPT the only Transformer?”  
No. GPT is one family that uses this design. The shared headline is: **attention made large language models practical**.

**Activity — Circle what should be loud:**  
Sentence: `Aman told Riya that the wallet PIN, not the UPI ID, must stay secret.`

If the model is about to write the next sentence about **what must stay secret**, circle the words it should attend to most.

Expected core: **wallet PIN** and **secret**. Cross out a nearby distractor that should be quieter as “the thing to hide”: **UPI ID**. Write one line on why **nearness** is not the same as **importance**.

Connecting idea: Attention is the engine design. The **curriculum** of learning still happens in stages.

---

## Three Stages of How an LLM Learns

A base model that only continues internet text is not yet a polite assistant. Labs usually shape it in stages.

![Three stages of how an LLM learns — pre-training on lots of text, instruction fine-tuning to follow requests, then alignment toward helpful and safer replies](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-05-three-stages.png?v=20261125)

**Strategic point:** Fluency comes from pre-training. “Answer as an assistant” comes from later stages. Alignment changes **preference**, not a magic truth layer.

### Stage 1 — Pre-training

- **Official Definition:** **Pre-training** is large-scale next-token (or similar) training on a broad corpus so the model learns general language, facts-as-patterns, and form.
- **In Simple Words:** Read the library. Practise “what comes next” until sentences sound like language.
- **Real-Life Example:** Years of reading newspapers, novels, and textbooks before anyone asks you to work as a helpdesk clerk.

**Result:** a **base model** — strong at continuing text, not necessarily good at “Answer the user helpfully in a chat box.”

### Stage 2 — Instruction fine-tuning

- **Official Definition:** **Fine-tuning** continues training on a narrower dataset so the model adapts to a style or task. **Instruction fine-tuning** uses examples of **instructions and good replies**.
- **In Simple Words:** After general reading, practise being a clerk: question in, useful answer out.
- **Real-Life Example:** A trainee who already knows English now drills “customer asks X → reply in this office tone.”

**Result:** the model is more likely to **follow a prompt** instead of only rambling like a webpage.

### Stage 3 — Alignment

- **Official Definition:** **Alignment** (including methods such as **RLHF** — Reinforcement Learning from Human Feedback) further shapes the model so people prefer its replies: more helpful, more honest, less harmful, according to the lab’s policy.
- **In Simple Words:** Humans (or other models trained from human ratings) score answers. The model is nudged toward the answers raters liked.
- **Real-Life Example:** A call-centre coach listens to practice calls and says “this reply was clear; that one was rude; that one invented a refund.” The trainee adjusts.

You do not need the RLHF algorithm. Hold the **job**: after pre-training, extra learning teaches **how to be an assistant**, not only how to continue a blog.

| Stage | What is learned | Everyday picture | What you meet in the chat box |
|---|---|---|---|
| **Pre-training** | General language via next-token practice | Reading the library | Raw fluency |
| **Instruction fine-tuning** | Follow requests; answer as an assistant | Office letter format | “Sure, here is a summary…” |
| **Alignment** | Prefer helpful, honest, safer replies | Coach’s ticks and crosses | Refusals, cautious tone, fewer toxic completions |

**Need:** This three-stage story explains why a base model and a chat product feel different, even when they share a family name.

**Logic:** Each stage still uses the same core loop — predict, compare, adjust — on **different kinds of examples**.

**Common doubt:** “Is fine-tuning the same as me sending a long prompt?”  
No. A prompt is **context for one request** (inference). Fine-tuning **changes parameters**. Your typed message does not retrain the public model.

**Common doubt:** “If it is aligned, can it still be wrong?”  
Yes. Alignment changes **style and policy**, not a magic truth layer. Fluent wrong answers still happen.

**Activity — Match the stage:**  
Write **P** (pre-training), **F** (instruction fine-tuning), or **A** (alignment) beside each:

1. Practising next-token prediction on a huge mix of books and websites.
2. Practising on pairs like “Summarise this” → a short, clear summary.
3. Preferring a reply that refuses to help with a scam, after raters marked safer answers higher.
4. A base model that continues a poem in the same rhyme but ignores “write it as bullet points.”

Expected: 1-P, 2-F, 3-A, 4-P (base behaviour without instruction training).

Connecting idea: Those stages happen **before** you open the app. What you experience when you type is usually **inference**.

---

## Training vs Inference

Mixing these two words causes most beginner confusion.

- **Official Definition:** **Training** is the process of updating parameters using data and a loss so predictions improve.
- **In Simple Words:** Learning time. Knobs move. This is expensive and rare for a big model.
- **Real-Life Example:** A school year of classes and tests. You do not repeat class 12 every time someone asks you a question on the metro.

- **Official Definition:** **Inference** is using a **trained** model to produce outputs on new input — for an LLM, generating the next tokens of a reply.
- **In Simple Words:** Using time. Knobs stay still (for that version). You type; it replies.
- **Real-Life Example:** Answering one question in the exam hall using what you already learned.

![Training vs inference — training is a long factory process that sets knobs; inference is you asking “Explain ACID” and the frozen trained model writing a reply inside the current context window](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-06-train-vs-inference.png?v=20261125)

| | Training | Inference |
|---|---|---|
| **When** | Before the product version ships (and at later official updates) | Every time you send a message |
| **Knobs** | Move | Stay fixed for that model version |
| **Needs** | Huge data + clusters of specialised computers | Enough computers to run the model for your request |
| **You** | Almost never run this for ChatGPT-scale models | This is the only phase you meet in the chat box |
| **Updates the public model?** | Yes, when the lab trains | No — your prompt is not a training example unless a product separately collects data under its policy |

**Need:** People say “I trained ChatGPT on my notes” when they only **pasted** notes into the chat. Pasting is inference with extra **context**. It does not turn the knobs of the hosted model.

**Logic:** Products may **store** chats for quality or memory features. That is an **app** decision. It is still not the same as the original pre-training loop.

**Common doubt:** “Does the model get smarter after my conversation?”  
For a typical public chat model, **not in the weights**, from your one chat. The next user does not receive your private thread as new training.

**Activity — Label training or inference:**  
Write **T** or **I**:

1. A lab runs next-token practice on a huge corpus for weeks.
2. You ask, “Explain isolation in one line,” and a reply appears.
3. Engineers fine-tune on instruction pairs.
4. A friend pastes a PDF into the chat and asks for a summary.

Expected: 1-T, 2-I, 3-T, 4-I (the PDF is context for this request).

Connecting idea: Inference still cannot “see” an unlimited past. It sees a **window**.

---

## Context Window: Working Memory for One Request

The model does not hold your whole life. For one generation, it considers a limited number of tokens.

- **Official Definition:** A **context window** is the maximum number of tokens the model can consider at once for one request (prompt + conversation so far + generated reply, depending on the product).
- **In Simple Words:** The size of the desk. Only papers on the desk can affect the next word.
- **Real-Life Example:** An open-book test where only **ten pages** fit on the table. Page 11 is on the floor. It cannot help the current answer.

![Context window as a desk — only system instruction, current question, recent turns, and tokens already written sit on the desk; early chat and the database lie on the floor](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-08-context-window.png?v=20261125)

**Strategic point:** Attention can only use tokens that still fit. A long chat that “forgets” the start is usually **overflow**, not a mind going blank.

**What sits on that desk:**

- The **system** instruction the product sends (tone, safety, role)
- Your **current** question
- Earlier turns **if the app resends them**
- The tokens the model has **already generated** in this reply

**What does not sit there by magic:**

- A chat from last month, unless the product stored and **fed it back**
- Your database
- Files you never uploaded

**Need:** Long chats “forget” the beginning when the window is full. It is easy to blame the model’s “intelligence.” Often the early tokens simply **fell off the desk**.

**Logic:** Attention can only attend to tokens that are **in the window**. Overflow is a packing problem, not a moral failing of the model.

**Common doubt:** “Then how do some apps remember my name next week?”  
The **application** saved a fact and put it back into a later prompt, or stored it in a database. That is product memory, not infinite model memory.

**Activity — Desk overflow:**  
Suppose the window is **tiny**: only 20 tokens (a teaching number, not a real product limit). You paste a 15-token policy, then a 10-token question. On paper, tick which part is at risk of being cut if the product keeps the **latest** tokens. Write one sentence on why a short question at the end can crowd out an important rule at the start — and why putting the **critical rule closest to the question** is a practical habit.

Connecting idea: Even inside a full window, the model does not always pick the single most likely token. **Temperature** changes that choice.

---

## Temperature: A Generation Setting, Not a Learning Setting

Temperature does **not** teach the model new facts. It only changes how strictly inference follows the top guess.

- **Official Definition:** **Temperature** is a setting that reshapes next-token probabilities during generation: lower values make the model stick closer to high-probability tokens; higher values increase variety.
- **In Simple Words:** Low temperature = take the safe suggestion. High temperature = sometimes tap a lower suggestion.
- **Real-Life Example:** Phone keyboard: the first chip is the boring likely word. A higher temperature is occasionally tapping suggestion three.

| Setting | Behaviour | When people want it |
|---|---|---|
| **Low** (near 0) | Stays with the strongest guesses | Definitions, summaries of a given paragraph, stable wording |
| **Medium** | Some variety | Everyday chat |
| **High** | More surprising word choices | Brainstorming slogans, stories |

**Need:** A “more creative” setting does not make the model **know more**. It only samples the existing distribution more loosely.

**Logic:** If the model never learned a fact, raising temperature will not fetch it from a database. It may invent a fluent stand-in — which is one path to **hallucination**.

**Common doubt:** “Is temperature adjusted during pre-training?”  
Treat temperature as an **inference dial** on a trained model. The learning loop you studied is separate.

**Activity — Same stem, two policies:**  
Stem: `A good study timetable starts with`

Write **one** continuation as if you must pick the **most ordinary** next words (low temperature). Write **one** continuation that is still grammatical but more unusual (high temperature). Then mark which version you would trust for an exam-prep notice, and which for a poster headline.

Connecting idea: Fluent unusual text can still be false. That problem has a name.

---

## Hallucinations and the Limits of Learning

An LLM can sound like a confident teacher and still be wrong. That is not a rare bug at the edge. It follows from **what was learned**.

- **Official Definition:** A **hallucination** (in LLM use) is generated content that is fluent and plausible but **factually wrong**, invented, or unsupported.
- **In Simple Words:** The sentence looks finished and professional. The fact is not reliable.
- **Real-Life Example:** “Albert Einstein invented the light bulb” is smooth English and false. A fake IRCTC PNR that **looks** like a PNR is the same class of error.

**Why learning produces this:**

- The training target was **likely next tokens**, not “query the source of truth.”
- The corpus contains errors, fiction, outdated pages, and guesses copied as fact.
- At inference, the model must **always pick something** if it keeps generating. It does not have a built-in “I checked table 4” step.

**Link to the previous lesson, on purpose:**

- A **database transaction** is built so related facts stay **exact**.
- An **LLM reply** is built so related **words** stay **likely**.
- Use the database for balances, seats, and receipts. Use the LLM for drafts, explanations, and wording — then **verify**.

![Fluent is not the same as committed — an LLM chat bubble can sound like a successful UPI, while only a database COMMIT with ACID is a ledger fact](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-09-fluent-vs-ledger.png?v=20261125)

**Strategic point:** Draft and explain with the LLM. Verify **money, seats, and marks** in the system of record. A finished-sounding sentence is not a **COMMIT**.

| Job | Better home | Why |
|---|---|---|
| Wallet balance after a transfer | Database + transaction | Must be exact and durable |
| Seat booked or not | Database + rules | Two passengers cannot share one seat |
| First draft of “explain ACID” | LLM | Language pattern, then you check |
| Yesterday’s live match score | Live data source, not weights | Cutoff and no ledger |

**Other limits that sit next to hallucination:**

- **Bias** — a skewed corpus can skew completions (who is imagined as a “CEO,” whose dialect is treated as “wrong English”).
- **Privacy** — secrets in a prompt can leak into a reply in the same window. That still does not mean they entered the “global brain.”
- **No built-in calculator or database** unless the product **adds tools**. Cutoff already covers news after the corpus date.

**Need:** Your professional habit is: **fluent ≠ verified**. This is the same discipline as not trusting a green “Paid” stamp with no server check.

**Common doubt:** “If I ask it to be honest, will hallucinations stop?”  
A clear prompt helps. It does not install a truth engine. For marks, money, and medicine, **check a source**.

**Activity — Spot fluent vs true:**  
Which of these could be a hallucination even if the English is perfect? Write **Yes** or **Need a source**:

1. “ACID includes Atomicity, Consistency, Isolation, Durability.”
2. “Your UPI of ₹1,250 to Ananya Sharma at 2:03 PM succeeded.”
3. “The capital of France is Paris.”
4. “Paper X, DOI 10.9999/example, proves this drug is safe.”

Expected:
- (1) and (3) are standard facts you can still confirm in notes.
- (2) **must** come from a payment system, never from model weights.
- (4) invented citations are a classic hallucination pattern — **Need a source**.

Connecting idea: Close the loop by listing what the model **never** learned as a live store.

---

## What an LLM Does Not Learn or Store

This section is a checklist. Keep it beside the training story so the two do not collapse into “the AI knows.”

An LLM’s **weights** do not contain:

- Your **private database** rows (wallets, marks, bookings)
- Files on your laptop that you never sent
- Secrets in a `.env` file
- Guaranteed copies of every page in the training corpus
- A live clock of “what is true this minute”

An LLM **can** use, in **this** request only, whatever the product puts in the **context window**:

- Your pasted paragraph
- A retrieved document the app attached
- Previous turns the app resends
- Tool results (search, database query) **if** the product is designed that way

**Need:** Good system design keeps **systems of record** (databases, banks, IRCTC) separate from **language engines**. The previous lessons on backends and transactions are not replaced by this lesson. They are the other half of a safe product.

**Activity — Design a one-line rule:**  
Finish this sentence in your notebook:

`If the answer must be true for money, seats, or marks, I will ________, and I will use an LLM only to ________.`

A solid fill: **read it from the system of record / draft the wording or explanation, then verify**.

Connecting idea: You now have every piece. Walk **one question** from typing to reply without opening a coding environment.

---

## One Question, End to End — Paper Walk

Use a question that connects to what you already know: `Explain isolation in two lines.`

Do this on paper. You are tracing **inference** on a model that **already finished training**.

![One question end to end — type, tokenize, context window, Transformer and attention, pick next token with temperature, reply grows; a tool can add a database fact before attention; hallucination can start when the next token is picked](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-sdai-2606/masterclasses/sdai2606/session05/session05-10-end-to-end.png?v=20261125)

**Strategic point:** In this walk the **knobs do not turn**. No ledger row changes unless another system is called. Hallucination can start when a likely but wrong token is picked and then continued.

1. **You type** the sentence in a chat box. The app may add a hidden instruction such as “be a concise tutor.”
2. **Tokenization** splits the visible text (and the hidden instruction) into tokens and IDs.
3. Those IDs sit in the **context window** with any earlier turns the app still sends.
4. The **Transformer** (attention + layers) scores the vocabulary for the **next** token.
5. A **decoding** choice happens: pick the top token, or sample, influenced by **temperature**.
6. That token is appended. Steps 4–5 repeat until the product stops (end token, length limit, or user halt).
7. The app shows the joined text as a paragraph. **No database row changed** unless some other system was called.

| Step | What happens | What does not happen |
|---|---|---|
| Type the question | Text enters the app | The public model’s knobs do not turn |
| Tokenize | Pieces and IDs | The model does not “read handwriting” |
| Attend + predict | Next-token scores | No `SELECT` on a marks table |
| Sample / pick | One token committed to the reply | Not a full planned essay in one go |
| Loop | Reply grows | Early prompt can drop if the window fills |
| Display | You read English | Fluency is not a commit of a business fact |

**Activity — Narrate the walk:**  
Without looking back, write six short labels in order for the walk above. Tick **one** place a hallucination can enter: steps 4–5, when a likely but wrong token is chosen and then continued. Tick **one** place a product could add a database: a **tool** result placed into context before generation.

---

## Common Mix-Ups

| People say | More accurate here |
|---|---|
| “The LLM is a database” | Parameters store **patterns**, not ACID rows |
| “I trained ChatGPT with this paste” | You provided **context** for **inference** |
| “It understands me” | It **predicts** likely tokens given the window |
| “Token means word” | Tokens are **pieces**; they often split names and code |
| “Higher temperature means smarter” | Higher temperature means **more variety**, not more knowledge |
| “It remembers me forever” | Only if the **app** stores and resends facts |
| “Aligned means always true” | Alignment is **preference and policy**, not a truth oracle |
| “Attention means it cares” | Attention is **weights over tokens** in this window |
| “Cutoff is a bug” | Cutoff is a **limit of the corpus date** |
| “One Transformer brand” | Transformer is a **design**; GPT is one family that uses it |

**Activity — Correct the sentence:**  
“I stored all student marks inside the LLM so the whole class can see the same total.”  
Correct: marks belong in a **backend database** with rules and transactions. An LLM can **explain** a marksheet you paste; it must not **be** the marksheet.

---

## Strategic Points to Lock In

Keep these six lines. They are the spine of the lesson.

- **Language vs rules:** Ordinary language has too many wordings for a complete `if-else` list, so chat products use an LLM.
- **The learning goal:** An LLM learns by predicting the **next token**, again and again.
- **What is stored:** **Parameters** hold compressed patterns. A **database** holds exact rows. They are not the same store.
- **How knobs move:** Training is predict → compare → loss → adjust. Your chat is almost always **inference**.
- **What the model can see now:** Only the **context window**. Attention weights tokens on that desk, not your whole life.
- **Fluent ≠ committed:** Use the LLM to draft and explain. Verify money, seats, and marks in a **system of record**.

---

## Key Takeaways

- **Rule-based software** executes written cases. **Ordinary language** has too many wordings for a complete `if-else` list, so modern chat products use a **Large Language Model**.
- An **LLM** is a **next-token predictor** trained at large scale. **GPT** names a common family: Generative Pre-trained Transformer. Chat apps are the window; the model is the engine.
- Text becomes **tokens** and **IDs** through a **vocabulary**. Hindi–English mix, names, and code often use **more tokens** than a casual word count suggests.
- **Training data** is a corpus of examples, not your live ledger. **Parameters** compress patterns. They are not a copy of the internet and not an ACID database.
- The **training loop** is predict → compare → **loss** → adjust. **Pre-training**, **instruction fine-tuning**, and **alignment** reuse that loop on different examples to move from a base model to a chat assistant.
- **Attention** in a **Transformer** lets tokens in the current **context window** influence each other. **Training** turns knobs; **inference** uses them. **Temperature** only changes how freely the next token is sampled.
- **Hallucinations** happen because the learned goal was likely language, not a verified lookup. Keep **money, seats, and marks** in systems of record. Use the LLM to **draft and explain**, then **check**.

These ideas prepare you to use chat models as language engines — and to keep backends, databases, and transactions as the place where facts must stay exact.

**Say-aloud checks:** Why is a keyword list a weak chatbot? What is one next-token step? Why is a token not always a word? What moves in training that does not move in inference? Why can a fluent citation still be fake?

If any answer is shaky, reread that heading. You are ready for later lessons on prompting and products when these five answers are short and clear.

---

## Important Commands, Libraries, Terminologies Used

This lesson is conceptual. There is no library to install. Use the table for revision.

| Term / Idea | Meaning (quick revision) |
|---|---|
| **Rule-based software** | Program follows human-written cases in advance |
| **Large Language Model (LLM)** | Neural net trained to predict the next token from huge text |
| **GPT** | Generative Pre-trained Transformer — a common LLM family |
| **Next-token prediction** | Guess the next piece of text given the pieces so far |
| **Token** | A vocabulary piece: word, subword, punctuation, or symbol |
| **Tokenization** | Split text into tokens and map them to IDs |
| **Vocabulary** | Closed list of tokens a tokenizer knows |
| **Token ID** | Integer barcode for a token; not the meaning of the word |
| **Training data / corpus** | Text used to practise next-token prediction |
| **Training cutoff** | Date after which new events are not in the weights |
| **Parameter / weight** | Learned number (knob) inside the network |
| **Training loop** | Predict, compare, compute loss, adjust parameters |
| **Loss** | Score of how wrong the next-token guess was |
| **Neural network** | Layers of connected units that transform numbers |
| **Embedding** | Numeric vector representing a token |
| **Transformer** | Design that uses attention over the current token sequence |
| **Attention** | Weighting which tokens matter for the next prediction |
| **Pre-training** | Broad next-token learning on a large corpus |
| **Base model** | Strong text predictor, not yet a polished assistant |
| **Fine-tuning** | Further training on a narrower task or style |
| **Instruction fine-tuning** | Practice on instruction → good-answer pairs |
| **Alignment / RLHF** | Extra shaping toward replies people prefer (helpful, safer) |
| **Training** | Updating parameters (learning) |
| **Inference** | Using a trained model to generate a reply |
| **Context window** | Maximum tokens considered for one request |
| **Temperature** | Inference dial: low = safer top guesses; high = more variety |
| **Hallucination** | Fluent output that is false or invented |
| **System of record** | Database or ledger that must stay exact (balances, seats, marks) |
