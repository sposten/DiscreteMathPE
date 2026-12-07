# DiscreteMathPE — The "Pro Enough" Guide to Discrete Math

A friendly, practical, zero-gatekeeping introduction to the discrete math every CS and engineering student needs, with runnable Python throughout and a hands-on "build a toy RSA from scratch" project.

## Files in This Repository

- **[`pro-enough-discrete-math-guide.md`](pro-enough-discrete-math-guide.md)** — Full Markdown source (with math, Mermaid diagrams, figures, and exercises).
- **[`pro-enough-discrete-math-guide.html`](pro-enough-discrete-math-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-discrete-math-guide.pdf`](pro-enough-discrete-math-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.

## What's Inside

1. **Part 1: Foundations: Speaking the Language** — Why discrete math matters (90-second history from Königsberg to RSA), a Python/`uv`/SymPy toolkit, propositional logic and truth tables, predicates and quantifiers, sets, functions (injective, surjective, bijective), relations, equivalence relations, partial orders and topological sort.
2. **Part 2: Proofs, Bits and Boolean Algebra** — How to read and write proofs, honestly; direct proof, contrapositive, contradiction, induction and strong induction (with loop invariants); Boolean algebra, logic gates and a ripple-carry adder; binary, hex and two's complement; floating-point pitfalls.
3. **Part 3: Number Theory, Counting and Chance** — Divisibility, primes, Euclid's algorithm and Bézout; modular arithmetic and fast exponentiation; modular inverses, Fermat and Euler; counting rules, permutations and combinations; pigeonhole, inclusion-exclusion and the binomial theorem; discrete probability, the birthday problem and hash collisions.
4. **Part 4: Hands-On Scenario: Build a Toy RSA From Scratch** — Miller–Rabin primes, key generation, encryption and its proof of correctness, signatures, breaking tiny keys (trial division, Pollard's rho, message guessing, small exponents), and why real key sizes are safe (GNFS, shared-prime failures, the post-quantum transition). Educational only.
5. **Part 5: Algorithms and Graphs** — Recurrences and the master theorem, asymptotic notation, graph representations, BFS/DFS, Dijkstra, trees and minimum spanning trees, coloring, Euler and Hamilton paths, with a campus-map routing thread and a round-robin tournament schedule.
6. **Part 6: Machines and Limits** — Finite automata and regular expressions (and ReDoS), the halting problem and P vs. NP, and a "My answer is wrong, now what?" playbook.
7. **Appendix A:** The "Pro Enough" Discrete Math Cheat Sheet, grouped by job.
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (books, free texts, courses, YouTube, practice sites).
10. **Appendix D:** Answers to every Try It Yourself problem.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-discrete-math-guide.md
```

Regenerate the figures with:

```bash
uv run --no-project --with numpy --with matplotlib --with scipy --with sympy python figures/make_figures.py
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-discrete-math-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
