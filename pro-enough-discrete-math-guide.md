# The "Pro Enough" Guide to Discrete Math

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! If you're studying computer science or engineering, discrete math is probably the course with the strangest reputation. It shows up early, it doesn't look like the calculus you were warned about, and it asks you to do something most math classes never did: write proofs. A lot of students treat it as a hurdle to clear before the "real" CS courses start. That's a mistake, because discrete math *is* the real CS course. It's the math of things you can count: bits, integers, keys, files, network hops, states in a parser, steps in an algorithm.

Calculus is the math of smooth change: rates, areas, motion. Computers don't do smooth. They do on and off, this state or the next one, step 1 then step 2. Every time you reason about whether a loop terminates, why a hash table works, how many passwords an attacker has to try, or why your floating-point total is off by a penny, you're doing discrete math, whether or not anyone calls it that.

You don't need to become a mathematician to use it. You need to be **Pro Enough**: able to read the notation without flinching, set a problem up, work the standard cases by hand, check the answer with a few lines of Python, and know when a result is nonsense. You should be able to read a proof in a paper or a textbook and follow it, and write a short one yourself when a code review or an interview asks "but how do you know that's always true?" Everything past that (advanced combinatorics, research-level graph theory, formal verification) you can pick up when a project needs it.

Here's the layout. **Part 1** gives you the language: logic, quantifiers, sets, functions and relations. **Part 2** is about proof (how to read one, how to write one, and the five techniques that cover nearly everything) plus how computers actually store numbers. **Part 3** is number theory, counting and probability, the toolkit behind cryptography and hashing. **Part 4** is the running project: you'll **build a toy RSA from scratch** in Python, with key generation, encryption, signatures and a brute-force attack on tiny keys, then reason about why real key sizes are safe. **Part 5** covers recursion, algorithm analysis and graphs, with a second, shorter thread about routing across a campus map and scheduling a tournament. **Part 6** looks at finite automata, regular expressions and the limits of computation, and ends with a "My answer is wrong, now what?" playbook. The appendices are a cheat sheet, a glossary, where to learn more, and answers to every exercise.

The only prerequisite is high-school algebra. If you've written a little Python, even better; if not, the code is short and explained as it goes.

*Last updated: December 2026. The math here doesn't go out of date, but cryptographic guidance does: recommended key sizes, the post-quantum transition schedule, and library APIs change, so check current standards (NIST and your library's docs) before relying on anything about real-world security.*

---

## Part 1: Foundations: Speaking the Language

### 1. Why Discrete Math? (And the 90-Second History Lesson)

"Discrete" means made of separate, countable pieces, as opposed to "continuous." The integers are discrete: there's nothing between 3 and 4. The real numbers are continuous: between any two of them sit infinitely many more. A staircase is discrete; a ramp is continuous. Computers are staircase machines all the way down. A 64-bit register holds one of exactly $2^{64}$ values, a program is in one of finitely many states at each step, and a network is a finite set of machines with links between them.

That makes discrete math the native language of computing. Here's what it buys you in practice:

- **Correctness.** Logic and proof let you say "this function always returns a sorted list" and *know* it, instead of hoping your tests caught every case.
- **Performance.** Recurrences and asymptotic notation tell you whether your code will handle a million users or fall over at ten thousand.
- **Security.** Modern public-key cryptography is number theory. Password strength is counting. Hash collisions are probability.
- **Data structures.** Trees, graphs, sets, relations and orderings are the shapes your data takes. Databases are relations. Git history is a directed acyclic graph. Package managers solve dependency graphs.
- **Hardware.** Boolean algebra *is* the design language of digital circuits.

#### The 90-Second Origin Story

1. **1736, Königsberg:** Leonhard Euler showed that nobody could walk across each of the city's seven bridges exactly once, and in doing so invented graph theory. He threw away the map and kept only *what connects to what*. That move, abstracting to the structure that matters, is the heart of discrete math.
2. **1847–1854, England:** George Boole wrote logic as algebra: true and false as values, AND and OR as operations. For decades it was a philosophical curiosity.
3. **1936, Cambridge:** Alan Turing defined a simple abstract machine and proved that some problems can't be solved by *any* algorithm. Computer science got its foundations before it got its computers.
4. **1937, MIT:** Claude Shannon's master's thesis showed that Boole's algebra describes relay switching circuits exactly. Boolean algebra became circuit design, and it still is.
5. **1976–1977:** Whitfield Diffie and Martin Hellman published the idea of public-key cryptography, and Ron Rivest, Adi Shamir and Leonard Adleman found a practical scheme built on prime numbers: RSA. (A British government cryptographer, Clifford Cocks, had found the same idea in 1973, but it stayed classified until 1997.) Number theory, long admired as the "purest" and most useless branch of math, suddenly protected the world's secrets.

Today all of this ships in your pocket. Your phone checks digital signatures on every app update, routes packets with shortest-path algorithms, and compiles regular expressions into finite automata. Let's learn how it works.

> **Try It Yourself (3 mins):** Draw Euler's problem. Make four dots (two river banks, two islands) and seven lines for the bridges: bank A connects to island C twice, bank B connects to island C twice, A–D, B–D and C–D once each. Count how many lines touch each dot. Hold onto those numbers; Section 32 explains why they doom the walk.

---

### 2. Your Toolkit: Python, a Notebook, and a Pencil

Discrete math is a pencil-and-paper subject that gets dramatically better with a computer next to you. The pencil is for understanding; the computer is for checking, exploring, and catching your own mistakes. You'll use both in every section.

#### Setting Up Python

You need Python 3.10 or newer. If you have a terminal (the Pro Enough Guide to Linux covers terminals from zero), the fastest route is `uv`, a modern Python tool that installs Python and packages in seconds:

```bash
# macOS / Linux: install uv (see docs.astral.sh/uv for Windows)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Run a one-off script with the libraries this guide uses
uv run --with sympy --with numpy --with matplotlib python my_script.py

# Or start a Jupyter notebook with them available
uv run --with jupyter --with sympy --with numpy --with matplotlib jupyter lab
```

Most of this guide's code uses only Python's standard library: integers, `itertools`, `math`, `fractions` and `collections`. Python is a great fit for discrete math for one big reason: **its integers never overflow**. They grow as large as memory allows, so `2**4096` just works. That matters enormously in Part 4, where you'll compute with numbers hundreds of digits long. In C or Rust you'd need a bignum library for that.

Where a library helps, we'll use **SymPy** (symbolic math: factoring, primality, solving recurrences) and occasionally **NumPy** and **matplotlib** for plots.

```python
import sympy
print(sympy.factorint(2**32 + 1))   # Euler's famous factorization
print(sympy.isprime(2**61 - 1))     # a Mersenne prime
```

```text
{641: 1, 6700417: 1}
True
```

Keep a pencil handy (you can't learn proofs by reading them), and use Desmos or GeoGebra for quick plots and Wolfram Alpha for checking a sum or a factorization.

> [!TIP]
> **The two-column habit.** When you work a problem, write your hand solution on the left and a computer check on the right. If they disagree, you've found either a bug in your reasoning or a bug in your code, and both are worth finding. Section 35 turns this habit into a full debugging playbook.

> **Try It Yourself (5 mins):** Install `uv`, then run `uv run --with sympy python -c "import sympy; print(sympy.primerange(1, 50))"`. Hmm, that prints a generator object, not the primes. Fix it by wrapping the call in `list(...)`. Then compute `2**100` and count its digits with `len(str(2**100))`.

---

### 3. Propositional Logic and Truth Tables

Every `if` statement you've ever written is propositional logic. So is every SQL `WHERE` clause and every circuit on a chip. Getting fluent here pays off immediately, mostly by stopping you from writing conditions that don't mean what you think they mean.

#### Propositions and Connectives

A **proposition** is a statement that is either true or false: "7 is prime" (true), "the file exists" (depends, but it's one or the other). We name them with letters $p, q, r$ and combine them with **connectives**:

| Name | Symbol | Python | Read as | True when |
| :--- | :--- | :--- | :--- | :--- |
| Negation | $\neg p$ | `not p` | "not p" | p is false |
| Conjunction | $p \land q$ | `p and q` | "p and q" | both are true |
| Disjunction | $p \lor q$ | `p or q` | "p or q" | at least one is true |
| Exclusive or | $p \oplus q$ | `p != q` | "p xor q" | exactly one is true |
| Implication | $p \to q$ | `(not p) or q` | "if p then q" | not (p true and q false) |
| Biconditional | $p \leftrightarrow q$ | `p == q` | "p if and only if q" | both match |

Note that "or" in math is **inclusive**: $p \lor q$ is true when both are true. English is sloppy about this ("soup or salad?"), math isn't.

#### Truth Tables

A **truth table** lists every combination of inputs and the resulting output. With $n$ variables there are $2^n$ rows. Here's the one that confuses everyone:

| $p$ | $q$ | $p \to q$ |
| :---: | :---: | :---: |
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

Why is "if p then q" *true* when p is false? Think of it as a promise. "If it rains, I'll bring an umbrella." The only way to break that promise is for it to rain and for me to show up without an umbrella. On a sunny day, whatever I do, I haven't lied. An implication with a false hypothesis is called **vacuously true**, and you'll see it in proofs and in code: `all([])` is `True` in Python for exactly this reason. Every element of an empty list satisfies any condition, because there's no element to break it.

Python makes truth tables trivial:

```python
from itertools import product

def implies(p, q):
    return (not p) or q

print("p     q     p->q  q->p  ~q->~p")
for p, q in product([True, False], repeat=2):
    print(f"{p!s:5} {q!s:5} {implies(p, q)!s:5} {implies(q, p)!s:5} "
          f"{implies(not q, not p)!s:5}")
```

```text
p     q     p->q  q->p  ~q->~p
True  True  True  True  True 
True  False False True  False
False True  True  False True 
False False True  True  True 
```

Look at the columns. $p \to q$ and $\neg q \to \neg p$ match on every row: they are **logically equivalent**, written $p \to q \equiv \neg q \to \neg p$. The second form is the **contrapositive**, and Section 9 turns it into a proof technique. But $q \to p$ (the **converse**) does *not* match. "If it's a dog, it has four legs" is true; "if it has four legs, it's a dog" is not. Confusing an implication with its converse is the single most common logic error in arguments, proofs and code reviews.

#### The Laws You'll Actually Use

Two equivalences come up constantly, especially when simplifying `if` conditions. **De Morgan's laws**:

$$
\neg(p \land q) \equiv \neg p \lor \neg q
\qquad
\neg(p \lor q) \equiv \neg p \land \neg q
$$

In words: to negate an AND, flip each piece and change AND to OR (and vice versa). So `not (logged_in and is_admin)` is `(not logged_in) or (not is_admin)`. And the implication rewrite you saw in the Python column: $p \to q \equiv \neg p \lor q$.

A formula that's true on every row is a **tautology** ($p \lor \neg p$); one that's false on every row is a **contradiction** ($p \land \neg p$). Checking whether *some* row makes a formula true is the famous **SAT** problem, which reappears in Section 34 as the poster child for hard problems.

#### Worked Example: Simplifying a Condition

You find this in a code review:

```python
if not (user.banned or not user.verified):
    allow_post()
```

Apply De Morgan: $\neg(b \lor \neg v) \equiv \neg b \land \neg\neg v \equiv \neg b \land v$. So the condition is just `not user.banned and user.verified`. Same behavior, half the mental load. To be sure, check all four rows:

```python
from itertools import product
for b, v in product([True, False], repeat=2):
    assert (not (b or not v)) == ((not b) and v)
print("equivalent on all 4 rows")
```

> **Try It Yourself (5 mins):** (a) By hand, build the truth table for $(p \to q) \land (q \to p)$ and show it equals $p \leftrightarrow q$. (b) Write the negation of "the server is up and the disk is not full" in plain English using De Morgan. (c) In Python, check that $p \to (q \to r)$ and $(p \land q) \to r$ agree on all 8 rows.

---

### 4. Predicates and Quantifiers

Propositional logic can say "7 is prime," but it can't say "every prime bigger than 2 is odd." For that you need variables and the words "every" and "some." This is the language every theorem, every database query and every formal spec is written in.

#### Predicates

A **predicate** is a statement with a variable in it: $P(x)$ = "$x$ is even." It isn't true or false until you plug something in: $P(4)$ is true, $P(7)$ is false. In code, a predicate is just a function that returns a `bool`.

#### The Two Quantifiers

- **Universal:** $\forall x\, P(x)$, "for all $x$, $P(x)$." Python: `all(P(x) for x in domain)`.
- **Existential:** $\exists x\, P(x)$, "there exists an $x$ with $P(x)$." Python: `any(P(x) for x in domain)`.

The **domain** (what $x$ ranges over) matters. "$\exists x\,(x^2 = 2)$" is false over the integers and true over the reals. Always say what the domain is. When it's not obvious, write it in: $\forall n \in \mathbb{Z}$.

Some standard domain names you'll see everywhere:

| Symbol | Name | Contents |
| :--- | :--- | :--- |
| $\mathbb{N}$ | natural numbers | $0, 1, 2, \dots$ (some books start at 1; check) |
| $\mathbb{Z}$ | integers | $\dots, -2, -1, 0, 1, 2, \dots$ |
| $\mathbb{Q}$ | rationals | fractions $a/b$ with $b \ne 0$ |
| $\mathbb{R}$ | reals | the whole number line |

#### Negating Quantifiers

Here's the rule that makes quantifiers useful in proofs:

$$
\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)
\qquad
\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)
$$

"Not every test passed" means "some test failed." "No user is an admin" means "every user is not an admin." This is De Morgan again, stretched across a whole domain. It's also why **one counterexample kills a universal claim**: to disprove "all primes are odd," you just exhibit 2.

#### Order Matters with Nested Quantifiers

Compare, over the integers:

- $\forall x\, \exists y\, (y > x)$: "for every number there's a bigger one." True.
- $\exists y\, \forall x\, (y > x)$: "there's one number bigger than every number." False.

Same symbols, different order, opposite meaning. A good way to read nested quantifiers is as a game. $\forall$ is your opponent picking a value to try to break the claim; $\exists$ is you responding. In the first, your opponent picks $x$ and you answer $y = x + 1$. In the second, you have to commit to $y$ first, and your opponent replies $x = y$. You lose.

This exact distinction matters in algorithm analysis (Section 27): "for every input size there's a constant" is very different from "there's one constant that works for every input size."

#### Worked Example: Checking a Claim on a Finite Domain

Claim: for every integer $n$ from 1 to 1000, $n^2 + n + 41$ is prime. (Euler noticed this polynomial produces a lot of primes.)

```python
from sympy import isprime
domain = range(1, 1001)
print(all(isprime(n*n + n + 41) for n in domain))
print(next(n for n in domain if not isprime(n*n + n + 41)))
```

```text
False
40
```

The first counterexample is $n = 40$: $40^2 + 40 + 41 = 1681 = 41^2$. The formula works for $n = 0$ through $39$ and then breaks. This is the cautionary tale of discrete math: **a pattern that holds for 40 cases is not a proof.** It's also a lesson in how to use the computer well: checking cases can *disprove* a universal claim instantly, but it can only *support* one.

> **Try It Yourself (5 mins):** (a) Write the negation of "every student has a laptop that runs Linux" with quantifiers, then in plain English. (b) Over the domain of positive integers, is $\forall n\,\exists m\,(m \cdot n = 1)$ true? What about over the positive rationals? (c) Use `any()` to find whether some integer from 1 to 100 satisfies $n^2 \equiv 2 \pmod 7$ (in Python, `n*n % 7 == 2`).

---

### 5. Sets

A set is a collection of distinct things with no order. That's it. And yet nearly everything in math, and an astonishing amount of computing, is built from sets: database tables are sets of rows, a type is a set of values, permissions are sets of capabilities.

#### Notation

- **Roster form:** $A = \{1, 2, 3\}$.
- **Set-builder form:** $E = \{ n \in \mathbb{Z} : n \text{ is even} \}$, "the set of integers $n$ such that $n$ is even." Python's set comprehension is the same idea: `{n for n in range(100) if n % 2 == 0}`.
- **Membership:** $2 \in A$, $5 \notin A$.
- **Subset:** $A \subseteq B$ means every element of $A$ is in $B$. Every set is a subset of itself, and the **empty set** $\varnothing$ is a subset of every set (vacuous truth again).
- **Cardinality:** $\lvert A \rvert$ is the number of elements. $\lvert \{1,2,3\} \rvert = 3$.

Two sets are equal when they have the same elements, regardless of order or repetition: $\{1, 2, 2, 3\} = \{3, 1, 2\}$.

#### Operations

| Operation | Math | Python | Meaning |
| :--- | :--- | :--- | :--- |
| Union | $A \cup B$ | `A \| B` | in A or B (or both) |
| Intersection | $A \cap B$ | `A & B` | in both |
| Difference | $A \setminus B$ | `A - B` | in A, not in B |
| Symmetric difference | $A \,\triangle\, B$ | `A ^ B` | in exactly one |
| Complement | $\overline{A}$ | `U - A` | not in A (relative to a universe U) |
| Subset test | $A \subseteq B$ | `A <= B` | every element of A is in B |

De Morgan shows up yet again: $\overline{A \cup B} = \overline{A} \cap \overline{B}$. Logic and sets are the same algebra wearing different clothes, which Section 11 makes precise.

#### Power Sets and Cartesian Products

The **power set** $\mathcal{P}(A)$ is the set of all subsets of $A$. If $\lvert A \rvert = n$, then $\lvert \mathcal{P}(A) \rvert = 2^n$, because each element is either in a subset or not: $n$ independent yes/no choices. This is why a set of 30 feature flags has over a billion possible configurations, and why "test every combination" stops being a plan very quickly.

The **Cartesian product** $A \times B$ is the set of all ordered pairs $(a, b)$ with $a \in A$ and $b \in B$, and $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$. A chessboard is $\{a, \dots, h\} \times \{1, \dots, 8\}$. A database join starts as a Cartesian product and then filters it.

```python
from itertools import chain, combinations, product

def power_set(s):
    s = list(s)
    return list(chain.from_iterable(combinations(s, r) for r in range(len(s) + 1)))

A = ["r", "w", "x"]
print(len(power_set(A)), power_set(A))
print(list(product("ab", [1, 2])))
```

```text
8 [(), ('r',), ('w',), ('x',), ('r', 'w'), ('r', 'x'), ('w', 'x'), ('r', 'w', 'x')]
[('a', 1), ('a', 2), ('b', 1), ('b', 2)]
```

(The subsets come out as tuples so the order is predictable; Python prints real sets in an order that can change between runs, since sets have no order.) Those eight subsets of $\{r, w, x\}$ are exactly the eight Unix permission digits 0–7, which is why `chmod 755` works the way it does.

> [!NOTE]
> **Russell's paradox, in one breath.** Can a set contain itself? Consider $R$ = "the set of all sets that don't contain themselves." Does $R$ contain $R$? If yes, then no; if no, then yes. Bertrand Russell found this in 1901, and it forced mathematicians to put careful rules on what counts as a set. You won't hit it in practice, but it's the ancestor of the self-reference trick behind the halting problem in Section 34.

> **Try It Yourself (5 mins):** Let $U = \{1, \dots, 10\}$, $A$ = evens, $B$ = multiples of 3. By hand, find $A \cup B$, $A \cap B$, $A \setminus B$ and $\overline{A \cup B}$. Check each with Python sets. Then verify $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$ (a preview of Section 18).

---

### 6. Functions

You write functions every day, but the math version is stricter and more useful than the programming one. It gives you precise words for questions like "can two users end up with the same short URL?" and "can I undo this encoding?"

#### The Definition

A **function** $f: A \to B$ assigns to *every* element of $A$ (the **domain**) *exactly one* element of $B$ (the **codomain**). The set of values actually hit is the **range** or **image**. A math function has no side effects and always gives the same output for the same input, which is what programmers call a *pure* function.

Three properties matter enormously:

- **Injective (one-to-one):** different inputs give different outputs. If $f(a) = f(b)$ then $a = b$. No collisions.
- **Surjective (onto):** every element of $B$ is hit by some input. Nothing in the codomain is left out.
- **Bijective:** both. A perfect pairing, and the only kind of function with an **inverse** $f^{-1}$ that undoes it.

| Function | Injective? | Surjective? | Why |
| :--- | :--- | :--- | :--- |
| $f(n) = 2n$ on $\mathbb{Z} \to \mathbb{Z}$ | yes | no | odd numbers are never hit |
| $f(n) = n \bmod 10$ on $\mathbb{Z} \to \{0..9\}$ | no | yes | 3 and 13 collide |
| $f(n) = n + 1$ on $\mathbb{Z} \to \mathbb{Z}$ | yes | yes | inverse is $n - 1$ |
| a hash, 1 MB files to 256-bit digests | no | (essentially) | far more files than digests |

That last row is the key insight about hashing. A hash function maps a gigantic domain into a fixed-size codomain, so it **cannot** be injective: collisions must exist (Section 18's pigeonhole principle makes this airtight). A good cryptographic hash just makes them impossible to *find* in practice. The Pro Enough Guide to Digital Currencies shows how blockchains lean on exactly that property.

Encryption, on the other hand, must be a bijection on its message space, or you couldn't decrypt. In Part 4, you'll prove that RSA encryption is a bijection, which is the whole reason it works.

#### Composition and Inverses

The **composition** $g \circ f$ means "do $f$, then $g$": $(g \circ f)(x) = g(f(x))$. Note the right-to-left reading order, a classic source of confusion. A Unix pipeline `f | g` is the same composition written left to right.

If $f$ is a bijection, then $f^{-1} \circ f$ is the identity: decode(encode(x)) = x. That one-line identity is the contract behind base64, compression, serialization and encryption, and it's what you should unit-test for any encoder you write.

#### Worked Example: Is It Injective?

Is $f(x) = (3x + 7) \bmod 26$ injective on $\{0, \dots, 25\}$? (This is the "affine cipher," a classroom ancestor of real cryptography.)

By hand: suppose $f(a) = f(b)$. Then $3a + 7 \equiv 3b + 7$, so $3(a - b) \equiv 0 \pmod{26}$. Since 3 and 26 share no factor, 26 must divide $a - b$, and with both in $0..25$ that forces $a = b$. Injective. And an injective function from a finite set to a set of the same size is automatically surjective, so it's a bijection.

```python
f = lambda x: (3*x + 7) % 26
g = lambda x: (2*x + 7) % 26
print(len({f(x) for x in range(26)}), len({g(x) for x in range(26)}))
```

```text
26 13
```

With multiplier 3, all 26 outputs are distinct. With multiplier 2 (which shares the factor 2 with 26), only 13 are, so half the letters collide and the cipher can't be decrypted. Section 16 explains exactly when a multiplier works: when it has an inverse mod 26.

> **Try It Yourself (5 mins):** (a) Is $f(x) = x^2$ injective on $\mathbb{Z}$? On $\mathbb{N}$? (b) How many functions are there from a 3-element set to a 2-element set? How many are injective? Surjective? (Count by hand, then check with `itertools.product`.) (c) Find the inverse of $f(x) = (3x + 7) \bmod 26$ by brute force: for each output $y$, which $x$ maps to it?

---

### 7. Relations, Equivalence Relations, and Partial Orders

A function is a special kind of relation. Relations are more general: "is friends with," "depends on," "is less than," "is in the same time zone as." Two kinds of relation, equivalence relations and partial orders, show up so often in computing that they deserve names you know by heart.

#### Relations

A **relation** $R$ on a set $A$ is just a set of ordered pairs from $A \times A$. We write $a \mathrel{R} b$ when $(a, b) \in R$. A relational database table is literally this (that's where the name comes from). Relations can have these properties:

| Property | Definition | Example that has it | Example that doesn't |
| :--- | :--- | :--- | :--- |
| Reflexive | $a \mathrel{R} a$ for all $a$ | $\le$, "same birthday as" | $<$ |
| Symmetric | $a \mathrel{R} b \Rightarrow b \mathrel{R} a$ | "is a sibling of" | "is a parent of" |
| Antisymmetric | $a \mathrel{R} b$ and $b \mathrel{R} a \Rightarrow a = b$ | $\le$, $\subseteq$ | "follows on social media" |
| Transitive | $a \mathrel{R} b$ and $b \mathrel{R} c \Rightarrow a \mathrel{R} c$ | $<$, "is an ancestor of" | "is a friend of" |

#### Equivalence Relations: "Same in the Way That Matters"

A relation that is reflexive, symmetric and transitive is an **equivalence relation**. It captures "these are the same for my purposes." Examples: two integers with the same remainder mod 12 (3 o'clock and 15:00), two files with the same content hash, two strings equal after lowercasing, two hostnames that resolve to the same IP.

The big theorem: an equivalence relation **partitions** the set into non-overlapping **equivalence classes**, and every element lands in exactly one class. Congruence mod 3 splits the integers into three classes: $[0] = \{\dots, -3, 0, 3, 6, \dots\}$, $[1]$ and $[2]$. Section 15's modular arithmetic is arithmetic on these classes.

Programmers use this constantly without the name. Deduplicating files by hash, grouping log lines by normalized message, or finding connected components in a network (Section 29) are all "compute the equivalence classes."

```python
from collections import defaultdict
words = ["Listen", "silent", "enlist", "google", "banana", "Tinsel", "gogole"]
classes = defaultdict(list)
for w in words:
    classes["".join(sorted(w.lower()))].append(w)   # "is an anagram of"
print(list(classes.values()))
```

```text
[['Listen', 'silent', 'enlist', 'Tinsel'], ['google', 'gogole'], ['banana']]
```

The key `"".join(sorted(w.lower()))` is a **canonical form**: a function that sends equivalent things to the same value. Finding a good canonical form is how you turn an equivalence relation into a dictionary lookup.

#### Partial Orders: "Comes Before"

A relation that is reflexive, antisymmetric and transitive is a **partial order**. It captures "comes before" or "is contained in" where some pairs just aren't comparable. Examples: $\subseteq$ on sets, "divides" on positive integers, "must be built before" on software packages, "happened before" on commits in Git.

"Partial" means not every pair has to be comparable. $\{1\}$ and $\{2\}$ are both subsets of $\{1, 2\}$, but neither is a subset of the other. If every pair *is* comparable (like $\le$ on numbers), it's a **total order**.

Partial orders are drawn as **Hasse diagrams**: an upward line from $a$ to $b$ when $a$ comes directly before $b$, with the obvious transitive and reflexive lines left out. Here are the divisors of 12 under "divides":

```mermaid
flowchart BT
    n1["1"] --> n2["2"]
    n1 --> n3["3"]
    n2 --> n4["4"]
    n2 --> n6["6"]
    n3 --> n6
    n4 --> n12["12"]
    n6 --> n12
```

*Figure 1. Hasse diagram of the divisors of 12. An arrow from a to b means a divides b with nothing in between. 4 and 6 are incomparable: neither divides the other.*

The most practical fact about partial orders: any finite partial order can be flattened into a total order that respects it, called a **topological sort**. That's how `make`, package managers, spreadsheets and build systems decide what order to do things in. Python ships one:

```python
from graphlib import TopologicalSorter
deps = {"app": {"lib", "config"}, "lib": {"utils"}, "config": set(), "utils": set()}
print(list(TopologicalSorter(deps).static_order()))
```

```text
['config', 'utils', 'lib', 'app']
```

(Ties may come out in a different order on your machine; any order that respects the arrows is valid.) If the dependencies contain a cycle, no valid order exists and `TopologicalSorter` raises `CycleError`: a cyclic "comes before" relation isn't antisymmetric, so it isn't a partial order at all.

> **Try It Yourself (6 mins):** (a) Is "has the same length as" on strings an equivalence relation? What are its classes? (b) Is "divides" on *all* integers (including negatives) a partial order? Hint: check antisymmetry with 3 and $-3$. (c) Draw the Hasse diagram for the subsets of $\{a, b, c\}$ under $\subseteq$. It's a cube. (d) Add `"utils": {"app"}` to the `deps` dictionary above and see what Python says.

---

## Part 2: Proofs, Bits and Boolean Algebra

### 8. How to Read and Write a Proof

This is the section most students dread, so let's be honest up front. Proofs are hard at first because nobody teaches the *process*, only the finished product. A textbook proof is like a magic trick shown from the audience: polished, short, and hiding all the dead ends. Real proof-writing is messy, iterative, and a lot like debugging. You can get good at it, and it pays off in every technical argument you'll ever have.

#### What a Proof Actually Is

A **proof** is an argument that a statement follows from definitions, previously proven facts and logic, with every step justified. That's all. It isn't a ritual, and it doesn't need fancy symbols. A clear paragraph of English that a skeptical classmate can't poke a hole in *is* a proof.

Why bother when you could test? Because tests check the cases you thought of, and proofs check all of them. Section 4's $n^2 + n + 41$ passed 40 tests and then failed. In code review terms: a test says "it worked on these inputs," a proof says "it works, and here's why." Engineers use proof-style reasoning every time they argue a loop terminates, a lock can't deadlock, or a refactor doesn't change behavior.

#### How to Read One

1. **Find the claim's shape.** Is it "for all," "there exists," "if… then," or "if and only if"? That tells you what the proof must do. An "if and only if" needs two directions.
2. **Read the first and last lines first.** The first says what's assumed, the last should be the claim. Then fill in the middle.
3. **Read with a pencil.** At every "clearly" or "it follows that," stop and check it with a small example. Textbook authors skip steps; your job is to put them back.
4. **Try it on a specific case.** Plug in $n = 5$ and walk through. Abstract arguments become obvious when you watch one instance.
5. **Ask where each hypothesis was used.** If a hypothesis is never used, either the theorem is more general than stated or you've misread the proof.

#### How to Write One

1. **Write down the definitions.** Most beginner proofs fail before they start because the writer never wrote down what "even" or "divides" literally means. "$n$ is even" means "there's an integer $k$ with $n = 2k$." Once you write that, half the proof writes itself.
2. **Play with small cases** until you believe it and see *why*.
3. **Choose a technique** (the flowchart below).
4. **Write it for a smart, skeptical classmate.** Full sentences. Say what you're assuming and what you're proving.
5. **Reread it as an enemy.** Hunt for the step you hand-waved.

```mermaid
flowchart TD
    A["What does the claim look like?"] --> B{"For all n from some start?"}
    B -->|"yes, and case n builds on smaller cases"| C["Induction (Section 10)"]
    B -->|no| D{"If P then Q?"}
    D -->|"P gives you something concrete to work with"| E["Direct proof"]
    D -->|"not Q is easier to use than P"| F["Contrapositive (Section 9)"]
    D -->|"claim is a negative: no X, not rational, infinitely many"| G["Contradiction (Section 9)"]
    A --> H{"There exists?"}
    H --> I["Construct an example"]
    A --> J{"Claim is false?"}
    J --> K["One counterexample"]
```

*Figure 2. Choosing a proof technique. These are starting points, not rules; if one stalls, try another.*

#### Direct Proof

A **direct proof** of "if $P$ then $Q$" assumes $P$ and walks forward until it reaches $Q$.

**Claim.** The sum of two odd integers is even.

**Proof.** Let $a$ and $b$ be odd. By definition of odd, there are integers $j$ and $k$ with $a = 2j + 1$ and $b = 2k + 1$. Then

$$
a + b = 2j + 1 + 2k + 1 = 2(j + k + 1).
$$

Since $j + k + 1$ is an integer, $a + b$ is twice an integer, so it is even. $\blacksquare$

The $\blacksquare$ (or "QED") marks the end. Notice what made it work: we wrote down the definitions, did algebra, and then *matched the result to the definition of the conclusion*. That three-step rhythm (unpack the definitions, compute, repack into the conclusion's definition) solves a surprising fraction of textbook exercises.

**Claim.** If $a \mid b$ and $b \mid c$, then $a \mid c$. (Read $a \mid b$ as "$a$ divides $b$": $b = ak$ for some integer $k$.)

**Proof.** Since $a \mid b$, write $b = ak$. Since $b \mid c$, write $c = bm$. Substitute: $c = (ak)m = a(km)$, and $km$ is an integer, so $a \mid c$. $\blacksquare$

That's transitivity of "divides," which Section 7 claimed without proof. Now you've earned it.

#### Honest Advice

- **Being stuck is normal.** Professional mathematicians spend most of their time stuck. Being stuck for twenty minutes means you're working, not failing.
- **"Proof by example" isn't.** Showing that a claim works for 3, 5 and 7 proves nothing about "all." But *one* example disproves a "for all."
- **Don't start from the conclusion and work backwards on the page.** Working backwards on scratch paper is a great way to *find* a proof; just write the final version forwards, so each line follows from the previous ones.

> **Try It Yourself (8 mins):** Prove directly: (a) the product of two odd integers is odd; (b) if $a \mid b$ and $a \mid c$, then $a \mid (b + c)$; (c) for any integer $n$, $n^2 + n$ is even (hint: $n^2 + n = n(n + 1)$, and consider whether $n$ is even or odd; that's a **proof by cases**). Then spot-check (c) in Python with `all((n*n + n) % 2 == 0 for n in range(-1000, 1000))`, and remind yourself why that check isn't the proof.

---

### 9. Contrapositive and Contradiction

Some statements resist a direct attack. The two indirect techniques in this section are the next tools to reach for, and between them and Section 8 you can prove most of what a CS course will ask.

#### Proof by Contrapositive

Section 3 showed that $P \to Q$ is logically equivalent to $\neg Q \to \neg P$. So to prove "if $P$ then $Q$," you may instead assume $Q$ is false and show $P$ is false. Use this when "not $Q$" hands you something concrete to work with and $P$ doesn't.

**Claim.** For any integer $n$, if $n^2$ is even, then $n$ is even.

A direct attempt gets stuck: "$n^2 = 2k$, so $n = \sqrt{2k}$…" and now what? Flip it.

**Proof (by contrapositive).** We prove: if $n$ is odd, then $n^2$ is odd. Let $n = 2k + 1$. Then

$$
n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,
$$

which is odd. So whenever $n$ is odd, $n^2$ is odd; equivalently, whenever $n^2$ is even, $n$ is even. $\blacksquare$

#### Proof by Contradiction

To prove $Q$, assume $\neg Q$ and derive something impossible, like $1 = 0$, or a statement and its negation both true. Since the logic was valid, the assumption must have been false, so $Q$ holds. Use this for "negative" claims: something is *not* rational, there are *no* solutions, there are *infinitely many* of something.

**Claim.** $\sqrt{2}$ is irrational.

**Proof.** Suppose, for contradiction, that $\sqrt 2$ is rational. Then $\sqrt 2 = a/b$ for integers $a, b$ with $b \ne 0$, and we may assume the fraction is in lowest terms, so $a$ and $b$ share no common factor. Squaring, $2 = a^2 / b^2$, so $a^2 = 2b^2$. That makes $a^2$ even, so by the contrapositive proof above, $a$ is even: $a = 2c$. Substituting, $4c^2 = 2b^2$, so $b^2 = 2c^2$, meaning $b^2$ is even and therefore $b$ is even. But now $a$ and $b$ are both even, sharing the factor 2, which contradicts "lowest terms." So $\sqrt 2$ is not rational. $\blacksquare$

Notice how the proof reused the earlier result. Mathematics is built like software: small, tested lemmas that you import into bigger proofs.

There's a computing connection here too. No float can be exactly $\sqrt 2$, because floats are rationals with power-of-two denominators (Section 13), and $\sqrt 2$ isn't a rational at all:

```python
import math
from fractions import Fraction
r = math.sqrt(2)
print(Fraction(r))           # the exact rational value the float stores
print(r * r == 2, r * r)
```

```text
6369051672525773/4503599627370496
False 2.0000000000000004
```

#### Contrapositive vs. Contradiction

They feel similar, and every contrapositive proof can be dressed up as a contradiction ("assume $P$ and $\neg Q$…"). Prefer the contrapositive when it fits: it's cleaner, and its intermediate steps are true statements you can reuse. A contradiction proof's middle is full of statements about an impossible object, which makes errors harder to spot. Save contradiction for when you need it.

#### Other Patterns Worth Knowing

- **Proof by cases:** split into exhaustive cases (even/odd, positive/zero/negative) and prove each. Like a `match` statement, it must cover every case.
- **Existence proofs:** to show "there exists," just build one. "There's a prime greater than 100": 101, check it, done.
- **"If and only if":** prove both directions separately, $P \to Q$ and $Q \to P$.
- **Disproof by counterexample:** to kill "for all," exhibit one failure. Python search is excellent at finding these.

> [!CAUTION]
> **The converse trap, again.** Having proved "if $n$ is odd then $n^2$ is odd," you have *not* proved "if $n^2$ is odd then $n$ is odd" (though that one happens to be true, by the contrapositive of a different statement). Write down exactly which direction you proved.

> **Try It Yourself (8 mins):** (a) Prove by contrapositive: if $3n + 2$ is odd, then $n$ is odd. (b) Prove by contradiction that there is no largest even integer. (c) Prove that $\sqrt 3$ is irrational, adapting the $\sqrt 2$ proof. Where does the adaptation need care? (Hint: you need "if $3 \mid n^2$ then $3 \mid n$," which needs a case split on $n \bmod 3$.)

---

### 10. Induction and Strong Induction

Induction is *the* proof technique of computer science, because it matches how programs work: loops repeat a step, recursion reduces to smaller cases, and data structures are built one piece at a time. If you understand induction, you understand why loops and recursive functions are correct.

#### The Domino Picture

You want to prove a statement $P(n)$ for every integer $n \ge n_0$. Imagine an infinite row of dominoes. You need two things:

1. **Base case:** the first domino falls. Prove $P(n_0)$.
2. **Inductive step:** each domino knocks over the next. Prove that *if* $P(k)$ is true (the **inductive hypothesis**) *then* $P(k+1)$ is true, for every $k \ge n_0$.

Then all the dominoes fall: $P(n_0)$, so $P(n_0 + 1)$, so $P(n_0 + 2)$, and so on forever. The inductive step is a conditional; you're not assuming what you want to prove, you're proving that truth propagates.

#### Worked Example: The Gauss Sum

**Claim.** For every $n \ge 1$,

$$
1 + 2 + \cdots + n = \frac{n(n+1)}{2}.
$$

**Proof.** *Base case* ($n = 1$): the left side is 1, the right side is $1 \cdot 2 / 2 = 1$. True.

*Inductive step:* assume the formula holds for some $k \ge 1$, that is, $1 + \cdots + k = k(k+1)/2$. Then

$$
\begin{aligned}
1 + \cdots + k + (k+1) &= \frac{k(k+1)}{2} + (k+1) \\
&= \frac{k(k+1) + 2(k+1)}{2} \\
&= \frac{(k+1)(k+2)}{2},
\end{aligned}
$$

which is exactly the formula with $n = k + 1$. By induction it holds for all $n \ge 1$. $\blacksquare$

The move in the first line, *find the previous case inside the current one and replace it using the hypothesis*, is the heart of nearly every induction proof. Look for $P(k)$ hiding inside $P(k+1)$.

This formula is why a nested loop `for i in range(n): for j in range(i): ...` runs about $n^2/2$ times. You'll use it constantly in Section 27.

#### Strong Induction

Sometimes case $k + 1$ depends not on case $k$ but on some smaller case, or several. **Strong induction** lets you assume $P$ holds for *all* values from $n_0$ up to $k$, then prove $P(k+1)$. It's equally valid (the dominoes all fell, so you may lean on any of them).

**Claim.** Every integer $n \ge 2$ is a product of one or more primes.

**Proof (strong induction).** *Base case:* 2 is prime, so it's a product of one prime. *Inductive step:* assume every integer from 2 to $k$ is a product of primes, and consider $k + 1$. If $k + 1$ is prime, done. Otherwise $k + 1 = ab$ with $2 \le a, b \le k$. By the hypothesis, $a$ and $b$ are each products of primes, so their product is too. $\blacksquare$

Ordinary induction couldn't do this, because knowing about $k$ tells you nothing about $k+1 = ab$; you need $a$ and $b$, which could be anywhere below.

Strong induction is also how you prove recursive algorithms correct. Merge sort sorts a list of length $n$ by sorting two halves (smaller cases, assumed correct by the inductive hypothesis) and merging. Proving "merge sort is correct" is strong induction on $n$, with the base case being lists of length 0 or 1.

#### Loop Invariants: Induction in Disguise

When you reason about a loop, you use induction whether you notice or not. A **loop invariant** is a statement that's true before the loop starts (base case) and stays true after each iteration (inductive step). When the loop ends, the invariant plus the exit condition gives you the result.

```python
def total(xs):
    s = 0
    for i in range(len(xs)):
        # invariant: s == sum(xs[:i])
        assert s == sum(xs[:i])
        s += xs[i]
    # loop ended with i == len(xs) - 1 done, so s == sum(xs)
    return s

print(total([3, 1, 4, 1, 5]))
```

```text
14
```

Writing invariants as `assert`s is a great habit while debugging. If an assertion fires, you know exactly which "domino" failed.

#### The Classic Bogus Proof

"All horses are the same color." Base case: one horse is the same color as itself. Step: given $k + 1$ horses, remove one; the remaining $k$ are the same color by hypothesis. Put it back and remove a different one; those $k$ are also the same color. The groups overlap, so all $k + 1$ match.

The bug: the step from $k = 1$ to $k + 1 = 2$ fails, because two groups of one horse don't overlap. The inductive step must work for *every* $k \ge n_0$, including the smallest. When an induction proof seems too good, test the step at the first transition.

> **Try It Yourself (10 mins):** Prove by induction: (a) $1 + 3 + 5 + \cdots + (2n - 1) = n^2$; (b) $2^n > n$ for all $n \ge 1$; (c) $1 + 2 + 4 + \cdots + 2^{n} = 2^{n+1} - 1$ (this is why an $n$-bit number's maximum is $2^n - 1$). (d) By strong induction: every amount of postage $\ge 12$ cents can be made from 4- and 5-cent stamps. (Hint: use four base cases, 12 to 15, then add a 4-cent stamp to the case $k - 3$.) Check (d) in Python for amounts up to 200.

---

### 11. Boolean Algebra and Logic Gates

Section 3's logic and Section 5's sets share the same algebra. That algebra, named for George Boole, is also exactly how digital circuits are designed. Learn it once and you can simplify `if` conditions, read a circuit diagram, and understand how a CPU adds two numbers.

#### The Algebra

Boolean algebra works on two values, 0 (false) and 1 (true), with three basic operations: AND (written $xy$ or $x \cdot y$), OR ($x + y$), and NOT ($\overline{x}$ or $x'$). The notation borrows from ordinary arithmetic, but beware: $1 + 1 = 1$ here, because "true OR true" is true.

| Law | AND form | OR form |
| :--- | :--- | :--- |
| Identity | $x \cdot 1 = x$ | $x + 0 = x$ |
| Domination | $x \cdot 0 = 0$ | $x + 1 = 1$ |
| Idempotent | $x \cdot x = x$ | $x + x = x$ |
| Complement | $x \cdot \overline{x} = 0$ | $x + \overline{x} = 1$ |
| Absorption | $x(x + y) = x$ | $x + xy = x$ |
| Distributive | $x(y + z) = xy + xz$ | $x + yz = (x + y)(x + z)$ |
| De Morgan | $\overline{xy} = \overline{x} + \overline{y}$ | $\overline{x + y} = \overline{x}\,\overline{y}$ |

The second distributive law looks wrong because ordinary arithmetic doesn't have it, but check it with a truth table and it holds. Every law in this table can be verified by checking 2, 4 or 8 rows, which is a nice feature of a two-valued world: proofs by exhaustion are short.

#### Gates

Hardware implements these operations as **logic gates**, tiny transistor circuits:

| Gate | Output is 1 when | Python on 0/1 ints | C/Rust bitwise |
| :--- | :--- | :--- | :--- |
| AND | both inputs 1 | `a & b` | `a & b` |
| OR | at least one input 1 | `a \| b` | `a \| b` |
| NOT | input is 0 | `1 - a` (or `a ^ 1`) | `~a` (C) / `!a` (Rust; logical in C) |
| XOR | inputs differ | `a ^ b` | `a ^ b` |
| NAND | not both 1 | `1 - (a & b)` | `~(a & b)` (C) / `!(a & b)` (Rust) |
| NOR | both 0 | `1 - (a \| b)` | `~(a \| b)` (C) / `!(a \| b)` (Rust) |

A remarkable fact: **NAND alone is universal**. You can build NOT ($\overline{x} = \text{NAND}(x, x)$), then AND (NAND followed by NOT), then OR (by De Morgan, $x + y = \text{NAND}(\overline{x}, \overline{y})$), and therefore every Boolean function from just NAND gates. Real chip libraries lean heavily on NAND and NOR for this reason, and the popular "Nand to Tetris" course builds a whole computer from that single gate.

#### From Truth Table to Circuit: The Half Adder

How does a CPU add? Start with adding two single bits $a$ and $b$. The result needs two output bits, a **sum** $s$ and a **carry** $c$:

| $a$ | $b$ | carry $c$ | sum $s$ |
| :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

Read the columns: $s$ is 1 when the inputs differ, so $s = a \oplus b$ (XOR). $c$ is 1 only when both are 1, so $c = ab$ (AND). That's a **half adder**: one XOR gate and one AND gate.

A **full adder** also takes a carry-in $c_\text{in}$ from the column to its right:

$$
\begin{aligned}
s &= a \oplus b \oplus c_\text{in} \\
c_\text{out} &= ab + c_\text{in}(a \oplus b)
\end{aligned}
$$

Chain $n$ full adders, each passing its carry left, and you have an $n$-bit **ripple-carry adder**: exactly grade-school column addition, in binary.

```mermaid
flowchart LR
    A0["a0, b0"] --> FA0["full adder 0"]
    C0["carry-in 0"] --> FA0
    FA0 -->|"s0"| S["sum bits"]
    FA0 -->|"carry"| FA1["full adder 1"]
    A1["a1, b1"] --> FA1
    FA1 -->|"s1"| S
    FA1 -->|"carry"| FA2["full adder 2"]
    A2["a2, b2"] --> FA2
    FA2 -->|"s2"| S
    FA2 -->|"carry-out"| OV["overflow / carry flag"]
```

*Figure 3. A 3-bit ripple-carry adder. Each full adder is a handful of gates; the carry ripples from the low bit to the high bit.*

Here it is in Python, built only from gate functions:

```python
def AND(a, b): return a & b
def OR(a, b):  return a | b
def XOR(a, b): return a ^ b

def full_adder(a, b, cin):
    s1 = XOR(a, b)
    return XOR(s1, cin), OR(AND(a, b), AND(cin, s1))   # (sum, carry)

def add_bits(x, y, width=8):
    carry, result = 0, 0
    for i in range(width):                 # low bit first, like column addition
        s, carry = full_adder((x >> i) & 1, (y >> i) & 1, carry)
        result |= s << i
    return result, carry

print(add_bits(100, 27))     # 127, no carry out
print(add_bits(200, 100))    # 300 doesn't fit in 8 bits
```

```text
(127, 0)
(44, 1)
```

$200 + 100 = 300 = 256 + 44$: the 8-bit result is 44 and the carry-out flags the overflow. Your CPU does the same thing (with faster carry-lookahead tricks) and sets a carry flag you can see in assembly. The Pro Enough Guide to Reverse Engineering shows those flags in a debugger.

Fewer gates means a smaller, faster chip, so designers simplify expressions: $xy + x\overline{y} = x(y + \overline{y}) = x$, two ANDs, an OR and a NOT collapse to a wire. By hand people use the algebra or a grid called a **Karnaugh map**; synthesis tools (and `sympy.logic.simplify_logic`) do it automatically.

> **Try It Yourself (8 mins):** (a) Prove absorption $x + xy = x$ from the other laws. (b) Build XOR from four NAND gates (look it up only after you've tried) and check all four rows in Python. (c) Use `add_bits` to compute $255 + 1$ in 8 bits. What's the result and the carry? (d) Write the truth table for a 3-input "majority" function (output 1 when at least two inputs are 1) and simplify it with SymPy. That function is the full adder's carry-out.

---

### 12. Binary, Hex, and Two's Complement

Every value in your computer is a pattern of bits. How those bits map to numbers explains a whole category of bugs: integers that suddenly turn negative, file sizes that read wrong, colors in hex, network masks, and permission bits. The C and Rust guides in this series assume you know this section; here's where you learn it properly.

#### Positional Notation

The decimal number 4096 means $4 \cdot 10^3 + 0 \cdot 10^2 + 9 \cdot 10^1 + 6 \cdot 10^0$. Binary is the same idea with base 2 and digits 0 and 1:

$$
1011_2 = 1 \cdot 2^3 + 0 \cdot 2^2 + 1 \cdot 2^1 + 1 \cdot 2^0 = 11.
$$

With $n$ bits you can write $2^n$ different patterns, so unsigned values from 0 to $2^n - 1$ (the sum you proved in Section 10's exercise). A byte (8 bits) holds 0–255.

**Hexadecimal** (base 16, digits 0–9 then a–f) is shorthand for binary: each hex digit is exactly four bits (a **nibble**). That's why programmers use it. `0xFF` is `1111 1111`, and the color `#2563eb` is three bytes: red `0x25`, green `0x63`, blue `0xeb`.

To convert by hand, repeatedly divide by 2 and read the remainders bottom up: 13 → remainders 1, 0, 1, 1, so $13 = 1101_2$. Python does it for you:

```python
print(bin(13), hex(255), oct(8), int("1101", 2), int("ff", 16), f"{2026:016b}")
```

```text
0b1101 0xff 0o10 13 255 0000011111101010
```

#### Bitwise Operations and Masks

Bitwise operators apply a gate from Section 11 to every bit position at once. They're how you pack flags, extract fields, and do fast arithmetic:

| Job | Expression | Example |
| :--- | :--- | :--- |
| Test bit $k$ | `(x >> k) & 1` | is the "write" bit set? |
| Set bit $k$ | `x \| (1 << k)` | turn a flag on |
| Clear bit $k$ | `x & ~(1 << k)` | turn a flag off |
| Toggle bit $k$ | `x ^ (1 << k)` | flip a flag |
| Low $n$ bits | `x & ((1 << n) - 1)` | keep the last byte with `n = 8` |
| Multiply / divide by $2^k$ | `x << k` / `x >> k` | `>>` rounds toward $-\infty$ |
| Is a power of two? | `x > 0 and x & (x - 1) == 0` | clears the lowest set bit |

Unix permissions are a 3-bit mask per user class: read = 4, write = 2, execute = 1, so `7 = rwx`, `5 = r-x`. Subnet masks in IP networking work the same way (the Pro Enough Guide to IP Networking has the details).

#### Negative Numbers: Two's Complement

How do you store $-5$ in 8 bits? Almost every computer uses **two's complement**: an $n$-bit pattern is read as usual, except the top bit counts as $-2^{n-1}$ instead of $+2^{n-1}$. For 8 bits:

$$
11111011_2 = -128 + 64 + 32 + 16 + 8 + 0 + 2 + 1 = -5.
$$

To negate a number, **flip all the bits and add 1**: $5 = 00000101$, flip to $11111010$, add 1 to get $11111011 = -5$. The range of $n$-bit two's complement is $-2^{n-1}$ to $2^{n-1} - 1$; for 8 bits that's $-128$ to $127$.

Why this scheme? Because it makes negative numbers *just work* with the ordinary adder from Section 11. Two's complement is arithmetic **mod $2^n$** (Section 15): the pattern for $-5$ is the same as the pattern for $256 - 5 = 251$, and adding mod 256 gives the right answer for both interpretations. The hardware doesn't need to know whether you meant signed or unsigned.

![A 4-bit two's complement wheel: the sixteen patterns 0000 to 1111 arranged in a circle, with their signed values 0 to 7 in blue and -8 to -1 in red](figures/twos_complement_wheel.svg)

*Figure 4. Four-bit two's complement as a clock. Adding 1 moves one step clockwise. Going from 0111 (7) to 1000 (−8) is signed overflow; going from 1111 (−1) to 0000 is ordinary wraparound and gives the right answer.*

Python's integers are unbounded, so you have to simulate fixed width with a mask:

```python
def to_signed(x, bits=8):
    x &= (1 << bits) - 1                    # keep the low `bits` bits
    return x - (1 << bits) if x >> (bits - 1) else x

print(format(-5 & 0xFF, "08b"))             # the 8-bit pattern of -5
print(to_signed(0b11111011))                 # read it back
print(to_signed(127 + 1))                    # signed overflow in 8 bits
print(to_signed(2**31 - 1 + 1, 32))          # INT_MAX + 1 in 32 bits
```

```text
11111011
-5
-128
-2147483648
```

#### Overflow in the Real World

In a language with fixed-width integers, **overflow** is when a result doesn't fit. Languages handle it differently, and you should know which one you're in:

- **C and C++:** unsigned overflow wraps (defined), but *signed* overflow is undefined behavior, which lets the optimizer assume it never happens and can make bugs very strange. (See the Pro Enough Guide to C.)
- **Rust:** panics on overflow in debug builds and wraps in release builds by default; methods like `checked_add` and `wrapping_add` make your intent explicit. (See the Pro Enough Guide to Rust.)
- **Java, Go:** wrap silently.
- **Python:** never overflows; integers grow.

Overflow has real consequences. In 1996, the first Ariane 5 rocket was lost about 40 seconds after launch, after a conversion of a 64-bit floating-point value into a 16-bit signed integer overflowed in reused guidance software. Many 32-bit systems store time as seconds since 1970 in a signed 32-bit integer, which overflows in January 2038, the "Year 2038 problem."

> [!TIP]
> **Midpoint bug.** `mid = (lo + hi) / 2` can overflow when `lo + hi` exceeds the integer range, a bug that sat in many binary searches for years. Write `mid = lo + (hi - lo) / 2` in fixed-width languages.

> **Try It Yourself (8 mins):** (a) By hand, convert 200 to binary and hex. (b) Write $-1$, $-128$ and $100$ as 8-bit two's complement patterns. (c) Compute $100 + 100$ in 8-bit signed arithmetic using `to_signed`. Explain the result with Figure 4. (d) Why does `x & (x - 1)` clear the lowest set bit? Try it on `0b10110000` and look at what subtracting 1 does to the trailing zeros.

---

### 13. Floating Point Pitfalls

Integers are discrete and exact. Real numbers are continuous and infinite. Floating point is the compromise that squeezes the reals into 64 bits, and it's discrete math in disguise: a finite set of carefully chosen rationals. Every engineer gets bitten by it once. Let's make it once and early.

#### How a Double Is Stored

The standard is **IEEE 754**. A 64-bit "double" has three fields:

| Field | Bits | Role |
| :--- | :---: | :--- |
| Sign | 1 | 0 positive, 1 negative |
| Exponent | 11 | which power of 2 (biased by 1023) |
| Fraction (mantissa) | 52 | the digits after the leading 1 |

A normal double represents

$$
(-1)^{\text{sign}} \times 1.f_1 f_2 \ldots f_{52} \times 2^{\,\text{exponent} - 1023},
$$

scientific notation in base 2 with 53 significant bits (the leading 1 is implied, so it's free). That's about 15–17 significant decimal digits. Special exponent values encode zero, subnormal tiny numbers, $\pm\infty$ and **NaN** ("not a number").

#### Pitfall 1: Most Decimals Aren't Representable

Every double is a fraction with a power-of-two denominator. The decimal 0.1 is $1/10$, and 10 has a factor of 5, so 0.1 has no finite binary expansion, just as $1/3 = 0.333\ldots$ has none in decimal. The double nearest 0.1 is very slightly off:

```python
from decimal import Decimal
print(Decimal(0.1))       # exact value of the double nearest 0.1
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
```

```text
0.1000000000000000055511151231257827021181583404541015625
0.30000000000000004 False
```

This isn't a Python bug. Every language using IEEE doubles prints the same thing.

**Rule:** never compare floats with `==` for computed values. Compare with a tolerance:

```python
import math
print(math.isclose(0.1 + 0.2, 0.3))            # relative tolerance, default 1e-9
print(abs((0.1 + 0.2) - 0.3) < 1e-12)          # absolute tolerance
```

```text
True
True
```

#### Pitfall 2: The Gaps Grow

Doubles are dense near zero and sparse far away. Between 1 and 2 there are $2^{52}$ doubles; between $2^{52}$ and $2^{53}$ there are also $2^{52}$, so they're spaced exactly 1 apart. Above $2^{53}$, the gap is 2, and odd integers can't be stored at all.

![Log-log plot of the gap between adjacent doubles against magnitude: a straight rising staircase that crosses a gap of 1 at 2 to the 53](figures/float_spacing.svg)

*Figure 5. The gap between a double and the next one grows in proportion to its size. Past $2^{53} \approx 9.0 \times 10^{15}$, whole numbers start getting skipped.*

```python
print(2.0**53 + 1 == 2.0**53)       # the +1 is lost
print(1e16 + 1 - 1e16)              # so is this
```

```text
True
0.0
```

This bites anyone storing 64-bit IDs in JavaScript (whose numbers are doubles; the Pro Enough Guide to JavaScript covers `BigInt`), and anyone adding small values to a large running total.

#### Pitfall 3: Order Changes the Answer

Floating-point addition is **not associative**: $(a + b) + c$ can differ from $a + (b + c)$, because each step rounds. That's why summing a million values in a different order (or in parallel on a GPU) gives slightly different totals. When it matters, use compensated summation, which tracks the rounding error as it goes:

```python
import math
xs = [0.1] * 10
total = 0.0
for x in xs:            # the naive loop you'd write in any language
    total += x
print(total, math.fsum(xs))
```

```text
0.9999999999999999 1.0
```

(Python 3.12 and newer quietly use a compensated algorithm inside the built-in `sum()` for floats, so `sum(xs)` also prints 1.0 there. A plain loop in C, JavaScript or older Python doesn't.)

#### Pitfall 4: Catastrophic Cancellation

Subtracting nearly equal numbers throws away significant digits. $\sqrt{x+1} - \sqrt{x}$ at $x = 10^{12}$ keeps only a few correct digits; the algebraically identical $1 / (\sqrt{x+1} + \sqrt{x})$ keeps them all.

#### Pitfall 5: NaN Is Not Equal to Itself

`float("nan") == float("nan")` is `False`. NaN means "undefined result" ($0/0$, $\infty - \infty$), and IEEE says it's unequal to everything, itself included. Use `math.isnan(x)`. A single NaN in a dataset can poison a whole computation, since almost any operation with NaN returns NaN.

#### Pitfall 6: Money

Never store money in floats. Use integer cents or Python's `decimal.Decimal`, which does exact base-10 arithmetic:

```python
from decimal import Decimal
print(sum([Decimal("0.10")] * 3), sum([0.10] * 3))
```

```text
0.30 0.30000000000000004
```

A historical warning about accumulating rounding error: in 1991, a Patriot missile battery in Dhahran failed to intercept an incoming Scud. The system tracked time by repeatedly adding 0.1 seconds stored in a 24-bit fixed-point register, and after about 100 hours of operation the accumulated error was about a third of a second, enough to look in the wrong place. Twenty-eight soldiers were killed. The lesson isn't "floats are bad"; it's that representation error is real and adds up.

> [!IMPORTANT]
> **The pro-enough float rules:** compare with a tolerance; use integers or `Decimal` for money and exact counts; don't trust digits beyond about 15; be suspicious of subtracting nearly equal values; and check for NaN.

> **Try It Yourself (6 mins):** (a) Explain why `0.5 + 0.25 == 0.75` is `True` while `0.1 + 0.2 == 0.3` is `False`. (b) Find the smallest positive integer $n$ such that `float(n) + 1 == float(n)`. (Hint: you already know the answer; confirm it.) (c) Compute `(0.1 + 0.2) + 0.3` and `0.1 + (0.2 + 0.3)`. Are they equal? (d) Use `struct.pack(">d", 0.1).hex()` to see 0.1's 64 bits in hex, and identify where the exponent and the repeating `9`s of the fraction sit.

---

## Part 3: Number Theory, Counting and Chance

### 14. Divisibility, Primes, and Euclid's Algorithm

Number theory is the study of the integers, and for most of history it was famous for being beautiful and useless. Then public-key cryptography arrived and it became the most practical math on the internet. Everything in Part 4 rests on this section and the two after it.

#### Division With Remainder

For any integer $a$ and positive integer $b$, there are unique integers $q$ (quotient) and $r$ (remainder) with

$$
a = qb + r, \qquad 0 \le r < b.
$$

That's the **division algorithm** (a theorem, despite the name). We write $r = a \bmod b$. Python's `//` and `%` follow it exactly, including for negative $a$: `-7 // 2` is `-4` and `-7 % 2` is `1`, because $-7 = (-4)(2) + 1$. C, Java and Rust's `%` instead truncate toward zero and give `-1`, a classic porting bug. (In Rust, `rem_euclid` gives the math answer.)

#### Primes

A **prime** is an integer $p \ge 2$ whose only positive divisors are 1 and $p$. Non-primes above 1 are **composite**. The **Fundamental Theorem of Arithmetic** says every integer $n \ge 2$ factors into primes in exactly one way, up to order: $360 = 2^3 \cdot 3^2 \cdot 5$. You proved the "exists" half by strong induction in Section 10; the "only one way" half needs a lemma below.

**Claim (Euclid, about 300 BCE).** There are infinitely many primes.

**Proof (by contradiction).** Suppose there are finitely many, $p_1, p_2, \ldots, p_k$. Let $N = p_1 p_2 \cdots p_k + 1$. $N \ge 2$, so it has some prime factor $p$, which must be one of the $p_i$. But $p_i$ divides the product, and if it also divided $N$ it would divide their difference, 1. Impossible. So the list wasn't complete. $\blacksquare$

To list small primes, use the **Sieve of Eratosthenes**: cross out every multiple of 2, then of 3, then of the next uncrossed number, and so on; what survives is prime.

```python
def sieve(n):
    is_p = [False, False] + [True] * (n - 1)
    for p in range(2, int(n**0.5) + 1):
        if is_p[p]:
            for m in range(p * p, n + 1, p):
                is_p[m] = False
    return [i for i, ok in enumerate(is_p) if ok]

print(sieve(50))
```

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
```

Starting at $p^2$ works because any smaller multiple of $p$ has a smaller prime factor and was already crossed out. Stopping at $\sqrt n$ works for the same reason: a composite number $\le n$ must have a prime factor $\le \sqrt n$.

#### The Greatest Common Divisor

$\gcd(a, b)$ is the largest integer dividing both. If $\gcd(a, b) = 1$, $a$ and $b$ are **coprime**. You could find it by factoring both numbers, but factoring is slow (that's the whole security of RSA!). Euclid found a far better way, based on one fact: $\gcd(a, b) = \gcd(b, a \bmod b)$, since anything dividing $a$ and $b$ divides $a - qb$, and vice versa.

**Worked example:** $\gcd(252, 198)$.

$$
\begin{aligned}
252 &= 1 \cdot 198 + 54 \\
198 &= 3 \cdot 54 + 36 \\
54 &= 1 \cdot 36 + 18 \\
36 &= 2 \cdot 18 + 0
\end{aligned}
$$

The last nonzero remainder is the answer: $\gcd(252, 198) = 18$. Euclid's algorithm is fast: the numbers at least halve every two steps, so it takes about $2\log_2$ of the input many steps. Even on 600-digit numbers it finishes in a few thousand steps.

#### Extended Euclid and Bézout

Run the steps backwards and you can write the gcd as a combination of the inputs. **Bézout's identity:** there are integers $x, y$ with $ax + by = \gcd(a, b)$. For our example, $252 \cdot 4 + 198 \cdot (-5) = 1008 - 990 = 18$. The **extended Euclidean algorithm** tracks $x$ and $y$ as it goes:

```python
def ext_gcd(a, b):
    """Return (g, x, y) with a*x + b*y == g == gcd(a, b)."""
    if b == 0:
        return a, 1, 0
    g, x, y = ext_gcd(b, a % b)
    return g, y, x - (a // b) * y

print(ext_gcd(252, 198))
```

```text
(18, 4, -5)
```

Bézout gives the missing lemma for unique factorization (**Euclid's lemma**: if a prime $p$ divides $ab$, it divides $a$ or $b$), and in Section 16 it gives you modular inverses, the heart of RSA key generation. Python has `math.gcd` built in; write `ext_gcd` yourself once so you understand it.

> **Try It Yourself (8 mins):** (a) By hand, find $\gcd(1071, 462)$ with Euclid, then find $x, y$ with $1071x + 462y = \gcd$. Check with `ext_gcd`. (b) Factor 1001 by hand (it's a famous one). (c) Is $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1 = 30031$ prime? Euclid's proof doesn't claim it is. Check with `sympy.factorint`.

---

### 15. Modular Arithmetic

Modular arithmetic is "clock arithmetic": count up to $m$, then wrap around to 0. You already use it for times of day, days of the week, array ring buffers, hash table buckets, and (Section 12) every fixed-width integer in your CPU.

#### Congruence

We say $a \equiv b \pmod m$, "$a$ is **congruent** to $b$ mod $m$," when $m \mid (a - b)$, that is, when $a$ and $b$ leave the same remainder. $17 \equiv 5 \pmod{12}$: 17:00 is 5 o'clock. As Section 7 noted, congruence mod $m$ is an equivalence relation with $m$ classes, $[0], [1], \ldots, [m-1]$, and $\mathbb{Z}_m$ denotes that set of classes.

The key fact is that congruence respects addition and multiplication: if $a \equiv a'$ and $b \equiv b' \pmod m$, then

$$
a + b \equiv a' + b', \qquad ab \equiv a'b' \pmod m.
$$

So you can **reduce early and often**. To find the last digit of $7 \cdot 13 \cdot 29$, work mod 10: $7 \cdot 3 \cdot 9 = 189 \equiv 9$. No big numbers needed. Division is the exception: you can't just divide both sides, which is what Section 16 is about.

#### The Multiplication Table Tells a Story

![Two multiplication tables side by side, mod 7 and mod 8, with every cell equal to 1 highlighted in blue](figures/mod_tables.svg)

*Figure 6. Multiplication mod 7 (left) and mod 8 (right). Cells equal to 1 are highlighted. Mod 7, every nonzero row contains exactly one 1, so every nonzero number has an inverse. Mod 8, only the odd rows (numbers coprime to 8) do.*

Look at row 2 mod 8: 0, 2, 4, 6, 0, 2, 4, 6. It never hits 1, so there's no $x$ with $2x \equiv 1 \pmod 8$: "dividing by 2" is impossible mod 8. Mod a prime, every nonzero row is a permutation of $1..p-1$, so every nonzero number can be divided by. That's why so much cryptography works mod a prime.

#### Fast Modular Exponentiation

Cryptography needs things like $m^e \bmod n$ with 600-digit numbers. Computing $m^e$ first is hopeless: the result would have more digits than there are atoms in the universe. Instead, reduce after every multiplication and use **repeated squaring**: write the exponent in binary, square for each bit, and multiply in the base where a bit is 1.

**Worked example:** $3^{13} \bmod 7$. $13 = 1101_2 = 8 + 4 + 1$. Squares mod 7: $3^1 = 3$, $3^2 = 9 \equiv 2$, $3^4 \equiv 2^2 = 4$, $3^8 \equiv 4^2 = 16 \equiv 2$. So $3^{13} = 3^8 \cdot 3^4 \cdot 3^1 \equiv 2 \cdot 4 \cdot 3 = 24 \equiv 3 \pmod 7$.

```python
def power_mod(base, exp, m):
    result = 1
    base %= m
    while exp > 0:
        if exp & 1:                  # low bit set: multiply it in
            result = result * base % m
        base = base * base % m       # square for the next bit
        exp >>= 1
    return result

print(power_mod(3, 13, 7), pow(3, 13, 7))
print(pow(3, 10**18, 1_000_003))     # a huge exponent, instantly
```

```text
3 3
393996
```

That takes about $2 \log_2 e$ multiplications instead of $e$: for a 2048-bit exponent, a few thousand multiplications instead of $2^{2048}$. Python's built-in three-argument `pow(b, e, m)` does exactly this (in optimized C), and you'll use it throughout Part 4.

#### Everyday Uses

- **Hash tables:** `bucket = hash(key) % num_buckets`.
- **Day of week:** 100 days from a Monday is $100 \bmod 7 = 2$ days later, a Wednesday.
- **Check digits:** credit card numbers end in a Luhn check digit and ISBN-13s in a mod-10 checksum, chosen so that common typos change the remainder.
- **Ring buffers:** `index = (index + 1) % capacity`.

> **Try It Yourself (8 mins):** (a) By hand, find $2^{100} \bmod 7$ (hint: $2^3 = 8 \equiv 1$). (b) What's the last digit of $7^{2026}$? Work mod 10 and look for a cycle, then check with `pow`. (c) Trace `power_mod(5, 11, 13)` by hand, listing `result`, `base` and `exp` after each loop. (d) Time `pow(7, 10**6) % 13` against `pow(7, 10**6, 13)` with `timeit` and see the difference.

---

### 16. Modular Inverses, Fermat, and Euler

In ordinary arithmetic you undo multiplication by 3 by multiplying by $1/3$. Mod $m$ there are no fractions, but sometimes there's an integer that plays the same role. Finding it is the core of RSA key generation, and two theorems from the 1600s and 1700s explain why RSA decryption works.

#### Modular Inverses

An **inverse** of $a$ mod $m$ is an $x$ with $ax \equiv 1 \pmod m$, written $a^{-1}$. It exists **exactly when $\gcd(a, m) = 1$**. Why: if $\gcd(a, m) = 1$, Bézout gives $ax + my = 1$, and reducing mod $m$ kills the $my$ term, leaving $ax \equiv 1$. Conversely, if $d = \gcd(a, m) > 1$, then $ax - 1$ would be a multiple of $m$, hence of $d$, but $d$ divides $ax$ and not 1. That's Figure 6's mod 8 table, explained.

**Worked example:** the inverse of 7 mod 40. Run extended Euclid: $40 = 5 \cdot 7 + 5$, $7 = 1 \cdot 5 + 2$, $5 = 2 \cdot 2 + 1$. Back-substitute:

$$
\begin{aligned}
1 &= 5 - 2 \cdot 2 = 5 - 2(7 - 5) = 3 \cdot 5 - 2 \cdot 7 \\
  &= 3(40 - 5 \cdot 7) - 2 \cdot 7 = 3 \cdot 40 - 17 \cdot 7.
\end{aligned}
$$

So $7 \cdot (-17) \equiv 1 \pmod{40}$, and $-17 \equiv 23$. Check: $7 \cdot 23 = 161 = 4 \cdot 40 + 1$. Since Python 3.8, `pow` does this for you:

```python
print(pow(7, -1, 40), 7 * 23 % 40)
print(pow(3, -1, 26))        # undoes the affine cipher's multiplier from Section 6
try:
    pow(2, -1, 26)
except ValueError as e:
    print("no inverse:", e)
```

```text
23 1
9
no inverse: base is not invertible for the given modulus
```

#### Fermat's Little Theorem

**Theorem (Fermat, 1640).** If $p$ is prime and $p \nmid a$, then

$$
a^{p-1} \equiv 1 \pmod p.
$$

**Why (sketch).** Multiply each of $1, 2, \ldots, p-1$ by $a$ mod $p$. Since $a$ is invertible, this just shuffles them (Figure 6's rows are permutations). So the product of the shuffled list equals the product of the original: $a^{p-1} (p-1)! \equiv (p-1)! \pmod p$. Cancel $(p-1)!$, which is coprime to $p$, and you're done. $\blacksquare$

Check it: $3^6 = 729 = 104 \cdot 7 + 1 \equiv 1 \pmod 7$.

Fermat also gives a fast **primality test**: if $a^{n-1} \not\equiv 1 \pmod n$, then $n$ is definitely composite. If it *is* 1, $n$ is probably prime, but not certainly. Rare composites called **Carmichael numbers** fool it for every coprime base; the smallest is $561 = 3 \cdot 11 \cdot 17$, and `pow(2, 560, 561)` returns 1. Section 20 uses the stronger Miller–Rabin test that closes this hole.

#### Euler's Theorem and the Totient

Euler generalized Fermat to any modulus. **Euler's totient** $\varphi(n)$ counts the integers from 1 to $n$ that are coprime to $n$. For a prime, $\varphi(p) = p - 1$. For a product of two distinct primes, which is the RSA case,

$$
\varphi(pq) = (p - 1)(q - 1),
$$

because out of $pq$ numbers, exactly the $q$ multiples of $p$ and the $p$ multiples of $q$ share a factor with $pq$ ($pq$ itself is counted in both): $pq - p - q + 1 = (p-1)(q-1)$. That's inclusion-exclusion, coming in Section 18.

**Theorem (Euler, 1763).** If $\gcd(a, n) = 1$, then $a^{\varphi(n)} \equiv 1 \pmod n$.

The proof is Fermat's shuffle argument applied to the $\varphi(n)$ numbers coprime to $n$. The consequence that powers RSA: exponents can be reduced mod $\varphi(n)$. If $ed \equiv 1 \pmod{\varphi(n)}$, then $ed = 1 + k\varphi(n)$ and

$$
(a^e)^d = a^{1 + k\varphi(n)} = a \cdot (a^{\varphi(n)})^k \equiv a \pmod n.
$$

Raising to $e$ scrambles; raising to $d$ unscrambles. That's RSA in one line. Section 22 makes it rigorous.

> **Try It Yourself (8 mins):** (a) By hand, find $5^{-1} \bmod 13$ and check it. (b) Compute $\varphi(15)$ by listing, and confirm it equals $(3-1)(5-1)$. (c) Use Fermat to find $2^{1000} \bmod 13$ quickly ($1000 = 12 \cdot 83 + 4$). (d) In Python, find all composite $n < 3000$ with `pow(2, n - 1, n) == 1`. These "Fermat pseudoprimes to base 2" are rare; how many are there?

---

### 17. Counting: Sum and Product Rules, Permutations, Combinations

How many passwords could an attacker try? How many test cases does this function need? How many ways can a hash collide? Counting, also called **combinatorics**, answers "how many" without listing everything, which matters when "everything" is $10^{30}$ items.

#### The Two Basic Rules

- **Sum rule:** if a task can be done in one of $m$ ways *or* one of $n$ ways, with no overlap, there are $m + n$ ways. (A PIN that's 4 or 6 digits: $10^4 + 10^6$.)
- **Product rule:** if a task is a sequence of steps with $m$ ways for the first and $n$ for the second (regardless of the first choice), there are $m \cdot n$ ways.

**Worked example: password spaces.** An 8-character password from 26 lowercase letters has $26^8 = 208{,}827{,}064{,}576$ possibilities, about $2 \times 10^{11}$. With 62 letters and digits, $62^8 \approx 2.2 \times 10^{14}$. A 12-character password from 95 printable ASCII characters gives $95^{12} \approx 5.4 \times 10^{23}$. Length beats complexity: each extra character multiplies the space by the alphabet size. (The Pro Enough Cybersecurity Primer explains why real attackers use dictionaries, not brute force, so a long random passphrase is what actually protects you.)

#### Permutations

A **permutation** is an ordered arrangement. The number of ways to line up $n$ distinct things is $n! = n(n-1)\cdots 1$, by the product rule: $n$ choices for first place, $n - 1$ for second, and so on. The number of ordered arrangements of $k$ items chosen from $n$ is

$$
P(n, k) = n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}.
$$

Gold, silver and bronze among 10 runners: $P(10, 3) = 10 \cdot 9 \cdot 8 = 720$.

#### Combinations

A **combination** is an unordered selection. Each set of $k$ items appears $k!$ times among the $P(n,k)$ ordered lists, so divide:

$$
\binom{n}{k} = \frac{n!}{k!\,(n-k)!},
$$

read "$n$ choose $k$." Five-card poker hands from 52 cards: $\binom{52}{5} = 2{,}598{,}960$. A 6-of-49 lottery: $\binom{49}{6} = 13{,}983{,}816$.

The hardest skill in counting isn't the formulas; it's deciding **does order matter, and is repetition allowed?**

| | Order matters | Order doesn't |
| :--- | :--- | :--- |
| **Repetition allowed** | $n^k$ (PINs, passwords) | $\binom{n+k-1}{k}$ (scoops of ice cream) |
| **No repetition** | $P(n, k)$ (podium finishes) | $\binom{n}{k}$ (poker hands, committees) |

The top-right formula, "multisets," comes from the **stars and bars** trick: $k$ scoops from $n$ flavors is $k$ stars and $n - 1$ dividing bars in a row; choose which $k$ positions are stars (or, equivalently, which $n - 1$ are bars).

```python
import math
from itertools import permutations, combinations
print(math.perm(10, 3), math.comb(52, 5), math.factorial(20))
print(len(list(permutations("ABCD", 2))), len(list(combinations("ABCD", 2))))
```

```text
720 2598960 2432902008176640000
12 6
```

Always sanity-check a formula by listing a small case with `itertools`. If `combinations("ABCD", 2)` gives 6 and your formula says 6, you probably have the right model.

#### Counting by Complement

Sometimes it's easier to count what you *don't* want. How many 4-digit PINs have at least one repeated digit? Total minus all-different: $10^4 - P(10, 4) = 10{,}000 - 5{,}040 = 4{,}960$. The birthday problem in Section 19 uses the same trick.

> **Try It Yourself (8 mins):** (a) How many 8-bit strings have exactly three 1s? (b) How many ways can 5 people sit in a row if two of them refuse to sit together? (Count all, subtract those where they're together by gluing them into one unit.) (c) How many shortest grid paths go from $(0,0)$ to $(4,3)$ moving only right or up? (d) Verify each answer with `itertools` brute force.

---

### 18. Pigeonhole, Inclusion-Exclusion, and the Binomial Theorem

Three more counting tools, each small and each surprisingly powerful. The pigeonhole principle proves that things must collide; inclusion-exclusion counts overlapping sets; the binomial theorem connects counting to algebra.

#### The Pigeonhole Principle

If you put $n + 1$ pigeons into $n$ holes, some hole gets at least two. Obvious, and yet it proves things that sound surprising:

- Among any 13 people, two share a birth month.
- In any group of 367 people, two share a birthday (counting February 29).
- **Lossless compression can't shrink every file.** There are $2^n$ files of exactly $n$ bits but only $2^n - 1$ files shorter than $n$ bits, so if a compressor shrank every $n$-bit file, two would map to the same output and couldn't both be decompressed.
- **Every hash function has collisions.** SHA-256 maps inputs of essentially any length to $2^{256}$ outputs. There are more than $2^{256}$ possible inputs, so some two share a hash. Security depends on collisions being impossible to *find*, not on them not existing.

The **generalized** version: if $N$ objects go into $k$ boxes, some box holds at least $\lceil N/k \rceil$. With 1,000 keys in a 128-bucket hash table, some bucket holds at least $\lceil 1000/128 \rceil = 8$.

#### Inclusion-Exclusion

To count a union, add the sizes, then fix the double counting:

$$
\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert.
$$

For three sets, add the singles, subtract the pairs, add back the triple:

$$
\begin{aligned}
\lvert A \cup B \cup C \rvert = {} & \lvert A \rvert + \lvert B \rvert + \lvert C \rvert \\
& - \lvert A \cap B \rvert - \lvert A \cap C \rvert - \lvert B \cap C \rvert \\
& + \lvert A \cap B \cap C \rvert.
\end{aligned}
$$

**Worked example:** how many integers from 1 to 100 are divisible by 2, 3 or 5? $\lvert A \rvert = 50$, $\lvert B \rvert = 33$, $\lvert C \rvert = 20$. Pairs: divisible by 6: 16, by 10: 10, by 15: 6. All three (by 30): 3. Total $= 50 + 33 + 20 - 16 - 10 - 6 + 3 = 74$.

![Three overlapping circles for multiples of 2, 3 and 5 among 1 to 100, with the count in each of the seven regions](figures/venn3.svg)

*Figure 7. The 74 integers from 1 to 100 divisible by 2, 3 or 5, split into the seven regions of a Venn diagram. The 26 outside are 1 and the numbers whose prime factors are all 7 or more.*

```python
print(sum(1 for n in range(1, 101) if n % 2 == 0 or n % 3 == 0 or n % 5 == 0))
```

```text
74
```

#### The Binomial Theorem

Why is $\binom{n}{k}$ called a "binomial coefficient"? Because it's the coefficient in

$$
(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{k} y^{n-k}.
$$

Expanding $(x + y)^n$ means picking $x$ or $y$ from each of the $n$ factors; the number of ways to pick $x$ exactly $k$ times is $\binom{n}{k}$. So $(x+y)^3 = x^3 + 3x^2y + 3xy^2 + y^3$.

Setting $x = y = 1$ gives $\sum_k \binom{n}{k} = 2^n$: the number of subsets of an $n$-set, counted by size, equals the power set size from Section 5. The coefficients form **Pascal's triangle**, where each entry is the sum of the two above it, because $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ (either the $n$th item is chosen or it isn't):

```python
row = [1]
for n in range(7):
    print(" ".join(map(str, row)).center(40).rstrip())
    row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
```

```text
                   1
                  1 1
                 1 2 1
                1 3 3 1
               1 4 6 4 1
             1 5 10 10 5 1
            1 6 15 20 15 6 1
```

> **Try It Yourself (8 mins):** (a) Prove that in any set of 6 integers, two have the same remainder mod 5. (b) How many integers from 1 to 1000 are divisible by none of 2, 3, 5 and 7? Use inclusion-exclusion, then check in Python. (Your answer is related to $\varphi(210)$; why?) (c) What's the coefficient of $x^3y^5$ in $(x + y)^8$? (d) Use the binomial theorem with $x = 1$, $y = -1$ to show that a set has as many even-sized subsets as odd-sized ones.

---

### 19. Discrete Probability, the Birthday Problem, and Hash Collisions

Probability on finite sets is just counting with a denominator. That's enough to answer some of the most practical questions in computing: how likely is a hash collision, how long until a random ID repeats, and what's the average cost of an algorithm.

#### The Basics

A **sample space** $S$ is the set of possible outcomes; an **event** $E$ is a subset. If every outcome is equally likely,

$$
P(E) = \frac{\lvert E \rvert}{\lvert S \rvert}.
$$

The chance a 5-card hand is a flush (all one suit, including straight flushes): $4\binom{13}{5} / \binom{52}{5} = 5148 / 2598960 \approx 0.198\%$. Two useful rules: $P(\text{not } E) = 1 - P(E)$, and if $E$ and $F$ are **independent** (one tells you nothing about the other), $P(E \text{ and } F) = P(E)P(F)$.

#### Expected Value

A **random variable** $X$ assigns a number to each outcome. Its **expected value** is the probability-weighted average:

$$
E[X] = \sum_x x \cdot P(X = x).
$$

A fair die has $E[X] = (1 + 2 + \cdots + 6)/6 = 3.5$. The most useful fact in all of probability is **linearity of expectation**: $E[X + Y] = E[X] + E[Y]$, *always*, even when $X$ and $Y$ are dependent. It lets you split a hard problem into easy indicator pieces.

**Worked example:** shuffle $n$ cards; how many end up in their original position, on average? Let $X_i = 1$ if card $i$ stays put. $P(X_i = 1) = 1/n$, so $E[X_i] = 1/n$. By linearity, $E[X] = n \cdot (1/n) = 1$. One card, on average, for any $n$. Computing the full distribution is hard; the expectation took one line.

#### The Birthday Problem

How many people do you need in a room for a better-than-even chance that two share a birthday? Most people guess around 180. The answer is 23.

Count the complement. Assume 365 equally likely birthdays. The chance that $n$ people all differ is

$$
\frac{365}{365} \cdot \frac{364}{365} \cdots \frac{365 - n + 1}{365}
= \prod_{i=0}^{n-1}\left(1 - \frac{i}{365}\right).
$$

For $n = 23$, this is about $0.493$, so the chance of a shared birthday is about $50.7\%$. By 57 people it's 99%. The intuition: what matters isn't people but *pairs*, and 23 people make $\binom{23}{2} = 253$ pairs.

![The probability of a shared birthday rising in an S-curve as the number of people goes from 1 to 80, crossing 50 percent at 23 and 99 percent at 57](figures/birthday.svg)

*Figure 8. The chance of a shared birthday. The approximation $1 - e^{-n(n-1)/(2N)}$ (dashed) is nearly exact and is the version you'll use for hashes.*

Using $1 - x \approx e^{-x}$ for small $x$, the probability of no collision among $n$ items drawn from $N$ equally likely values is about $e^{-n(n-1)/(2N)}$. Setting it to $1/2$ gives the rule of thumb:

$$
n_{50\%} \approx \sqrt{2N \ln 2} \approx 1.18\sqrt{N}.
$$

#### Hash Collisions

Swap birthdays for hash values and you have one of the most important estimates in security and systems engineering. With an $n$-bit hash ($N = 2^n$), collisions become likely after about $2^{n/2}$ items, not $2^n$:

| Hash or ID size | Values $N$ | ~50% collision after |
| :--- | :--- | :--- |
| 32-bit | $2^{32} \approx 4.3 \times 10^9$ | ~77,000 items |
| 64-bit | $2^{64} \approx 1.8 \times 10^{19}$ | ~5.1 billion items |
| 128-bit (random UUID has 122) | $2^{128}$ | ~$2.2 \times 10^{19}$ items |
| 256-bit (SHA-256) | $2^{256}$ | ~$4 \times 10^{38}$ items |

This is why a 32-bit checksum is fine for detecting accidental corruption but useless as a unique ID for a large dataset, why cryptographic hashes need to be at least 256 bits for 128-bit collision security, and why Git's move from SHA-1 (160 bits) to SHA-256 matters. The Pro Enough Guide to Digital Currencies shows how blockchains rely on these numbers.

Simulation is the honest check:

```python
import random
def first_collision(N):
    seen = set()
    while True:
        x = random.randrange(N)
        if x in seen:
            return len(seen) + 1
        seen.add(x)

random.seed(1)
N = 2**32
trials = [first_collision(N) for _ in range(200)]
print(sorted(trials)[100], round((2 * N * 0.6931) ** 0.5))
```

```text
75671 77160
```

The median over 200 simulated runs lands within a few percent of the formula's prediction. (A different seed gives a slightly different median; that's what "random" means.)

> **Try It Yourself (8 mins):** (a) Roll two dice. What's $P(\text{sum} = 7)$? $E[\text{sum}]$? (b) You assign 6-character random IDs from 36 symbols. About how many IDs before a 50% chance of a collision? (c) Use linearity of expectation: if you hash $n$ keys into $m$ buckets uniformly, what's the expected number of colliding pairs? (Each of the $\binom{n}{2}$ pairs collides with probability $1/m$.) (d) Modify the simulation to estimate the birthday answer 23 directly with $N = 365$.

---

## Part 4: Hands-On Scenario: Build a Toy RSA From Scratch

Time to put Parts 1–3 to work. Over the next six sections you'll build RSA, the first practical public-key cryptosystem, in plain Python: find primes, generate keys, encrypt, decrypt, sign, verify, and then attack your own tiny keys to see exactly where the security comes from. Every step uses a tool you've already met: Euclid, modular inverses, Euler's theorem, proof, counting and probability.

### 20. The Plan, the Warning, and Finding Primes

> [!WARNING]
> **Educational only. Never use this code for real secrets.** Textbook RSA as built here is deliberately simplified: no padding, no constant-time arithmetic, no protection against side channels, and some attacks in Section 24 break it outright. Real systems use vetted libraries (for Python, the `cryptography` package) and modern schemes. The Pro Enough Cybersecurity Primer (Sections 11–13) covers real cryptography and the "don't roll your own crypto" rule. The point here is to understand *why* RSA works, which makes you much better at using the real thing.

#### The Idea in One Paragraph

Alice wants anyone to be able to send her secrets, without meeting them first. She publishes a **public key** $(n, e)$ and keeps a **private key** $d$. Anyone encrypts a message $m$ (a number below $n$) as $c = m^e \bmod n$. Only Alice can compute $m = c^d \bmod n$. The trick, from Section 16: $e$ and $d$ are inverses mod $\varphi(n)$, and computing $\varphi(n)$ requires knowing the prime factors $p$ and $q$ of $n$. Multiplying two primes is easy; factoring the product, when the primes are hundreds of digits long, is (as far as anyone knows) infeasible on classical computers. That asymmetry is called a **trapdoor one-way function**.

```mermaid
flowchart TD
    A["Pick two large random primes p, q (Section 20)"] --> B["n = p times q"]
    B --> C["phi = (p - 1)(q - 1)"]
    C --> D["Choose e coprime to phi (usually 65537)"]
    D --> E["d = inverse of e mod phi (extended Euclid)"]
    E --> F["Public key: (n, e)"]
    E --> G["Private key: d (and p, q)"]
    F --> H["Encrypt: c = m^e mod n"]
    G --> I["Decrypt: m = c^d mod n"]
```

*Figure 9. RSA key generation and use. Everything above the last two boxes happens once, on Alice's machine.*

#### Step 1: Testing Primality Fast

You need primes with hundreds of digits, and trial division can't check those. Fermat's test (Section 16) is fast but fooled by Carmichael numbers. The **Miller–Rabin test** strengthens it. Write $n - 1 = 2^s d$ with $d$ odd. For a random base $a$, a prime $n$ must have either $a^d \equiv 1$, or $a^{2^r d} \equiv -1 \pmod n$ for some $r < s$. (That's because mod a prime, the only square roots of 1 are $\pm 1$; repeatedly square-rooting $a^{n-1} \equiv 1$ must hit one of them.) A composite fails this for at least 3/4 of bases, so 40 random rounds leave a false-positive chance below $4^{-40} = 2^{-80}$, far less likely than a hardware fault.

```python
import math, random, secrets

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]

def is_probable_prime(n, rounds=40, rng=None):
    if n < 2:
        return False
    for p in SMALL_PRIMES:                 # quick filter, also handles tiny n
        if n % p == 0:
            return n == p
    rng = rng or secrets.SystemRandom()
    d, s = n - 1, 0
    while d % 2 == 0:                      # n - 1 = 2^s * d with d odd
        d //= 2
        s += 1
    for _ in range(rounds):
        a = rng.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False                   # a is a witness: n is composite
    return True

print([n for n in range(2, 60) if is_probable_prime(n)])
print(is_probable_prime(561), pow(2, 560, 561))     # Carmichael: Fermat fooled, MR not
print(is_probable_prime(2**127 - 1), is_probable_prime(2**127 + 1))
```

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]
False 1
True False
```

#### Step 2: Finding Random Primes

Are big primes rare? The **Prime Number Theorem** says the number of primes up to $x$, written $\pi(x)$, is about $x / \ln x$. So near $x$, roughly 1 number in $\ln x$ is prime.

![Plot of the prime counting function and x divided by ln x for x up to 100,000; the two curves rise together, with x over ln x a little below](figures/prime_count.svg)

*Figure 10. The prime counting function $\pi(x)$ against the estimate $x / \ln x$. The ratio slowly tends to 1.*

For 1024-bit numbers, $\ln 2^{1024} \approx 710$, so about 1 in 710 random 1024-bit numbers is prime, or 1 in 355 if you only try odd ones. A few hundred Miller–Rabin tests and you're done. So: pick a random odd number with the top bit set (to guarantee the size), test it, repeat.

```python
def random_prime(bits, rng=None):
    rng = rng or secrets.SystemRandom()
    while True:
        candidate = rng.getrandbits(bits) | (1 << (bits - 1)) | 1   # top bit, odd
        if is_probable_prime(candidate, rng=rng):
            return candidate

rng = random.Random(2026)      # seeded ONLY so your output matches this guide
p = random_prime(64, rng)
print(p, p.bit_length())
```

```text
13180628689201331819 64
```

> [!CAUTION]
> **Randomness is a security requirement.** The seeded `random.Random` above makes the examples reproducible and is completely predictable, so it's fine for learning and fatal for real keys. Real key generation uses the operating system's cryptographic random number generator (`secrets` in Python), which is what the functions use when you don't pass `rng`. Section 25 shows a real-world disaster caused by weak randomness.

> **Try It Yourself (6 mins):** (a) Write $n - 1 = 2^s d$ for $n = 561$ and run one Miller–Rabin round by hand-ish (with `pow`) using $a = 2$. Which check fails? (b) Time `random_prime(1024)` and `random_prime(2048)` with `time.perf_counter()`. Roughly how does the time grow? (c) Count how many of the odd numbers in `range(10**6 + 1, 10**6 + 20001, 2)` are prime, and compare with $10000 \cdot 2 / \ln(10^6)$.

---

### 21. Key Generation

You can make primes. Now turn two of them into a key pair. First by hand with tiny numbers so you can see every step, then in code with real-sized ones.

#### By Hand With Tiny Primes

1. **Primes:** $p = 61$, $q = 53$.
2. **Modulus:** $n = pq = 3233$.
3. **Totient:** $\varphi(n) = (p - 1)(q - 1) = 60 \cdot 52 = 3120$.
4. **Public exponent:** choose $e$ with $\gcd(e, 3120) = 1$. $3120 = 2^4 \cdot 3 \cdot 5 \cdot 13$, so $e = 17$ works.
5. **Private exponent:** $d = 17^{-1} \bmod 3120$. Extended Euclid:

$$
\begin{aligned}
3120 &= 183 \cdot 17 + 9 \\
17 &= 1 \cdot 9 + 8 \\
9 &= 1 \cdot 8 + 1
\end{aligned}
$$

Back-substituting: $1 = 9 - 8 = 9 - (17 - 9) = 2 \cdot 9 - 17 = 2(3120 - 183 \cdot 17) - 17 = 2 \cdot 3120 - 367 \cdot 17$. So $17 \cdot (-367) \equiv 1$, and $d = -367 + 3120 = 2753$. Check: $17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$.

Public key $(n, e) = (3233, 17)$. Private key $d = 2753$. Then **throw away** $\varphi(n)$, or guard it like $d$: anyone who learns $\varphi(n)$ can compute $d$ the same way you just did.

#### Why $e = 65537$?

Real keys almost always use $e = 65537 = 2^{16} + 1$. It's prime (so it's coprime to $\varphi(n)$ unless $\varphi(n)$ happens to be a multiple of it, which you check), and in binary it's `10000000000000001`, only two 1 bits, so encryption with fast exponentiation takes just 17 multiplications. Very small exponents like $e = 3$ are fast too but make textbook RSA easier to attack (Section 24).

#### In Code

```python
def generate_keypair(bits=1024, e=65537, rng=None):
    rng = rng or secrets.SystemRandom()
    while True:
        p = random_prime(bits // 2, rng)
        q = random_prime(bits // 2, rng)
        if p == q:
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) != 1:          # e must be invertible mod phi
            continue
        n = p * q
        if n.bit_length() != bits:         # two 512-bit primes can give 1023 bits
            continue
        d = pow(e, -1, phi)                # extended Euclid, Section 16
        return (n, e), (n, d, p, q)

rng = random.Random(2026)
public, private = generate_keypair(1024, rng=rng)
n, e = public
print(n.bit_length(), "bits,", len(str(n)), "decimal digits, e =", e)
print(str(n)[:40] + "...")
```

```text
1024 bits, 309 decimal digits, e = 65537
1264726209823882212346402981764509046118...
```

That 309-digit $n$ took a fraction of a second to make. Section 25 explains why factoring it back into $p$ and $q$ is a different story. (Real keys today are at least 2048 bits; 1024 keeps our examples fast.)

Real libraries often use $\lambda(n) = \operatorname{lcm}(p-1, q-1)$ (the **Carmichael function**) instead of $\varphi(n)$, and store extra values so decryption can work mod $p$ and mod $q$ separately and recombine with the **Chinese Remainder Theorem**, about four times faster.

> **Try It Yourself (6 mins):** (a) By hand, make a key from $p = 11$, $q = 17$, $e = 7$. Find $n$, $\varphi(n)$ and $d$. Check $d$ with `pow(7, -1, 160)`. (b) Why can't $e = 2$ ever work? (Hint: is $\varphi(n)$ even?) (c) Generate a 2048-bit pair and confirm `private[1] * e % ((p-1)*(q-1)) == 1` using the returned `p` and `q`.

---

### 22. Encryption, Decryption, and the Proof It Works

With keys in hand, encryption and decryption are one line each. The interesting part is *proving* decryption always gives back the original message, including the edge cases a quick argument misses.

#### By Hand

With the tiny key $(n, e, d) = (3233, 17, 2753)$, encrypt $m = 65$:

$$
c = 65^{17} \bmod 3233 = 2790, \qquad 2790^{2753} \bmod 3233 = 65.
$$

The first is a few minutes of repeated squaring by hand (Section 15); the second is a job for `pow`. Either way, the message comes back.

#### Turning Text Into Numbers

RSA works on integers $0 \le m < n$, so encode text as bytes, then bytes as one big integer:

```python
def encrypt(public, m):
    n, e = public
    assert 0 <= m < n, "message must be smaller than n"
    return pow(m, e, n)

def decrypt(private, c):
    n, d = private[0], private[1]
    return pow(c, d, n)

def text_to_int(s):  return int.from_bytes(s.encode("utf-8"), "big")
def int_to_text(m):  return m.to_bytes((m.bit_length() + 7) // 8, "big").decode("utf-8")

print(encrypt((3233, 17), 65), decrypt((3233, 2753), 2790))

m = text_to_int("Meet at the library at 6")
c = encrypt(public, m)
print(m < n, str(c)[:30] + "...")
print(int_to_text(decrypt(private, c)))
```

```text
2790 65
True 783165718341038269295757008793...
Meet at the library at 6
```

A 1024-bit key can hold up to 127 bytes per block. In practice nobody encrypts bulk data with RSA: it's slow and the message size is limited. Real systems use RSA (or, more often now, elliptic-curve or post-quantum key exchange) to agree on a random symmetric key, then encrypt the data with a fast symmetric cipher like AES. That's **hybrid encryption**, and it's what TLS does.

#### The Proof

**Theorem.** If $n = pq$ for distinct primes $p, q$, and $ed \equiv 1 \pmod{\varphi(n)}$, then $m^{ed} \equiv m \pmod n$ for *every* integer $m$.

Section 16's one-line argument used Euler's theorem, which needs $\gcd(m, n) = 1$. What if $m$ happens to be a multiple of $p$? It's astronomically unlikely, but a proof is a proof. So we work mod $p$ and mod $q$ separately.

**Proof.** Write $ed = 1 + k(p-1)(q-1)$ for some integer $k \ge 0$. First, mod $p$:

- If $p \mid m$: both $m^{ed}$ and $m$ are $\equiv 0 \pmod p$.
- If $p \nmid m$: by Fermat, $m^{p-1} \equiv 1$, so

$$
m^{ed} = m \cdot \left(m^{p-1}\right)^{k(q-1)} \equiv m \cdot 1 = m \pmod p.
$$

Either way, $p \mid m^{ed} - m$. The same argument with the roles swapped gives $q \mid m^{ed} - m$. Since $p$ and $q$ are distinct primes both dividing $m^{ed} - m$, their product $n$ divides it (unique factorization). So $m^{ed} \equiv m \pmod n$. $\blacksquare$

Notice the structure: proof by cases, Fermat, and the Fundamental Theorem of Arithmetic, all from Part 3. And it tells you something Section 6 cares about: since decryption undoes encryption on all of $\{0, \ldots, n-1\}$, encryption is a **bijection** on that set. No two messages ever encrypt to the same ciphertext.

Here's a brute-force check on the tiny key, the "two-column habit" from Section 2:

```python
n0, e0, d0 = 3233, 17, 2753
print(all(pow(pow(m, e0, n0), d0, n0) == m for m in range(n0)))
print(len({pow(m, e0, n0) for m in range(n0)}) == n0)     # bijection
```

```text
True
True
```

> **Try It Yourself (6 mins):** (a) With your hand-made key from Section 21's exercise ($n = 187$), encrypt $m = 88$ by hand using repeated squaring, then decrypt with `pow`. (b) Encrypt $m = 0$ and $m = 1$ with any key. What happens, and why is that a problem for textbook RSA? (c) Try encrypting a 200-byte string with the 1024-bit key and read the assertion error. How would you split it?

---

### 23. Signatures

Encryption gives secrecy. **Digital signatures** give something different and arguably more important: proof of who sent a message and that nobody changed it. Every software update, TLS certificate and Git-signed commit relies on them.

#### Running RSA Backwards

RSA's operations are symmetric: $(m^d)^e \equiv m$ just as $(m^e)^d \equiv m$. So Alice can **sign** with her private key and anyone can **verify** with her public key:

- **Sign:** hash the message to a number $h = H(M)$, then $s = h^d \bmod n$.
- **Verify:** compute $s^e \bmod n$ and check it equals $H(M)$.

Only someone with $d$ can produce an $s$ that verifies. Why hash first? Messages can be any length, and a hash compresses them to a fixed size below $n$. It also blocks some algebraic forgeries: textbook RSA without a hash lets an attacker multiply two valid signatures into a valid signature on the product of the messages (since $s_1 s_2 = (m_1 m_2)^d$).

```mermaid
sequenceDiagram
    participant A as Alice (has d)
    participant B as Bob (has Alice's n, e)
    A->>A: h = SHA-256(M) mod n
    A->>A: s = h^d mod n
    A->>B: message M and signature s
    B->>B: h1 = SHA-256(M) mod n
    B->>B: h2 = s^e mod n
    B->>B: accept only if h1 equals h2
```

*Figure 11. Signing and verifying. Bob never needs a secret; anyone with Alice's public key can check her signature.*

```python
import hashlib

def H(message, n):
    return int.from_bytes(hashlib.sha256(message).digest(), "big") % n

def sign(private, message):
    n, d = private[0], private[1]
    return pow(H(message, n), d, n)

def verify(public, message, signature):
    n, e = public
    return pow(signature, e, n) == H(message, n)

msg = b"Release v2.4.1, sha256 of tarball: 9f2c..."
sig = sign(private, msg)
print(verify(public, msg, sig))
print(verify(public, msg.replace(b"2.4.1", b"2.4.2"), sig))   # tampered message
print(verify(public, msg, sig + 1))                           # tampered signature
```

```text
True
False
False
```

Change one character of the message and the hash changes completely, so the old signature no longer matches. Change the signature and it no longer maps back to the hash.

#### What Signatures Do and Don't Prove

A valid signature proves that whoever holds $d$ signed exactly these bytes. It doesn't prove *who* holds $d$. That's the job of **certificates**: another party's signature on the statement "this public key belongs to example.com." Chains of these form the PKI behind every HTTPS padlock (the Cybersecurity Primer's Section 12). Blockchains use the same sign-and-verify idea with elliptic-curve keys, covered in the Pro Enough Guide to Digital Currencies.

Real RSA signatures use a randomized padding scheme called **RSA-PSS** rather than a bare hash; newer systems increasingly use elliptic-curve signatures like Ed25519, and post-quantum signatures like ML-DSA are being rolled out (Section 25).

> **Try It Yourself (5 mins):** (a) With the tiny key $(3233, 17, 2753)$ and no hash, sign $m_1 = 2$ and $m_2 = 3$. Multiply the signatures mod 3233 and verify the result as a signature on $6$. That's the forgery hashing prevents. (b) Sign a file's bytes (`open(path, "rb").read()`), change one byte, and confirm verification fails. (c) Why must verification use the *public* key, not the private one?

---

### 24. Breaking Tiny Keys

Now switch sides. You'll attack your own toy keys three ways: factoring a small modulus, exploiting deterministic encryption, and exploiting a tiny exponent. Each attack teaches what real RSA does to prevent it.

#### Attack 1: Factor $n$

Find $p$ and $q$, and you can recompute $\varphi(n)$ and $d$ exactly as the key owner did. The simplest method is **trial division**: try every odd number up to $\sqrt n$.

```python
def trial_factor(n):
    if n % 2 == 0:
        return 2, n // 2, 1
    f, steps = 3, 0
    while f * f <= n:
        steps += 1
        if n % f == 0:
            return f, n // f, steps
        f += 2
    return None

def crack(public):
    n, e = public
    p, q, steps = trial_factor(n)
    d = pow(e, -1, (p - 1) * (q - 1))
    return d, steps

rng = random.Random(7)
for bits in (24, 32, 40):
    pub, priv = generate_keypair(bits, rng=rng)
    d, steps = crack(pub)
    print(bits, "bit n:", d == priv[1], f"in {steps:,} trial divisions")
```

```text
24 bit n: True in 1,191 trial divisions
32 bit n: True in 26,846 trial divisions
40 bit n: True in 440,430 trial divisions
```

(The numbers depend on the random key; what matters is the trend.) Counting tells you the trend in advance: the smaller prime is about $\sqrt n$, and you try every other number up to it, so trial division takes about $\sqrt n / 2 = 2^{b/2 - 1}$ steps for a $b$-bit modulus. Every 2 extra bits of $n$ doubles the work. 40 bits: instant. 64 bits: a few billion steps, minutes in Python. 128 bits: $2^{63}$ steps, centuries.

Better algorithms exist. **Pollard's rho** finds a factor $p$ in about $\sqrt p \approx n^{1/4}$ steps using the birthday paradox from Section 19 (it waits for a collision mod $p$ in a pseudo-random sequence):

```python
def pollard_rho(n, seed=2):
    if n % 2 == 0:
        return 2
    x = y = seed
    c, d = 1, 1
    while d == 1:
        x = (x * x + c) % n          # tortoise: one step
        y = (y * y + c) % n          # hare: two steps
        y = (y * y + c) % n
        d = math.gcd(abs(x - y), n)  # a collision mod p shows up in the gcd
    return d if d != n else None

pub, priv = generate_keypair(64, rng=random.Random(11))
p = pollard_rho(pub[0])
print(p in (priv[2], priv[3]))
```

```text
True
```

That factors a 64-bit modulus in well under a second. Doubling the key size squares the work for both methods, which is the whole game: the defender's cost grows slowly with key size, the attacker's grows exponentially.

#### Attack 2: Guess the Message

Textbook RSA is **deterministic**: the same message always gives the same ciphertext. If the message space is small, no factoring is needed. Suppose an employee encrypts their vote, "yes" or "no," with the boss's public key:

```python
vote = encrypt(public, text_to_int("yes"))
for guess in ("yes", "no"):
    if encrypt(public, text_to_int(guess)) == vote:
        print("the vote was", guess)
```

```text
the vote was yes
```

The attacker just encrypts each possible message and compares. Counting says this attack costs one encryption per possible message, so it works whenever the message space is countable by computer: votes, PINs, salaries, short words. Real RSA encryption fixes this with **randomized padding (OAEP)**, which mixes fresh random bytes into every message so encrypting "yes" twice gives two unrelated ciphertexts.

#### Attack 3: Tiny Exponent, Tiny Message

With $e = 3$ and a short message, $m^3$ may be smaller than $n$, so the "mod $n$" never wraps around and the ciphertext is just $m^3$. Take an integer cube root and you're done. Padding fixes this too, by making every padded message nearly as large as $n$.

```python
from sympy import integer_nthroot
pub3, _ = generate_keypair(1024, e=3, rng=random.Random(5))
c = encrypt(pub3, text_to_int("hi"))
root, exact = integer_nthroot(c, 3)
print(exact, int_to_text(root))
```

```text
True hi
```

> [!NOTE]
> **The lesson of this section:** RSA's math is sound, but *textbook* RSA is not a secure encryption scheme. The real-world versions (RSA-OAEP for encryption, RSA-PSS for signatures) exist because of attacks like these. When a cryptographer says "don't roll your own," this is the kind of thing they mean.

> **Try It Yourself (8 mins):** (a) Time `crack` on 44-, 48- and 52-bit keys. Does each 4 extra bits multiply the time by about 4? (b) Use `pollard_rho` on 80-bit keys. How long does it take? (c) Factor $n = 3233$ by hand using trial division. How many divisions did you need? (d) If the boss's employees could also vote "abstain," how many encryptions would Attack 2 need?

---

### 25. Why Real Key Sizes Are Safe

You've broken 64-bit keys in seconds. Real RSA keys are 2048 or 3072 bits. Is that really safe, or just bigger? Counting, number theory and probability give you a satisfying answer, plus the honest caveats.

#### Counting the Brute-Force Cost

For a 2048-bit modulus, trial division needs about $2^{1023}$ steps. Suppose every one of the roughly $10^{80}$ atoms in the observable universe were a computer doing $10^{18}$ divisions per second, running for the age of the universe, about $4 \times 10^{17}$ seconds:

$$
10^{80} \cdot 10^{18} \cdot 4 \times 10^{17} \approx 4 \times 10^{115} \approx 2^{384}.
$$

That's nowhere close to $2^{1023}$. Pollard rho's $2^{512}$ is also far out of reach. Brute force is not the threat.

#### The Real Threat: Better Algorithms

The best known classical factoring method, the **General Number Field Sieve (GNFS)**, is much faster than brute force. Its running time grows *subexponentially*, roughly like $e^{c\,(\ln n)^{1/3} (\ln \ln n)^{2/3}}$. That's why key sizes are what they are. For decades the public record for factoring an RSA challenge number crept up slowly; **RSA-250** (829 bits) took an academic team roughly 2,700 CPU core-years in 2020. In 2026, GPU-accelerated GNFS broke the logjam: **RSA-260** (862 bits) fell in September, and weeks later **RSA-896** (896 bits) set the current record. Even that is far short of the 2048-bit keys in everyday use. Standards bodies translate GNFS cost into "bits of security," meaning the work of a brute-force search over that many bits:

| RSA modulus | Rough security strength | Status |
| :--- | :--- | :--- |
| 512 bits | very low | factored routinely; broken |
| 1024 bits | ~80 bits | considered breakable by well-funded attackers; retired |
| 2048 bits | ~112 bits | common minimum today |
| 3072 bits | ~128 bits | recommended for longer-term protection |
| 15360 bits | ~256 bits | rarely used: slow, enormous keys |

(These equivalences come from NIST key-management guidance, SP 800-57. Check the current edition before relying on them.) Notice the scaling: doubling the modulus from 1024 to 2048 bits adds only ~32 bits of security, because GNFS is so much better than brute force. That's why elliptic-curve cryptography, where the best known attacks still take about the square root of the number of possible keys, gets 128-bit security from 256-bit keys.

#### Could Someone Just List All the Primes?

No, and counting shows why. By the Prime Number Theorem, the number of 1024-bit primes is about

$$
\frac{2^{1024}}{1024 \ln 2} - \frac{2^{1023}}{1023 \ln 2} \approx \frac{2^{1023}}{710} \approx 2^{1013}.
$$

You can't store a table of $2^{1013}$ anything. And by the birthday bound, two honest key generators picking random 1024-bit primes collide after about $2^{506}$ keys, which will never happen. Unless the randomness is bad.

#### The Real-World Failure: Shared Primes

In 2012, researchers collected millions of public RSA keys from the internet and computed pairwise gcds of the moduli (with a clever batch algorithm). They found tens of thousands of keys, mostly on embedded devices like routers, that shared a prime factor with some other key, because the devices generated keys right after boot with too little randomness. If $n_1 = pq_1$ and $n_2 = pq_2$, then Euclid's algorithm, the fastest thing in Part 3, breaks both:

```python
rng = random.Random(42)
p_shared = random_prime(512, rng)
n1 = p_shared * random_prime(512, rng)
n2 = p_shared * random_prime(512, rng)
g = math.gcd(n1, n2)
print(g == p_shared, (n1 // g).bit_length())
```

```text
True 512
```

Two 1024-bit keys, factored in microseconds. The math was fine; the randomness wasn't. This is why Section 20's caution about `secrets` matters.

#### The Quantum Caveat

In 1994 Peter Shor found a quantum algorithm that factors integers in polynomial time. A large, error-corrected quantum computer running it would break RSA at any practical size (and elliptic-curve cryptography too). No such machine exists today, but data encrypted now could be recorded and decrypted later ("harvest now, decrypt later"), so the industry is migrating. NIST published its first post-quantum standards in August 2024: **ML-KEM** (FIPS 203) for key establishment and **ML-DSA** (FIPS 204) and **SLH-DSA** (FIPS 205) for signatures. NIST's transition plan (NIST IR 8547) schedules RSA and elliptic-curve public-key algorithms to be deprecated after 2030 and disallowed after 2035. Those dates can shift, so check the current guidance. The Cybersecurity Primer's Section 13 covers the shift in practice.

#### What You've Built, and What to Use Instead

You've now used every major idea from Parts 1–3: proof (RSA's correctness), Euclid and inverses (key generation), Fermat and Euler (why decryption works), fast exponentiation (making it practical), counting (brute-force cost, message-guessing), and probability (Miller–Rabin error, Pollard rho, prime collisions). That's the real lesson: cryptography isn't magic, it's discrete math with very large numbers.

For anything real, use a maintained library with modern defaults. In Python, the `cryptography` package provides RSA-OAEP, RSA-PSS, elliptic-curve keys and more, and its documentation explains which to choose. Better yet, use a high-level protocol (TLS, SSH, age, Signal) instead of assembling primitives yourself.

> **Try It Yourself (6 mins):** (a) Using the table, about how many times more work is breaking a 3072-bit key than a 2048-bit one? (Hint: 16 more bits of security.) (b) Make five 512-bit "device keys" where two accidentally share a prime, then find the pair by computing all 10 pairwise gcds. (c) Estimate how many 2048-bit RSA moduli exist (products of two 1024-bit primes) using the count above. Is it bigger or smaller than $2^{2000}$?

---

## Part 5: Algorithms and Graphs

### 26. Recursion and Recurrence Relations

A recursive function solves a problem by solving smaller copies of it. A **recurrence relation** describes the same thing with numbers: the cost (or value) for size $n$ in terms of smaller sizes. Solving the recurrence tells you how fast your recursive code runs.

#### Four Recurrences Worth Knowing

| Algorithm | Recurrence | Solution |
| :--- | :--- | :--- |
| Binary search | $T(n) = T(n/2) + 1$ | $\Theta(\log n)$ |
| Towers of Hanoi | $T(n) = 2T(n-1) + 1$, $T(1) = 1$ | $2^n - 1$ |
| Merge sort | $T(n) = 2T(n/2) + n$ | $\Theta(n \log n)$ |
| Naive Fibonacci | $T(n) = T(n-1) + T(n-2) + 1$ | $\Theta(\varphi^n)$, $\varphi \approx 1.618$ |

($\Theta$ means "grows exactly like, up to constants"; Section 27 defines it. And this $\varphi$ is the golden ratio, not Euler's totient; math reuses letters shamelessly.)

#### Method 1: Unroll and Spot the Pattern

Towers of Hanoi: move $n - 1$ disks out of the way, move the biggest, move $n - 1$ back on top. Unroll:

$$
\begin{aligned}
T(n) &= 2T(n-1) + 1 = 4T(n-2) + 2 + 1 \\
&= 8T(n-3) + 4 + 2 + 1 = \cdots \\
&= 2^{n-1}T(1) + 2^{n-2} + \cdots + 1 = 2^n - 1.
\end{aligned}
$$

"Spot the pattern" isn't a proof. To make it one, use Method 2.

#### Method 2: Guess, Then Prove by Induction

Claim $T(n) = 2^n - 1$. Base: $T(1) = 1 = 2^1 - 1$. Step: if $T(k) = 2^k - 1$, then $T(k+1) = 2(2^k - 1) + 1 = 2^{k+1} - 1$. Done. Unrolling finds the formula; induction certifies it. (With 64 disks at one move per second, that's $2^{64} - 1$ seconds, about 585 billion years.)

#### Method 3: Linear Recurrences and the Characteristic Equation

Fibonacci, $F_n = F_{n-1} + F_{n-2}$ with $F_0 = 0, F_1 = 1$, is a **linear homogeneous recurrence**. Guess $F_n = r^n$: then $r^2 = r + 1$, the **characteristic equation**, with roots $r = (1 \pm \sqrt 5)/2$. Combine them to fit $F_0$ and $F_1$ and you get Binet's formula:

$$
F_n = \frac{\varphi^n - \psi^n}{\sqrt 5}, \qquad \varphi = \frac{1 + \sqrt 5}{2},\ \psi = \frac{1 - \sqrt 5}{2}.
$$

Since $\lvert \psi \rvert < 1$, $F_n$ is just $\varphi^n / \sqrt 5$ rounded. Fibonacci numbers grow exponentially, and so does the naive recursive function that computes them, because it recomputes the same subproblems over and over. **Memoization** (caching results) turns it linear, which is the seed idea of **dynamic programming**:

```python
from functools import lru_cache
import sympy as sp

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(90))                          # instant with the cache; hopeless without

n = sp.symbols("n", integer=True)
F = sp.Function("F")
print(sp.rsolve(F(n) - 2*F(n-1) - 1, F(n), {F(1): 1}))   # Hanoi
```

```text
2880067194370816120
2**n - 1
```

#### Method 4: The Master Theorem (Lightly)

Divide-and-conquer algorithms split a problem of size $n$ into $a$ subproblems of size $n/b$ and do $f(n)$ extra work to split and combine: $T(n) = aT(n/b) + f(n)$. Picture the **recursion tree**: level $i$ has $a^i$ subproblems of size $n/b^i$, and there are $\log_b n$ levels. The question is where the work concentrates. Compare $f(n)$ with $n^{\log_b a}$ (the number of leaves):

| Case | If $f(n)$ is | Then $T(n)$ is | Example |
| :--- | :--- | :--- | :--- |
| Leaves dominate | smaller than $n^{\log_b a}$ by a polynomial factor | $\Theta(n^{\log_b a})$ | Karatsuba: $3T(n/2) + n \to n^{1.585}$ |
| Balanced | $\Theta(n^{\log_b a})$ | $\Theta(n^{\log_b a} \log n)$ | merge sort: $2T(n/2) + n \to n \log n$ |
| Root dominates | larger by a polynomial factor (plus a regularity condition) | $\Theta(f(n))$ | $2T(n/2) + n^2 \to n^2$ |

Binary search is the balanced case with $a = 1$, $b = 2$, $f(n) = 1 = n^0$: $\Theta(\log n)$. That's the engineer's version; the precise statement and proof are in any algorithms text (Appendix C), and recurrences that don't fit the form need the tree or the Akra–Bazzi generalization.

> **Try It Yourself (8 mins):** (a) Unroll $T(n) = T(n-1) + n$, $T(0) = 0$, and prove your formula by induction. Which loop has this cost? (b) Use the master theorem on $T(n) = 4T(n/2) + n$ and $T(n) = 8T(n/2) + n^3$. (c) Remove `@lru_cache` and time `fib(30)` and `fib(32)`. Is the ratio close to $\varphi^2 \approx 2.6$? (d) Check (a) with `sympy.rsolve`.

---

### 27. Asymptotic Notation and Algorithm Analysis

"How fast is it?" depends on the machine, the language and the input. Asymptotic notation strips all that away and asks the question that survives: **how does the cost grow as the input grows?** That's what decides whether code that's fine on your laptop dies in production.

#### The Definitions

All three are quantifier statements from Section 4:

- $f(n) = O(g(n))$ ("big-O," an upper bound) if there exist constants $c > 0$ and $n_0$ such that $f(n) \le c \cdot g(n)$ for all $n \ge n_0$.
- $f(n) = \Omega(g(n))$ (a lower bound) if there exist $c > 0$ and $n_0$ with $f(n) \ge c \cdot g(n)$ for all $n \ge n_0$.
- $f(n) = \Theta(g(n))$ (a tight bound) if both hold.

The "there exist constants, then for all large $n$" order is exactly Section 4's lesson: one $c$ must work for every large $n$. In practice "big-O" is often used loosely to mean $\Theta$.

**Worked example:** show $3n^2 + 10n + 5 = O(n^2)$. For $n \ge 1$, $10n \le 10n^2$ and $5 \le 5n^2$, so $3n^2 + 10n + 5 \le 18n^2$. Take $c = 18$, $n_0 = 1$. The lower-order terms and constants vanish; only the dominant term matters.

#### The Growth Ladder

![Growth of log n, n, n log n, n squared and 2 to the n on a log scale for n from 1 to 64; 2 to the n shoots past the rest almost immediately](figures/growth_rates.svg)

*Figure 12. Common growth rates on a log scale. By $n = 64$, $2^n$ is about $1.8 \times 10^{19}$ while $n^2$ is 4,096.*

| Class | Name | Typical example | $n = 10^6$, at $10^9$ steps/s |
| :--- | :--- | :--- | :--- |
| $O(1)$ | constant | dict lookup, array index | instant |
| $O(\log n)$ | logarithmic | binary search | instant |
| $O(n)$ | linear | scan a list | 1 ms |
| $O(n \log n)$ | linearithmic | good sorting | 20 ms |
| $O(n^2)$ | quadratic | all pairs, naive dedupe | 17 minutes |
| $O(2^n)$ | exponential | all subsets | never |

The jump from $n \log n$ to $n^2$ is where real systems fall over. A "check every pair" loop that's fine for 1,000 users is a 17-minute request for a million.

#### Analyzing Code

Rules of thumb: sequential blocks add; nested loops multiply; a loop that halves its range each time is $O(\log n)$; a recursive call needs a recurrence (Section 26). And know your data structures: `x in some_list` is $O(n)$, `x in some_set` is $O(1)$ on average (thanks to hashing, Section 19).

```python
import time

def has_duplicate_pairs(xs):            # O(n^2): compare every pair
    return any(xs[i] == xs[j] for i in range(len(xs)) for j in range(i + 1, len(xs)))

def has_duplicate_set(xs):              # O(n): one pass with a set
    seen = set()
    for x in xs:
        if x in seen:
            return True
        seen.add(x)
    return False

for n in (1000, 2000, 4000):
    xs = list(range(n))                 # no duplicates: worst case
    t = time.perf_counter(); has_duplicate_pairs(xs); a = time.perf_counter() - t
    t = time.perf_counter(); has_duplicate_set(xs);   b = time.perf_counter() - t
    print(f"n={n}: pairs {a:.3f}s  set {b:.5f}s")
```

Run it and you'll see the pairs time roughly quadruple each time $n$ doubles, while the set time roughly doubles. That ratio test, doubling $n$ and watching the time, is the fastest way to check an algorithm's growth empirically.

**Honest caveats:** constants matter at small sizes (real sorts switch to insertion sort for short runs); worst, average and amortized cost differ (hash lookups are $O(1)$ on average, list appends $O(1)$ amortized); and memory and cache behavior have their own big-O.

> **Try It Yourself (8 mins):** (a) Prove $n \log_2 n = O(n^2)$ and that $n^2 \ne O(n \log n)$. (b) Give the big-O of a loop `i = n; while i > 1: i //= 3`. (c) What's the complexity of `for i in range(n): for j in range(i, n): ...`? (Section 10's Gauss sum.) (d) Run the timing code and confirm the doubling ratios.

---

### 28. Graphs: Vocabulary and Representations

A **graph** is a set of **vertices** (nodes) and a set of **edges** connecting pairs of them. That's Euler's abstraction from Section 1: forget the geography, keep the connections. Road maps, social networks, the internet, dependency trees, state machines and Git histories are all graphs, so the algorithms in the next four sections apply to all of them.

#### Vocabulary

- **Undirected** edges go both ways (friendship); **directed** edges have an arrow (follows, depends on). A directed graph is a **digraph**.
- **Weighted** graphs put a number on each edge: distance, time, cost, bandwidth.
- The **degree** of a vertex is how many edges touch it (in- and out-degree for digraphs).
- A **path** is a sequence of vertices joined by edges; a **cycle** is a path that returns to its start. A graph with no cycles is **acyclic**; a directed acyclic graph is a **DAG** (the Hasse diagram and dependency graph in Section 7 are DAGs).
- A graph is **connected** if there's a path between every pair of vertices.

#### The Campus Map

Here's the graph for this part's running thread. Vertices are campus buildings; edges are walking paths, weighted by minutes.

![A weighted graph of eight campus buildings: Dorm, Cafe, Quad, Library, Lab, Gym, Stadium and Bus stop, joined by twelve paths labeled with walking times in minutes](figures/campus_map.svg)

*Figure 13. The campus map. Twelve walking paths among eight buildings, labeled with minutes.*

#### The Handshake Lemma

**Claim.** In any undirected graph, the degrees add up to twice the number of edges: $\sum_v \deg(v) = 2\lvert E \rvert$.

**Proof.** Each edge has two ends and adds 1 to the degree of each. $\blacksquare$

A corollary you'll need in Section 32: the number of odd-degree vertices is always even (since the total is even). On the campus map, the degrees sum to 24 and there are 12 edges.

#### Representing a Graph in Code

| Representation | Space | "Is u–v an edge?" | "List u's neighbors" | Best for |
| :--- | :--- | :--- | :--- | :--- |
| Adjacency matrix | $O(V^2)$ | $O(1)$ | $O(V)$ | dense graphs, matrix math |
| Adjacency list | $O(V + E)$ | $O(\deg u)$ | $O(\deg u)$ | most real graphs (sparse) |
| Edge list | $O(E)$ | $O(E)$ | $O(E)$ | input files, Kruskal's algorithm |

Most real graphs are sparse (each vertex has a few neighbors, not millions), so adjacency lists win. In Python, a dict of dicts is perfect:

```python
from collections import defaultdict

EDGES = [
    ("Dorm", "Cafe", 4), ("Dorm", "Gym", 3), ("Cafe", "Quad", 3), ("Gym", "Quad", 6),
    ("Gym", "Stadium", 7), ("Quad", "Library", 4), ("Quad", "Stadium", 5),
    ("Library", "Lab", 3), ("Stadium", "Bus", 4), ("Lab", "Bus", 6),
    ("Library", "Bus", 9), ("Cafe", "Library", 8),
]

campus = defaultdict(dict)
for u, v, w in EDGES:
    campus[u][v] = w            # undirected: store both directions
    campus[v][u] = w

print(campus["Quad"])
print(sum(len(nbrs) for nbrs in campus.values()), "=", 2 * len(EDGES))
```

```text
{'Cafe': 3, 'Gym': 6, 'Library': 4, 'Stadium': 5}
24 = 24
```

For serious graph work in Python, the **NetworkX** library has all of this and hundreds of algorithms built in. Write the basic ones yourself first so you know what NetworkX is doing.

> **Try It Yourself (6 mins):** (a) List each building's degree from Figure 13 and check the handshake lemma by hand. (b) Write the adjacency matrix for just Dorm, Cafe, Gym and Quad. (c) Can a graph have exactly three vertices of odd degree? Why not? (d) Add a directed version: make `deps` from Section 7 a dict of sets and compute each package's in-degree.

---

### 29. Breadth-First and Depth-First Search

Almost every graph algorithm is built on one of two ways to explore a graph. **Breadth-first search (BFS)** fans out in rings, like a ripple. **Depth-first search (DFS)** charges down one path as far as it can, then backtracks, like exploring a maze with one hand on the wall.

#### BFS: Fewest Hops

BFS visits the start, then all its neighbors, then all *their* unvisited neighbors, and so on, using a **queue** (first in, first out). Because it explores in order of distance, the first time it reaches a vertex is by a path with the **fewest edges**. That's how a network finds the fewest-hops route, how a social network computes "degrees of separation," and how a puzzle solver finds the shortest solution.

```python
from collections import deque

def bfs_path(graph, start, goal):
    parent = {start: None}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        if u == goal:
            path = []
            while u is not None:          # walk the parent links back
                path.append(u)
                u = parent[u]
            return path[::-1]
        for v in graph[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    return None

print(bfs_path(campus, "Dorm", "Lab"))
```

```text
['Dorm', 'Cafe', 'Library', 'Lab']
```

Three hops, the fewest possible. But BFS ignores weights: that route takes $4 + 8 + 3 = 15$ minutes. Section 30 finds the *fastest* route.

#### DFS: Go Deep, Then Backtrack

DFS uses a **stack** (last in, first out), or equivalently recursion. It's the natural tool for questions about structure: is the graph connected, does it have a cycle, what's a valid build order?

```python
def dfs(graph, u, seen=None):
    seen = seen if seen is not None else []
    seen.append(u)
    for v in graph[u]:
        if v not in seen:
            dfs(graph, v, seen)
    return seen

print(dfs(campus, "Dorm"))
```

```text
['Dorm', 'Cafe', 'Quad', 'Gym', 'Stadium', 'Bus', 'Lab', 'Library']
```

(Using a list for `seen` keeps the visiting order readable; for big graphs use a set, since `v not in seen` on a list is $O(n)$.)

#### What They're Used For

- **Connected components:** run DFS or BFS from each unvisited vertex; each run collects one component. These are the equivalence classes of "is reachable from" (Section 7).
- **Cycle detection and topological sort:** in a digraph, DFS finds a cycle when it reaches a vertex still on its current path. Listing vertices in reverse order of finishing gives a topological order, which is what `graphlib` did in Section 7.
- **Web crawlers, garbage collectors, flood fill in paint programs, maze solving:** all BFS or DFS.

Both run in $O(V + E)$ time with adjacency lists: each vertex is visited once and each edge examined a constant number of times.

```mermaid
flowchart LR
    S["Start"] --> Q{"Need fewest hops?"}
    Q -->|yes| B["BFS (queue)"]
    Q -->|no| W{"Edges weighted?"}
    W -->|"yes, non-negative"| D["Dijkstra (Section 30)"]
    W -->|no| T{"Structure question?"}
    T -->|"cycles, order, components"| F["DFS (stack or recursion)"]
```

*Figure 14. Picking a traversal.*

> **Try It Yourself (6 mins):** (a) By hand, run BFS from Gym and list the vertices in the order they leave the queue. (b) Modify `bfs_path` to return the number of hops to *every* building from Dorm. (c) Remove the paths Quad–Library, Cafe–Library and Stadium–Bus, then write a function that counts connected components. (d) Use `TopologicalSorter` on a cyclic `deps` and catch the `CycleError`.

---

### 30. Shortest Paths: Dijkstra's Algorithm

You want the fastest walk from the Dorm to the Lab, not the fewest paths. In 1956 Edsger Dijkstra worked out how in about twenty minutes, by his own account without pencil and paper; his algorithm now runs inside every mapping app and many network routing protocols.

#### The Idea

Keep a tentative distance for every vertex, starting at 0 for the source and $\infty$ for the rest. Repeatedly pick the unfinished vertex with the smallest tentative distance, mark it finished, and **relax** its edges: if going through it gives a neighbor a shorter distance, update the neighbor.

Why is the smallest tentative distance final? Because all weights are non-negative: any other route to that vertex would have to leave the finished region through some unfinished vertex that's already at least as far, and the rest of the route can only add. That's the proof sketch; it's an induction on the number of finished vertices, and it's exactly where **negative weights break Dijkstra** (a later edge could reduce the total).

#### Worked Example

From Dorm, the first few steps:

| Step | Finish | Distance | Updates |
| :--- | :--- | :---: | :--- |
| 1 | Dorm | 0 | Cafe 4, Gym 3 |
| 2 | Gym | 3 | Quad 9, Stadium 10 |
| 3 | Cafe | 4 | Quad 7 (better than 9), Library 12 |
| 4 | Quad | 7 | Library 11 (better than 12), Stadium stays 10 |
| 5 | Stadium | 10 | Bus 14 |
| 6 | Library | 11 | Lab 14 |

Then Bus and Lab both finish at 14 minutes; the Lab's route, read back through the parent links, is Dorm → Cafe → Quad → Library → Lab.

#### The Code

A **priority queue** (Python's `heapq`) hands back the smallest tentative distance quickly:

```python
import heapq

def dijkstra(graph, source):
    dist = {source: 0}
    parent = {source: None}
    heap = [(0, source)]
    done = set()
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:
            continue                       # stale heap entry
        done.add(u)
        for v, w in graph[u].items():
            if v not in done and d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (d + w, v))
    return dist, parent

def route(parent, goal):
    path = []
    while goal is not None:
        path.append(goal)
        goal = parent[goal]
    return path[::-1]

dist, parent = dijkstra(campus, "Dorm")
print(dist["Lab"], route(parent, "Lab"))
print(sorted(dist.items(), key=lambda kv: kv[1]))
```

```text
14 ['Dorm', 'Cafe', 'Quad', 'Library', 'Lab']
[('Dorm', 0), ('Gym', 3), ('Cafe', 4), ('Quad', 7), ('Stadium', 10), ('Library', 11), ('Bus', 14), ('Lab', 14)]
```

![The campus map drawn twice: on top, the 14-minute Dorm to Lab route highlighted in red; below, the seven edges of the minimum spanning tree highlighted in red](figures/campus_paths.svg)

*Figure 15. Top: Dijkstra's fastest Dorm → Lab route (14 minutes), not the fewest-hops route BFS found (15 minutes). Bottom: the minimum spanning tree from Section 31.*

With a binary heap, Dijkstra runs in $O((V + E)\log V)$.

Relatives worth knowing by name: **Bellman–Ford** handles negative weights in $O(VE)$; **A\*** adds a distance-to-goal heuristic and powers games and map apps; **Floyd–Warshall** computes all-pairs distances in $O(V^3)$.

> **Try It Yourself (8 mins):** (a) Finish the hand table above through Bus and Lab, and confirm the code's distances. (b) The Cafe–Quad path closes for construction. Delete it from `campus` and rerun. What's the new fastest route to the Lab? (c) Give a three-vertex graph with one negative edge where Dijkstra returns the wrong distance. (d) Change `dijkstra` to stop early as soon as the goal is popped.

---

### 31. Trees and Spanning Trees

A **tree** is a connected graph with no cycles. File systems, HTML documents, parse trees, organization charts, decision trees and the routes Dijkstra builds are all trees. They're the simplest connected graphs, and they have a lot of tidy properties.

#### Equivalent Definitions

For a graph with $n$ vertices, these are all equivalent (each implies the others):

1. It's connected and has no cycles.
2. It's connected and has exactly $n - 1$ edges.
3. It has no cycles and exactly $n - 1$ edges.
4. Between any two vertices there's exactly one path.

Number 2 is the one engineers use: "connected with $n - 1$ edges" is a quick tree test. The proof that a tree has $n - 1$ edges is a nice induction: every finite tree with at least 2 vertices has a **leaf** (a vertex of degree 1: start anywhere and walk without repeating, and you must get stuck somewhere); remove the leaf and its edge, apply the hypothesis to the smaller tree, and add one back.

A **rooted tree** picks one vertex as the root, which gives every other vertex a parent. A **binary tree** gives each vertex at most two children. A complete binary tree of height $h$ has up to $2^{h+1} - 1$ vertices (Section 10's exercise again), so a balanced binary search tree on $n$ keys has height about $\log_2 n$, which is why lookups are $O(\log n)$.

#### Minimum Spanning Trees

A **spanning tree** of a connected graph is a tree that uses all its vertices and some of its edges. A **minimum spanning tree (MST)** is one with the smallest total weight. Scenario: the campus needs to plow snow off enough paths that every building is reachable from every other, with the least total path to plow. Or: connect buildings with the least fiber. That's an MST.

**Kruskal's algorithm** is greedy: sort the edges by weight, and add each one unless it would create a cycle. Detecting "would create a cycle" means "are both ends already in the same component?", an equivalence-class question, answered fast by a **union-find** (disjoint-set) structure:

```python
def kruskal(vertices, edges):
    parent = {v: v for v in vertices}
    def find(v):                          # root of v's component
        while parent[v] != v:
            parent[v] = parent[parent[v]] # path halving keeps trees shallow
            v = parent[v]
        return v
    tree = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:                      # different components: no cycle
            parent[ru] = rv
            tree.append((u, v, w))
    return tree

mst = kruskal(campus.keys(), EDGES)
print(len(mst), "edges, total", sum(w for _, _, w in mst), "minutes")
print(mst)
```

```text
7 edges, total 26 minutes
[('Dorm', 'Gym', 3), ('Cafe', 'Quad', 3), ('Library', 'Lab', 3), ('Dorm', 'Cafe', 4), ('Quad', 'Library', 4), ('Stadium', 'Bus', 4), ('Quad', 'Stadium', 5)]
```

Eight buildings, seven edges, exactly as the tree theorem demands (Figure 15, bottom). Why does greedy work? The **cut property**: for any split of the vertices into two groups, the lightest edge crossing the split belongs to some MST. Every edge Kruskal adds is the lightest edge leaving its component, so it's always safe. (Greedy algorithms are usually wrong; MST is the famous case where greed provably wins.)

**Prim's algorithm** is the alternative: grow one tree from a start vertex, always adding the cheapest edge leaving it, using a heap like Dijkstra. Both run in $O(E \log V)$.

Note that the MST and the shortest-path tree are different things: the MST minimizes *total* edge weight, not the distance from any one building. The MST route from Dorm to Lab is the same 14 minutes here, but Dorm to Bus in the MST takes $4 + 3 + 5 + 4 = 16$ minutes while Dijkstra found 14 via the Gym and Stadium.

> **Try It Yourself (6 mins):** (a) Run Kruskal by hand on the campus edges, writing down which edges are rejected and why. (b) Prove that adding any edge to a tree creates exactly one cycle. (c) How many edges does a spanning tree of a connected graph with 1,000 vertices have? (d) Change Lab–Bus to weight 2 and recompute the MST. Which edge leaves the tree?

---

### 32. Coloring, Euler Paths, and Hamilton Paths

Our last graph topics are three classic problems that look alike and turn out to be wildly different in difficulty. One has a perfect, fast answer that Euler found in 1736. The other two are among the hardest problems known.

#### Graph Coloring and Scheduling

A **coloring** gives each vertex a color so that no edge joins two vertices of the same color. The fewest colors needed is the **chromatic number**. Coloring is scheduling in disguise: make each exam a vertex, join two exams if a student takes both, and colors become time slots with no conflicts. Compilers use the same idea for **register allocation** (variables alive at the same time can't share a register).

Finding the chromatic number is hard in general (Section 34), but a **greedy coloring** (give each vertex the smallest color not used by its neighbors) is fast and often good enough, and never uses more than (maximum degree + 1) colors:

```python
def greedy_coloring(graph):
    color = {}
    for u in sorted(graph, key=lambda v: -len(graph[v])):   # busiest first
        used = {color[v] for v in graph[u] if v in color}
        color[u] = next(c for c in range(len(graph)) if c not in used)
    return color

print(greedy_coloring(campus))
```

```text
{'Quad': 0, 'Library': 1, 'Cafe': 2, 'Gym': 1, 'Stadium': 2, 'Bus': 0, 'Dorm': 0, 'Lab': 2}
```

Three colors for the campus. (It has triangles, like Cafe–Quad–Library, so it can't be done with two.) Planar maps, those you can draw without crossings, never need more than four: the **Four Color Theorem**, proved by Appel and Haken in 1976 with a large computer-checked case analysis, the first major theorem to need one.

#### The Tournament Thread

Six teams must each play each other once, with every team playing once per round. How many rounds, and who plays whom? Make each team a vertex and each game an edge: that's the **complete graph** $K_6$, with $\binom{6}{2} = 15$ edges. A round is a set of 3 games with no team repeated, so we need to color the *edges* so that no two edges at the same vertex share a color. Each team has 5 games, so at least 5 rounds are needed, and the **circle method** achieves 5: fix one team, rotate the others one seat each round.

![Six teams A to F on a circle, with all fifteen games drawn as lines colored by round; each team touches exactly one line of each color](figures/tournament.svg)

*Figure 16. A 5-round schedule for 6 teams as an edge coloring of $K_6$. Each color is one round; no team has two games of the same color.*

```python
def round_robin(teams):
    t = list(teams)
    rounds = []
    for _ in range(len(t) - 1):
        rounds.append([(t[i], t[-1 - i]) for i in range(len(t) // 2)])
        t = [t[0]] + [t[-1]] + t[1:-1]      # fix t[0], rotate the rest
    return rounds

for r, games in enumerate(round_robin("ABCDEF"), 1):
    print(r, games)
```

```text
1 [('A', 'F'), ('B', 'E'), ('C', 'D')]
2 [('A', 'E'), ('F', 'D'), ('B', 'C')]
3 [('A', 'D'), ('E', 'C'), ('F', 'B')]
4 [('A', 'C'), ('D', 'B'), ('E', 'F')]
5 [('A', 'B'), ('C', 'F'), ('D', 'E')]
```

With an odd number of teams, add a dummy "bye" team.

#### Euler Paths: Every Edge Once

An **Euler path** uses every edge exactly once; an **Euler circuit** also ends where it started. Euler's theorem gives a complete answer:

**Theorem (Euler, 1736).** A connected graph has an Euler circuit if and only if every vertex has even degree, and an Euler path (not a circuit) if and only if exactly two vertices have odd degree; the path must start at one and end at the other.

Why even degree is necessary: every time the walk passes through a vertex, it uses one edge in and one edge out. (Sufficiency takes a little more work: build a circuit, and splice in detours through unused edges.) Königsberg's four land masses had degrees 5, 3, 3 and 3, which you counted in Section 1's exercise. Four odd vertices: no Euler path. Problem solved for good, in one line, by counting.

The campus map has odd-degree vertices Cafe, Gym, Stadium and Bus, so a snowplow can't cover every path exactly once. (The "Chinese postman" problem asks for the shortest route that covers every edge, repeating some; it's solvable efficiently too.)

#### Hamilton Paths: Every Vertex Once

A **Hamilton path** visits every *vertex* exactly once. It sounds almost identical to the Euler problem, but no one knows a fast algorithm for it, and Section 34 explains why most computer scientists believe none exists. Its weighted cousin, the **Traveling Salesperson Problem** (shortest tour visiting every vertex), is the textbook hard optimization problem; in practice it's attacked with heuristics and clever solvers that work well on real instances.

> **Try It Yourself (8 mins):** (a) Check Euler's condition for $K_5$ and $K_6$. Which has an Euler circuit? (b) Find a Hamilton path on the campus map by hand, starting at the Gym. (c) Write a brute-force Hamilton path finder with `itertools.permutations` and run it on the campus. How many permutations does it try in the worst case? (d) Schedule a round robin for 7 teams by adding a bye.

---

## Part 6: Machines and Limits

### 33. Finite Automata and Regular Expressions

Every time you write a regular expression, a library turns it into a little machine with a fixed number of states. That machine, the **finite automaton**, is the simplest model of computation, and it's everywhere: lexers in compilers, protocol handlers, input validation, vending machines and traffic lights.

#### Deterministic Finite Automata

A **DFA** has a finite set of states, a start state, some **accepting** states, and a **transition function**: for each state and input symbol, exactly one next state. It reads its input one symbol at a time, follows transitions, and accepts if it ends in an accepting state. It has no memory beyond which state it's in.

**Example:** accept binary numbers divisible by 3. Track the remainder so far. Reading bit $b$ after remainder $r$ makes the number $2 \cdot (\text{old}) + b$, so the new remainder is $(2r + b) \bmod 3$ (Section 15's arithmetic). Three states, one per remainder:

```mermaid
flowchart LR
    S(("start")) --> R0
    R0(("r0 accept")) -->|0| R0
    R0 -->|1| R1(("r1"))
    R1 -->|0| R2(("r2"))
    R1 -->|1| R0
    R2 -->|0| R1
    R2 -->|1| R2
```

*Figure 17. A DFA that accepts binary numbers divisible by 3. State $r_k$ means "the bits so far have remainder $k$."*

```python
DELTA = {(r, b): (2 * r + b) % 3 for r in range(3) for b in (0, 1)}

def accepts(bits):
    state = 0
    for ch in bits:
        state = DELTA[(state, int(ch))]
    return state == 0

print([n for n in range(20) if accepts(bin(n)[2:])])
```

```text
[0, 3, 6, 9, 12, 15, 18]
```

A **nondeterministic** automaton (NFA) may have several possible moves, or none, and accepts if *any* choice leads to acceptance. NFAs are easier to design, but they're no more powerful: the **subset construction** turns any NFA into a DFA whose states are sets of NFA states (possibly $2^n$ of them, the power set again).

#### Regular Expressions

A **regular expression** describes a set of strings (a **language**) using three operations: concatenation ($ab$), alternation ($a \mid b$), and repetition ($a^*$, zero or more). Kleene's theorem (1950s) says regular expressions and finite automata describe exactly the same languages, the **regular languages**. Regex engines compile your pattern into an automaton. Even the divisible-by-3 machine has a regex:

```python
import re
div3 = re.compile(r"^(0|1(01*0)*1)*$")
print(all(bool(div3.match(bin(n)[2:])) == (n % 3 == 0) for n in range(1, 2000)))
```

```text
True
```

#### What Regular Expressions Can't Do

A DFA with $k$ states can't count past $k$. Take the language of balanced parentheses. Feed a DFA $k + 1$ opening parentheses: by the **pigeonhole principle** (Section 18), two different prefixes $(^i$ and $(^j$ end in the same state. Then $(^i)^i$ and $(^j)^i$ end in the same state too, but only one should be accepted. Contradiction: no DFA, and so no true regular expression, matches balanced parentheses. (That argument, generalized, is the **pumping lemma**.) That's why you can't parse HTML or JSON with a regex alone; you need a parser built on a **context-free grammar**, which adds a stack.

> [!CAUTION]
> **Backtracking regexes can explode.** Python's `re`, like most modern engines, adds features (backreferences, lookarounds) beyond true regular expressions and matches by backtracking rather than by running a DFA. A pattern like `^(a+)+$` on the input `"a" * 30 + "b"` tries an exponential number of ways to split the `a`s before failing. Attackers use this for **ReDoS** (regular expression denial of service). Avoid nested quantifiers, and for untrusted input consider an engine with linear-time guarantees, such as Google's RE2.

> **Try It Yourself (8 mins):** (a) Draw a DFA for binary strings with an even number of 1s. (b) Extend `DELTA` to accept decimal strings divisible by 7 (the new remainder is $(10r + d) \bmod 7$). (c) Write a regex for identifiers: a letter or underscore followed by letters, digits or underscores, and test it with `re.fullmatch`. (d) Time `re.match(r"^(a+)+$", "a" * n + "b")` for $n = 18, 20, 22$ and watch the growth.

---

### 34. A Glimpse of Computability and Complexity

Some problems are hard because we haven't found a clever algorithm yet. Others are provably impossible for *any* algorithm on *any* computer. Knowing the difference saves you from trying to build the impossible, and it's one of the most beautiful ideas in all of math.

#### Turing Machines

In 1936 Alan Turing proposed a model of computation: a finite automaton plus an unlimited tape it can read, write and move along. That small addition (unbounded memory) gives it the full power of every real programming language; anything Python can compute, a Turing machine can, and vice versa. The **Church–Turing thesis** says this model captures everything we'd call an algorithm.

```mermaid
flowchart LR
    A["Finite automata: regular expressions"] --> B["Pushdown automata: grammars, parsers"]
    B --> C["Turing machines: every algorithm"]
    C --> D["Beyond: undecidable problems"]
```

*Figure 18. A ladder of machine power. Each level can recognize everything the one before it can, and more.*

#### The Halting Problem

Can you write a function `halts(program, input)` that always answers correctly whether `program` eventually stops on `input`? It would be wonderful: perfect infinite-loop detection. Turing proved it can't exist.

**Proof sketch (contradiction plus self-reference).** Suppose `halts` exists. Build:

```python
def trouble(program):         # a thought experiment: halts() can't really exist
    if halts(program, program):
        while True:           # loop forever
            pass
    else:
        return                # halt
```

Now ask: does `trouble(trouble)` halt? If `halts` says yes, `trouble` loops forever. If `halts` says no, `trouble` halts immediately. Either way `halts` was wrong. So no such function exists. $\blacksquare$

This is Russell's paradox from Section 5, wearing a programmer's hat. A consequence (Rice's theorem) is that *every* non-trivial question about what a program does, such as "does it ever access the network?" or "is it equivalent to this other program?", is undecidable in general. That's why static analyzers, linters and antivirus tools must approximate: they either miss some cases or flag false alarms. It's a theorem, not laziness.

#### P, NP, and Why Some Problems Are Hard

Among solvable problems, some are fast and some seem not to be:

- **P** is the class of problems solvable in polynomial time ($O(n^k)$ for some fixed $k$): sorting, shortest paths, MST, Euler circuits, gcd.
- **NP** is the class whose *solutions can be checked* in polynomial time: given a proposed Hamilton path, a coloring or a satisfying assignment, it's easy to verify.
- A problem is **NP-complete** if it's in NP and every NP problem reduces to it. Stephen Cook (1971) and Leonid Levin independently showed SAT (Section 3) is NP-complete; Richard Karp then showed many more are, including Hamilton path, graph coloring with 3 or more colors, and TSP's decision version.

Whether **P = NP**, whether every easily checked problem is also easily solved, is the biggest open question in computer science, with a million-dollar Clay Mathematics Institute prize attached. Most researchers believe P ≠ NP. In practice, "this is NP-complete" means: don't expect an exact fast algorithm for all inputs; use heuristics, approximations, special structure, or a SAT/ILP solver that's fast on real instances.

Interestingly, factoring (Part 4) is in NP but isn't known to be NP-complete, and it's also not known to be outside P. RSA's security rests on an unproven belief that it's hard, backed by decades of failed attempts. That's a humbling place to finish a security story.

> **Try It Yourself (5 mins):** (a) Explain in two sentences why checking a proposed 3-coloring of a graph is fast. (b) Your teammate proposes a CI step that rejects any commit containing an infinite loop. What do you tell them, and what could they build instead? (c) Euler path is in P and Hamilton path is NP-complete. Which features of the problems make the difference?

---

### 35. My Answer Is Wrong, Now What?

Every discrete-math mistake falls into a short list of families, and each has a quick test. When an answer looks off, or your proof feels too easy, or your code and your hand solution disagree, work down this list.

#### The Playbook

| Symptom | Likely cause | Quick test |
| :--- | :--- | :--- |
| Count is off by one | fencepost error: $n$ posts, $n - 1$ gaps; inclusive vs. exclusive ranges | try $n = 1, 2, 3$ by hand and list them |
| Count is too big by a factor | counted ordered arrangements when order doesn't matter (or double-counted) | divide by $k!$? list a tiny case with `itertools` |
| Count is too small | missed cases, or assumed independence that isn't there | brute-force a small instance |
| Probability over 1 or negative | added overlapping events without inclusion-exclusion | check the complement adds to 1 |
| "Proof" proves too much | inductive step fails at the first transition; base case wrong | check the step at $k = n_0$ explicitly |
| Proved the wrong direction | proved the converse | write "assume ___, show ___" at the top |
| Modular answer is negative or odd | `%` semantics with negatives in C/Java/Rust | normalize with `((a % m) + m) % m` |
| Inverse "doesn't exist" | $\gcd(a, m) \ne 1$ | compute the gcd first |
| Float result slightly off | representation error, cancellation, `==` on floats | `math.isclose`, `Fraction`, `Decimal` |
| Integer overflow | fixed width in C/Rust/Java | redo in Python; check against $2^{31}$, $2^{63}$ |
| Algorithm "too slow" unexpectedly | hidden $O(n)$ inside a loop (`in list`, string `+=`) | double $n$, time it, look at the ratio |
| Graph algorithm wrong | directed vs. undirected confusion; negative weights in Dijkstra | print the adjacency list; check weights |

#### Five Habits That Catch Almost Everything

1. **Small cases first.** Before trusting a formula for $n$, check $n = 0, 1, 2, 3$ by hand. Most formula bugs show up immediately.
2. **Two columns.** Solve by reasoning, check by brute force (Section 2). If they disagree, one of them is teaching you something.
3. **Limiting cases.** What happens when $n = 0$, when all items are identical, when the graph has one vertex, when $p = 1$? A formula that gives a negative count or a probability above 1 at an edge is wrong everywhere.
4. **Sanity estimates.** Before computing, guess the size. If you expect "about a million" and get $10^{30}$, look again. Powers of two help: $2^{10} \approx 10^3$, $2^{20} \approx 10^6$, $2^{30} \approx 10^9$.
5. **Read your proof as an enemy.** For every "clearly," write the justification. For every hypothesis, find where it was used.

#### A Worked Debug

You count 5-card hands with exactly one pair: choose the pair's rank (13) and its two suits ($\binom{4}{2} = 6$), then three more cards that avoid that rank and each other's ranks: 48, then 44, then 40. Total: $13 \cdot 6 \cdot 48 \cdot 44 \cdot 40 = 6{,}589{,}440$. Sanity check: that's more than the $2{,}598{,}960$ hands that exist at all. Habit 4 just caught a bug. The three extra cards were picked *in order*, but a hand is unordered, so each hand was counted $3! = 6$ times. Dividing gives $1{,}098{,}240$. Now let brute force referee:

```python
from itertools import combinations
from collections import Counter
deck = [(r, s) for r in range(13) for s in range(4)]
count = 0
for hand in combinations(deck, 5):
    if sorted(Counter(r for r, _ in hand).values()) == [1, 1, 1, 2]:
        count += 1
print(count)
```

```text
1098240
```

They agree. The cleaner model avoids the trap entirely: choose the pair's rank and suits, then an unordered set of three other ranks, then a suit for each: $13\binom{4}{2}\binom{12}{3}4^3 = 1{,}098{,}240$.

> **Try It Yourself (6 mins):** Each of these has a bug. Find it. (a) "The number of edges in a complete graph on $n$ vertices is $n(n-1)$." (b) "The probability that two dice show at least one 6 is $1/6 + 1/6 = 1/3$." (c) "`range(1, n)` loops over $n$ numbers." (d) "Since $2^n > n^2$ for $n = 5, 6, 7$, it's true for all $n$."

---

## Appendix A: The "Pro Enough" Discrete Math Cheat Sheet

Grouped by job. The section number tells you where the full story lives.

### Logic and Proof

| You want to | Use | Notes |
| :--- | :--- | :--- |
| Rewrite an implication | $p \to q \equiv \neg p \lor q \equiv \neg q \to \neg p$ | converse $q \to p$ is NOT equivalent (§3) |
| Negate AND / OR | $\neg(p \land q) \equiv \neg p \lor \neg q$; $\neg(p \lor q) \equiv \neg p \land \neg q$ | De Morgan (§3) |
| Negate a quantifier | $\neg\forall x\,P \equiv \exists x\,\neg P$; $\neg\exists x\,P \equiv \forall x\,\neg P$ | one counterexample kills $\forall$ (§4) |
| Prove $P \to Q$ | direct, contrapositive, or contradiction | §8–9 |
| Prove "for all $n \ge n_0$" | base case + inductive step | strong induction: assume all smaller cases (§10) |
| Check a claim in code | `all(...)`, `any(...)`, `itertools.product` | can disprove, can't prove |

### Sets, Functions, Relations

| Fact | Formula | Section |
| :--- | :--- | :--- |
| Power set size | $\lvert \mathcal{P}(A) \rvert = 2^{\lvert A \rvert}$ | §5 |
| Product size | $\lvert A \times B \rvert = \lvert A \rvert \lvert B \rvert$ | §5 |
| Union of two | $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$ | §18 |
| Bijection | injective + surjective; has an inverse | §6 |
| Equivalence relation | reflexive, symmetric, transitive → partition into classes | §7 |
| Partial order | reflexive, antisymmetric, transitive → topological sort | §7 |

### Bits and Numbers

| Job | Python | Notes |
| :--- | :--- | :--- |
| Base conversion | `bin(n)`, `hex(n)`, `int("ff", 16)`, `f"{n:08b}"` | §12 |
| $n$-bit unsigned range | $0$ to $2^n - 1$ | §12 |
| $n$-bit signed range | $-2^{n-1}$ to $2^{n-1} - 1$ | two's complement (§12) |
| Negate in two's complement | flip bits, add 1 | §12 |
| Bit tricks | `x & (1 << k)`, `x & (x - 1)`, `x & ((1 << n) - 1)` | §12 |
| Float equality | `math.isclose(a, b)` | §13 |
| Exact decimals / fractions | `decimal.Decimal("0.10")`, `fractions.Fraction(1, 3)` | §13 |
| Largest consecutive exact float integer | $2^{53}$ | §13 |

### Number Theory

| Job | Math | Python |
| :--- | :--- | :--- |
| Division with remainder | $a = qb + r$, $0 \le r < b$ | `divmod(a, b)` |
| GCD | $\gcd(a, b) = \gcd(b, a \bmod b)$ | `math.gcd(a, b)` |
| Bézout | $ax + by = \gcd(a, b)$ | `ext_gcd` (§14) |
| Modular power | square-and-multiply | `pow(b, e, m)` |
| Modular inverse | exists iff $\gcd(a, m) = 1$ | `pow(a, -1, m)` |
| Fermat | $a^{p-1} \equiv 1 \pmod p$, $p \nmid a$ | §16 |
| Euler | $a^{\varphi(n)} \equiv 1 \pmod n$, $\gcd(a, n) = 1$ | §16 |
| Totient of $pq$ | $\varphi(pq) = (p-1)(q-1)$ | `sympy.totient(n)` |
| Prime density | about 1 in $\ln x$ near $x$ | `sympy.isprime`, `sympy.factorint` |

### RSA (Toy, Educational Only)

| Step | Formula |
| :--- | :--- |
| Keys | $n = pq$, $\varphi = (p-1)(q-1)$, $e = 65537$, $d = e^{-1} \bmod \varphi$ |
| Encrypt / decrypt | $c = m^e \bmod n$, $m = c^d \bmod n$ |
| Sign / verify | $s = H(M)^d \bmod n$; check $s^e \bmod n = H(M)$ |
| Real use | RSA-OAEP / RSA-PSS from a vetted library; ≥ 2048 bits (§25) |

### Counting and Probability

| Situation | Count |
| :--- | :--- |
| Ordered, repetition allowed | $n^k$ |
| Ordered, no repetition | $P(n, k) = n!/(n-k)!$ — `math.perm(n, k)` |
| Unordered, no repetition | $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ — `math.comb(n, k)` |
| Unordered, repetition allowed | $\binom{n+k-1}{k}$ (stars and bars) |
| Pigeonhole | $N$ items in $k$ boxes → some box has $\ge \lceil N/k \rceil$ |
| Binomial theorem | $(x+y)^n = \sum_k \binom{n}{k} x^k y^{n-k}$ |
| Pascal's rule | $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ |
| Uniform probability | $P(E) = \lvert E \rvert / \lvert S \rvert$; $P(\bar E) = 1 - P(E)$ |
| Expectation | $E[X] = \sum x\,P(X = x)$; $E[X+Y] = E[X] + E[Y]$ always |
| Birthday bound | 50% collision after $\approx 1.18\sqrt N$ draws; $n$-bit hash → $\approx 2^{n/2}$ |

### Recurrences and Growth

| Recurrence | Solution |
| :--- | :--- |
| $T(n) = T(n/2) + 1$ | $\Theta(\log n)$ |
| $T(n) = T(n-1) + n$ | $n(n+1)/2 = \Theta(n^2)$ |
| $T(n) = 2T(n-1) + 1$ | $2^n - 1$ |
| $T(n) = 2T(n/2) + n$ | $\Theta(n \log n)$ |
| $T(n) = aT(n/b) + f(n)$ | compare $f(n)$ with $n^{\log_b a}$ (master theorem, §26) |
| Useful sums | $\sum_{i=1}^n i = \frac{n(n+1)}{2}$; $\sum_{i=0}^{n} 2^i = 2^{n+1} - 1$ |
| Growth ladder | $1 < \log n < n < n\log n < n^2 < 2^n < n!$ |

### Graph Algorithms

| Problem | Algorithm | Time |
| :--- | :--- | :--- |
| Fewest hops, components | BFS (queue) | $O(V + E)$ |
| Cycles, topological order | DFS (stack / recursion) | $O(V + E)$ |
| Shortest paths, weights $\ge 0$ | Dijkstra (heap) | $O((V + E)\log V)$ |
| Shortest paths, negative weights | Bellman–Ford | $O(VE)$ |
| Minimum spanning tree | Kruskal (union-find) / Prim (heap) | $O(E \log V)$ |
| Euler circuit / path exists? | all degrees even / exactly two odd | $O(V + E)$ |
| Hamilton path, $k$-coloring ($k \ge 3$), TSP | no known fast algorithm (NP-complete) | exponential in the worst case |
| Handshake lemma | $\sum_v \deg(v) = 2\lvert E \rvert$ | §28 |
| Tree on $n$ vertices | connected with $n - 1$ edges | §31 |

### Greek Letters and Symbols Used in This Guide

| Symbol | Name | Used for |
| :--- | :--- | :--- |
| $\varphi$ | phi | Euler's totient (§16); also the golden ratio (§26) |
| $\psi$ | psi | the other root in Binet's formula (§26) |
| $\lambda$ | lambda | Carmichael function (§21) |
| $\pi$ | pi | prime-counting function $\pi(x)$ (§20) |
| $\Theta, \Omega$ | theta, omega | tight and lower asymptotic bounds (§27) |
| $\Sigma, \Pi$ | sigma, pi (capital) | sum and product notation |
| $\forall, \exists$ | for all, there exists | quantifiers (§4) |
| $\in, \subseteq, \cup, \cap, \varnothing$ | element of, subset, union, intersection, empty set | §5 |
| $\equiv$ | congruent / equivalent | §3, §15 |
| $a \mid b$ | divides | §8, §14 |
| $\lfloor x \rfloor, \lceil x \rceil$ | floor, ceiling | §12, §18 |

---

## Appendix B: The "Pro Enough" Glossary

### A
- **A\* (A-star):** Shortest-path search that uses a heuristic estimate of remaining distance to explore toward the goal first.
- **Acyclic:** Having no cycles.
- **Adjacency list / matrix:** Graph representations: a list of neighbors per vertex, or a $V \times V$ table of edges.
- **AES (Advanced Encryption Standard):** The standard fast symmetric cipher used for bulk data.
- **Akra–Bazzi method:** A generalization of the master theorem for uneven divide-and-conquer recurrences.
- **Antisymmetric:** A relation where $a\,R\,b$ and $b\,R\,a$ force $a = b$.
- **Asymptotic notation:** $O$, $\Omega$, $\Theta$: describing how cost grows with input size, ignoring constants.

### B
- **Base case:** The starting case an induction proof (or recursion) proves directly.
- **Bellman–Ford:** Shortest-path algorithm that tolerates negative edge weights.
- **BFS (Breadth-First Search):** Graph traversal in rings using a queue; finds fewest-hop paths.
- **Bijection:** A function that is both injective and surjective; it has an inverse.
- **Binary:** Base-2 notation using digits 0 and 1.
- **Binet's formula:** Closed form for Fibonacci numbers using the golden ratio.
- **Binomial coefficient:** $\binom{n}{k}$, the number of $k$-element subsets of an $n$-set.
- **Binomial theorem:** $(x+y)^n = \sum \binom{n}{k}x^k y^{n-k}$.
- **Birthday problem / bound:** Collisions among $N$ equally likely values become likely after about $\sqrt N$ draws.
- **Bit / byte / nibble:** A binary digit; 8 bits; 4 bits (one hex digit).
- **Boolean algebra:** Algebra of the values 0 and 1 with AND, OR and NOT.
- **Bézout's identity:** $\gcd(a, b) = ax + by$ for some integers $x, y$.

### C
- **Cardinality:** The number of elements in a set, $\lvert A \rvert$.
- **Carmichael number:** A composite that fools the Fermat test for every coprime base; smallest is 561.
- **Cartesian product:** $A \times B$, all ordered pairs $(a, b)$.
- **Catastrophic cancellation:** Loss of significant digits when subtracting nearly equal floats.
- **Characteristic equation:** Polynomial whose roots solve a linear recurrence.
- **Chinese postman problem:** Shortest route covering every edge at least once.
- **Chinese Remainder Theorem (CRT):** Combines answers mod coprime moduli into one answer mod their product; speeds up RSA.
- **Chromatic number:** Fewest colors needed to color a graph's vertices.
- **Church–Turing thesis:** The claim that Turing machines capture everything we'd call an algorithm.
- **Circle method:** Round-robin scheduling by fixing one team and rotating the rest.
- **Codomain:** The set a function maps into.
- **Combination:** An unordered selection.
- **Complete graph ($K_n$):** A graph with an edge between every pair of vertices.
- **Composite:** An integer above 1 that isn't prime.
- **Composition:** $(g \circ f)(x) = g(f(x))$.
- **Congruence:** $a \equiv b \pmod m$ when $m \mid (a - b)$.
- **Connected:** A graph with a path between every pair of vertices.
- **Context-free grammar:** Rules generating languages like balanced parentheses; the basis of parsers.
- **Contradiction (proof by):** Assume the negation, derive something impossible.
- **Contrapositive:** $\neg q \to \neg p$, equivalent to $p \to q$.
- **Converse:** $q \to p$; not equivalent to $p \to q$.
- **Coprime:** Having gcd 1.
- **Counterexample:** A single case showing a universal claim is false.
- **Cut property:** The lightest edge across any split of a graph is in some minimum spanning tree.
- **Cycle:** A path that returns to its start.

### D
- **DAG (Directed Acyclic Graph):** A directed graph with no cycles.
- **De Morgan's laws:** Negating AND gives OR of negations, and vice versa.
- **Decimal (Python):** Exact base-10 number type for money.
- **Degree:** Number of edges touching a vertex.
- **DFA (Deterministic Finite Automaton):** A finite-state machine with exactly one move per state and symbol.
- **DFS (Depth-First Search):** Graph traversal that goes deep then backtracks, using a stack.
- **Digital signature:** Value only the private-key holder can produce, verifiable with the public key.
- **Dijkstra's algorithm:** Shortest paths with non-negative weights using a priority queue.
- **Direct proof:** Assume the hypothesis, reason forward to the conclusion.
- **Discrete:** Made of separate, countable values.
- **Domain:** The set a function's inputs come from (or a quantifier ranges over).
- **Dynamic programming:** Solving problems by caching solutions to overlapping subproblems.

### E
- **Ed25519 / elliptic-curve cryptography (ECC):** Public-key schemes based on elliptic curves; much smaller keys than RSA for the same security.
- **Edge:** A connection between two vertices.
- **Equivalence class / relation:** Reflexive, symmetric, transitive relation and the groups it partitions a set into.
- **Euclid's algorithm:** Computes gcd by repeated remainders.
- **Euler path / circuit:** A walk using every edge exactly once (and returning to start).
- **Euler's theorem:** $a^{\varphi(n)} \equiv 1 \pmod n$ when $\gcd(a, n) = 1$.
- **Euler's totient ($\varphi$):** Count of integers $1..n$ coprime to $n$.
- **Event:** A subset of a sample space.
- **Existential quantifier ($\exists$):** "There exists."
- **Expected value:** The probability-weighted average of a random variable.
- **Extended Euclidean algorithm:** Euclid's algorithm that also finds Bézout coefficients.

### F
- **Fencepost error:** Off-by-one mistake between counting items and gaps.
- **Fermat's little theorem:** $a^{p-1} \equiv 1 \pmod p$ for prime $p \nmid a$.
- **Finite automaton:** See DFA, NFA.
- **Floating point:** Binary scientific-notation numbers (IEEE 754).
- **Floor / ceiling:** Round down / round up to an integer, $\lfloor x \rfloor$ / $\lceil x \rceil$.
- **Floyd–Warshall:** All-pairs shortest-path algorithm, $O(V^3)$.
- **Four Color Theorem:** Every planar map can be colored with four colors.
- **Full adder / half adder:** Circuits adding bits with or without a carry-in.
- **Function:** Assigns each input exactly one output.
- **Fundamental Theorem of Arithmetic:** Every integer $\ge 2$ factors uniquely into primes.

### G
- **Gate (logic gate):** Hardware implementing a Boolean operation (AND, OR, NOT, XOR, NAND, NOR).
- **GCD (Greatest Common Divisor):** Largest integer dividing both numbers.
- **GNFS (General Number Field Sieve):** Fastest known classical factoring algorithm for large numbers.
- **Golden ratio ($\varphi \approx 1.618$):** $(1 + \sqrt 5)/2$; the growth rate of Fibonacci numbers.
- **Graph:** A set of vertices and edges.
- **Greedy algorithm:** Makes the locally best choice at each step.

### H
- **Halting problem:** Deciding whether a program halts; proven impossible in general.
- **Hamilton path:** A path visiting every vertex exactly once.
- **Handshake lemma:** Degrees sum to twice the number of edges.
- **Hash function:** Maps data of any size to a fixed-size value.
- **Hasse diagram:** Drawing of a partial order with implied lines omitted.
- **Hexadecimal:** Base 16; each digit is four bits.
- **Hybrid encryption:** Public-key crypto to share a symmetric key, symmetric crypto for the data.

### I
- **IEEE 754:** The floating-point standard.
- **Implication:** $p \to q$, false only when $p$ is true and $q$ false.
- **Inclusion-exclusion:** Counting unions by adding singles, subtracting pairs, and so on.
- **Independent events:** $P(E \cap F) = P(E)P(F)$.
- **Induction:** Proof by base case plus inductive step.
- **Injective:** One-to-one; no two inputs share an output.
- **Invariant (loop invariant):** A statement true before and after every loop iteration.

### K
- **Karatsuba multiplication:** Divide-and-conquer multiplication in about $n^{1.585}$ steps.
- **Karnaugh map:** Grid method for simplifying Boolean expressions.
- **Kruskal's algorithm:** Builds an MST by adding cheapest edges that don't form cycles.

### L
- **Language (formal):** A set of strings.
- **Leaf:** A tree vertex of degree 1.
- **Lemma:** A small proven result used inside a bigger proof.
- **Linearity of expectation:** $E[X + Y] = E[X] + E[Y]$, always.
- **Logically equivalent ($\equiv$):** Same truth value on every row.
- **Luhn check digit:** Mod-10 checksum at the end of card numbers that catches common typos.

### M
- **Master theorem:** Solves divide-and-conquer recurrences $T(n) = aT(n/b) + f(n)$.
- **Memoization:** Caching a function's results.
- **Mersenne prime:** A prime of the form $2^p - 1$, like $2^{61} - 1$.
- **Miller–Rabin test:** Fast probabilistic primality test.
- **ML-KEM / ML-DSA / SLH-DSA:** NIST post-quantum standards (FIPS 203, 204, 205) for key establishment and signatures.
- **Modular arithmetic:** Arithmetic on remainders mod $m$.
- **Modular inverse:** $x$ with $ax \equiv 1 \pmod m$.
- **MST (Minimum Spanning Tree):** Spanning tree of least total weight.

### N
- **NaN (Not a Number):** Float value for undefined results; unequal to itself.
- **NAND / NOR:** NOT-AND and NOT-OR gates; each is universal.
- **NetworkX:** Python graph library.
- **NFA (Nondeterministic Finite Automaton):** Automaton that may have several moves; accepts if any path accepts.
- **NIST (National Institute of Standards and Technology):** US agency that publishes cryptographic standards.
- **NP / NP-complete:** Problems with quickly checkable solutions / the hardest such problems.

### O
- **OAEP (Optimal Asymmetric Encryption Padding):** Randomized padding for RSA encryption.
- **Overflow:** A result too large for a fixed-width integer.

### P
- **P (complexity class):** Problems solvable in polynomial time.
- **Partial order:** Reflexive, antisymmetric, transitive relation.
- **Partition:** Splitting a set into non-overlapping, non-empty pieces.
- **Pascal's triangle:** Table of binomial coefficients.
- **Path:** A sequence of vertices joined by edges.
- **Permutation:** An ordered arrangement.
- **Pigeonhole principle:** More items than boxes forces a shared box.
- **PKI (Public Key Infrastructure):** Certificates and authorities binding public keys to identities.
- **Pollard's rho:** Factoring method using birthday-style collisions.
- **Power set:** The set of all subsets.
- **Predicate:** A statement with variables, like $P(x)$.
- **Prim's algorithm:** Grows a minimum spanning tree from one vertex using a heap.
- **Prime Number Theorem:** $\pi(x) \approx x / \ln x$.
- **Prime:** Integer $\ge 2$ divisible only by 1 and itself.
- **Priority queue / heap:** Structure that returns the smallest item quickly.
- **Proof by cases:** Splitting a proof into exhaustive cases and proving each.
- **Proposition:** A statement that is true or false.
- **PSS (Probabilistic Signature Scheme):** Randomized padding for RSA signatures.
- **Pumping lemma:** Tool for proving languages aren't regular.

### Q
- **QED / $\blacksquare$:** Marks the end of a proof.
- **Quantifier:** $\forall$ or $\exists$.
- **Queue:** First-in, first-out collection.

### R
- **Random variable:** A numeric value determined by a random outcome.
- **Recurrence relation:** Defines a sequence in terms of earlier terms.
- **ReDoS (Regular expression Denial of Service):** Attack using catastrophic regex backtracking.
- **Reflexive:** Every element relates to itself.
- **Register allocation:** Compiler task of assigning variables to CPU registers; a graph-coloring problem.
- **Regular expression / language:** Pattern built from concatenation, alternation and repetition / the languages they describe.
- **Relation:** A set of ordered pairs.
- **Relaxation:** Updating a tentative distance if a shorter route is found.
- **Rice's theorem:** Every non-trivial behavioral property of programs is undecidable.
- **Ripple-carry adder:** Chain of full adders passing carries.
- **RSA (Rivest–Shamir–Adleman):** Public-key cryptosystem based on the difficulty of factoring.
- **Russell's paradox:** "The set of all sets that don't contain themselves" can't consistently exist.

### S
- **Sample space:** The set of possible outcomes.
- **SAT (Boolean satisfiability):** Does some assignment make a formula true? The first NP-complete problem.
- **Set:** An unordered collection of distinct elements.
- **SHA-256 (Secure Hash Algorithm, 256-bit):** A standard cryptographic hash.
- **Shor's algorithm:** Quantum algorithm that factors in polynomial time.
- **Sieve of Eratosthenes:** Lists primes by crossing out multiples.
- **Spanning tree:** A tree containing every vertex of a graph.
- **Stack:** Last-in, first-out collection.
- **Stars and bars:** Counting technique for multisets.
- **Strong induction:** Induction assuming all smaller cases.
- **Subset construction:** Converts an NFA into an equivalent DFA whose states are sets of NFA states.
- **Surjective:** Onto; every codomain element is hit.
- **Symmetric:** $a\,R\,b$ implies $b\,R\,a$.
- **SymPy:** Python library for symbolic math.

### T
- **Tautology:** True on every row of its truth table.
- **TLS (Transport Layer Security):** The protocol behind HTTPS; uses public-key crypto to set up symmetric keys.
- **Topological sort:** Ordering consistent with a partial order or DAG.
- **Total order:** A partial order where every pair is comparable.
- **Transitive:** $a\,R\,b$ and $b\,R\,c$ imply $a\,R\,c$.
- **Trapdoor one-way function:** Easy to compute, hard to invert without secret information.
- **Tree:** Connected acyclic graph.
- **Trial division:** Factoring by trying divisors up to $\sqrt n$.
- **Truth table:** Lists a formula's value for every input combination.
- **TSP (Traveling Salesperson Problem):** Shortest tour through every vertex.
- **Turing machine:** Finite automaton with an unbounded tape; the standard model of computation.
- **Two's complement:** Signed integer encoding where the top bit is worth $-2^{n-1}$.

### U
- **Undecidable:** No algorithm can answer it correctly for all inputs.
- **Union-find (disjoint set):** Structure tracking which component each element is in.
- **Universal quantifier ($\forall$):** "For all."
- **UUID (Universally Unique Identifier):** 128-bit identifier; random version-4 UUIDs have 122 random bits.
- **uv:** Fast Python package and project manager.

### V
- **Vacuous truth:** An implication with a false hypothesis is true.
- **Venn diagram:** Overlapping circles showing set relationships.
- **Vertex:** A node of a graph.

### X
- **XOR (exclusive or):** True when exactly one input is true.

### Y
- **Year 2038 problem:** Overflow of signed 32-bit timestamps (seconds since 1970) in January 2038.

---

## Appendix C: Where to Learn More

### Books

- **Mathematics for Computer Science** by Eric Lehman, F. Thomson Leighton and Albert R. Meyer (free PDF from MIT). The best free, CS-focused discrete math text; generous with proofs.
- **Discrete Mathematics and Its Applications** by Kenneth Rosen (McGraw-Hill). The standard course textbook: encyclopedic, with thousands of exercises.
- **How to Prove It** by Daniel Velleman (Cambridge University Press). The gentlest serious introduction to writing proofs.
- **Book of Proof** by Richard Hammack (free online). Short, clear, and free; great companion to Sections 8–10.
- **Discrete Mathematics: An Open Introduction** by Oscar Levin (free online). Friendly open textbook with interactive exercises.
- **Concrete Mathematics** by Ronald Graham, Donald Knuth and Oren Patashnik (Addison-Wesley). Sums, recurrences and counting at a deeper level; a classic.
- **Introduction to Algorithms** ("CLRS") by Cormen, Leiserson, Rivest and Stein (MIT Press). The reference for algorithm analysis, the master theorem and graph algorithms.
- **Grokking Algorithms** by Aditya Bhargava (Manning). Illustrated, gentle introduction to BFS, Dijkstra and big-O.
- **Introduction to the Theory of Computation** by Michael Sipser (Cengage). The standard text on automata, computability and P vs. NP.
- **Serious Cryptography** by Jean-Philippe Aumasson (No Starch Press). Where to go after Part 4: real cryptography, done right.

### Courses, Docs and Sites

- **MIT OpenCourseWare, Mathematics for Computer Science (6.042J / 6.1200J):** free lectures and problem sets matching the MIT book.
- **Python docs** (`docs.python.org`): `itertools`, `math`, `fractions`, `decimal`, `graphlib`, `heapq`.
- **SymPy docs** (`docs.sympy.org`) and **NetworkX docs** (`networkx.org`).
- **cryptography.io:** the Python `cryptography` package, for real RSA-OAEP/PSS and modern alternatives.
- **OEIS** (`oeis.org`): paste in the first few terms of a sequence and find its formula.
- **Wolfram Alpha, Desmos, GeoGebra:** quick checks and plots.

### YouTube

- **3Blue1Brown:** visual intuition for math, including primes and probability.
- **Numberphile:** short, fun videos on number theory and combinatorics.
- **Computerphile:** computing concepts (Dijkstra, halting problem, cryptography) explained by researchers.
- **Trefor Bazett:** full discrete math lecture playlists.

### Communities

- **Mathematics Stack Exchange:** ask "is my proof correct?" (show your attempt).
- **r/learnmath:** friendly help for learners.

### Practice

- **Project Euler:** hundreds of math-plus-programming problems; number theory and counting heaven.
- **Advent of Code:** yearly December puzzles, heavy on graphs and search.
- **The Cryptopals Crypto Challenges:** break real (toy-sized) crypto mistakes yourself, the natural next step after Section 24.
- **LeetCode / Exercism:** algorithm practice for interviews and fluency.

---

## Appendix D: Answers to the Try It Yourself Problems

Short answers; work for the harder ones. Proofs are sketched, so write yours out in full.

**§1.** Degrees: banks 3 and 3, the big island 5, the small island 3. All four are odd (§32 explains why that's fatal).

**§2.** `list(sympy.primerange(1, 50))` gives the 15 primes below 50; `2**100` has 31 digits.

**§3.** (a) Both rows where $p, q$ match give T, the others F, matching $p \leftrightarrow q$. (b) "The server is down or the disk is full." (c) They agree on all 8 rows.

**§4.** (a) $\exists s\,\forall \ell\,(\text{Owns}(s,\ell) \to \neg\text{Linux}(\ell))$: some student has no laptop that runs Linux. (b) False over positive integers ($n = 2$ has no integer $m$); true over positive rationals ($m = 1/n$). (c) Yes: $n = 3$ ($9 \bmod 7 = 2$).

**§5.** $A \cup B = \{2,3,4,6,8,9,10\}$, $A \cap B = \{6\}$, $A \setminus B = \{2,4,8,10\}$, $\overline{A \cup B} = \{1,5,7\}$; $5 + 3 - 1 = 7$.

**§6.** (a) Not injective on $\mathbb{Z}$ ($(-1)^2 = 1^2$); injective on $\mathbb{N}$. (b) 8 functions, 0 injective, 6 surjective. (c) $f^{-1}(y) = 9(y - 7) \bmod 26$, since $3^{-1} \equiv 9$.

**§7.** (a) Yes; one class per length. (b) No: $3 \mid -3$ and $-3 \mid 3$ but $3 \ne -3$, so not antisymmetric. (c) A cube: $\varnothing$ at the bottom, three singletons, three pairs, $\{a,b,c\}$ on top. (d) `CycleError`.

**§8.** (a) $(2j+1)(2k+1) = 2(2jk + j + k) + 1$. (b) $b = ak$, $c = am$, so $b + c = a(k + m)$. (c) If $n$ is even, $n = 2k$ and $n(n+1) = 2k(n+1)$; if odd, $n + 1$ is even. The check covers 2,000 cases, not all integers.

**§9.** (a) Contrapositive: if $n = 2k$, then $3n + 2 = 2(3k + 1)$ is even. (b) If $N$ were the largest even integer, $N + 2$ is even and larger. (c) Same structure; the lemma "if $3 \mid n^2$ then $3 \mid n$" follows by checking $n \equiv 1, 2 \pmod 3$ give $n^2 \equiv 1$.

**§10.** (a) Step: $k^2 + (2k + 1) = (k+1)^2$. (b) Step: $2^{k+1} = 2 \cdot 2^k > 2k \ge k + 1$ for $k \ge 1$. (c) Step: $2^{k+1} - 1 + 2^{k+1} = 2^{k+2} - 1$. (d) Bases $12 = 4+4+4$, $13 = 4+4+5$, $14 = 4+5+5$, $15 = 5+5+5$; for $k + 1 \ge 16$ add a 4 to the case $k - 3$.

**§11.** (a) $x + xy = x \cdot 1 + xy = x(1 + y) = x \cdot 1 = x$. (b) With $n = \text{NAND}(a,b)$: $\text{NAND}(\text{NAND}(a,n), \text{NAND}(b,n))$. (c) $(0, 1)$: 256 doesn't fit, so the result wraps to 0 with a carry. (d) Majority $= xy + xz + yz$.

**§12.** (a) $200 = 11001000_2 = \text{0xC8}$. (b) $-1 = 11111111$, $-128 = 10000000$, $100 = 01100100$. (c) $-56$: 100 + 100 crosses the 0111/1000 boundary. (d) Subtracting 1 turns the trailing zeros into ones and the lowest 1 into 0; AND clears all of them.

**§13.** (a) 0.5, 0.25 and 0.75 are exact binary fractions. (b) $2^{53} = 9{,}007{,}199{,}254{,}740{,}992$. (c) `0.6000000000000001` vs. `0.6`: not equal. (d) `3fb999999999999a`: the first three hex digits hold the sign and exponent; the repeating `9`s are the fraction, rounded up to `a` at the end.

**§14.** (a) $\gcd = 21 = 1071(-3) + 462(7)$. (b) $1001 = 7 \cdot 11 \cdot 13$. (c) No: $30031 = 59 \cdot 509$.

**§15.** (a) 2. (b) 9 (powers of 7 end in 7, 9, 3, 1; $2026 \bmod 4 = 2$). (c) `(result, base, exp)`: $(5, 12, 5)$, $(8, 1, 2)$, $(8, 1, 1)$, $(8, 1, 0)$; answer 8. (d) The three-argument form is dramatically faster.

**§16.** (a) $5^{-1} \equiv 8 \pmod{13}$ ($40 = 3 \cdot 13 + 1$). (b) $\{1,2,4,7,8,11,13,14\}$: 8 $= 2 \cdot 4$. (c) $2^{1000} = (2^{12})^{83} \cdot 2^4 \equiv 16 \equiv 3$. (d) 11: 341, 561, 645, 1105, 1387, 1729, 1905, 2047, 2465, 2701, 2821.

**§17.** (a) $\binom{8}{3} = 56$. (b) $5! - 2 \cdot 4! = 72$. (c) $\binom{7}{3} = 35$.

**§18.** (a) Only 5 possible remainders for 6 integers. (b) 228; the pattern repeats every $210 = 2 \cdot 3 \cdot 5 \cdot 7$, with $\varphi(210) = 48$ survivors per block. (c) $\binom{8}{3} = 56$. (d) $0 = (1 - 1)^n = \sum_k \binom{n}{k}(-1)^k$, so even and odd sizes balance (for $n \ge 1$).

**§19.** (a) $6/36 = 1/6$; 7. (b) $N = 36^6 \approx 2.2 \times 10^9$, so about $1.18\sqrt N \approx 55{,}000$ IDs. (c) $\binom{n}{2}/m$.

**§20.** (a) $560 = 2^4 \cdot 35$; $2^{35} \equiv 263$, then squares 166, 67, 1. It reached 1 without passing through $-1$ (560), so 561 is composite. (b) Roughly 6–10× longer per doubling of size, with lots of randomness. (c) 1,472 primes vs. an estimate of about 1,448.

**§21.** (a) $n = 187$, $\varphi = 160$, $d = 23$. (b) $\varphi(n)$ is even, so $\gcd(2, \varphi) = 2$. (c) It prints `True`.

**§22.** (a) $88^7 \bmod 187 = 11$, and $11^{23} \bmod 187 = 88$. (b) $0 \mapsto 0$ and $1 \mapsto 1$: textbook RSA leaves them unchanged, leaking the message. (c) Split into blocks under 128 bytes, or (really) use hybrid encryption.

**§23.** (a) The product of the signatures on 2 and 3 verifies as a signature on 6. (b) Verification fails. (c) Verification must be possible for everyone, and only the public key is public.

**§24.** (a) Yes, roughly ×4 per 4 bits. (b) Typically seconds or less. (c) $3233 = 53 \cdot 61$; trying 3, 5, …, 53 is 26 divisions. (d) Three.

**§25.** (a) About $2^{16} \approx 65{,}000$ times. (c) About $(2^{1013})^2 / 2 \approx 2^{2025}$, bigger than $2^{2000}$.

**§26.** (a) $T(n) = n(n+1)/2$: a loop `for i in range(n): for j in range(i)`-style cost. (b) $\Theta(n^2)$; $\Theta(n^3 \log n)$. (c) Yes, about 2.6. (d) `rsolve` returns `n*(n + 1)/2`.

**§27.** (a) $\log_2 n \le n$ for $n \ge 1$; but $n^2 / (n\log n) = n/\log n \to \infty$. (b) $O(\log n)$ (base 3). (c) $O(n^2)$, about $n^2/2$ iterations. (d) Pairs ≈ ×4, set ≈ ×2.

**§28.** (b) Dorm–Cafe, Dorm–Gym, Cafe–Quad, Gym–Quad are 1s; the rest 0. (c) No: the number of odd-degree vertices is always even.

**§29.** (a) Gym, Dorm, Quad, Stadium, Cafe, Library, Bus, Lab. (c) Two components: Library, Lab and Bus are cut off from the rest.

**§30.** (b) 15 minutes: Dorm → Cafe → Library → Lab. (c) Edges A→B (1), A→C (2), C→B (−2): Dijkstra finalizes B at 1, but the true distance is 0.

**§31.** (b) The new edge plus the unique tree path between its ends is a cycle, and any other cycle would mean two tree paths. (c) 999. (d) Lab–Bus (2) joins; Quad–Stadium leaves. Total 23.

**§32.** (a) $K_5$ (all degrees 4) has an Euler circuit; $K_6$ (all degrees 5) doesn't. (b) Gym → Dorm → Cafe → Quad → Library → Lab → Bus → Stadium. (c) Up to $8! = 40{,}320$ orderings.

**§33.** (a) Two states, "even" (start, accept) and "odd"; a 1 toggles, a 0 stays. (c) `[A-Za-z_][A-Za-z0-9_]*`. (d) Time roughly quadruples per +2.

**§34.** (a) Check every edge's endpoints differ: one pass over the edges. (b) Exact detection is undecidable; use timeouts, linters for common patterns, and tests. (c) Euler's condition is a local degree check; Hamilton paths have no such local test.

**§35.** (a) $n(n-1)/2$: each edge was counted twice. (b) Events overlap: $1 - (5/6)^2 = 11/36$. (c) It covers $n - 1$ numbers. (d) Checking cases isn't a proof (and the claim fails at $n = 3$, since $8 < 9$; it's true from $n = 5$ on, by induction).
