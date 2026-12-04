---
title: 'How fast can a quantum state grow? `\\[1.2ex]\large\itshape`{=latex} Introductory text to Analytic vectors and Gaussian growth for $g(Q)+g(P)$'
description: "An introduction, in words, to how fast a simple quantum state can grow when an operator is applied as an exponential: what an analytic vector and Gaussian growth are, what the note proves, and which question stays open. This version is a correction: it says where the question of the note, its curve and its candidate width come from."
author: "Michaël Perreault"
date: "2026-12-04"
format: "article"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "How fast can a quantum state grow?"
---

```{=latex}
\floatplacement{figure}{!ht}
```

DOI of this text: [doi:10.5281/zenodo.24703959](https://doi.org/10.5281/zenodo.24703959)

This is an introductory text to the research note *Analytic vectors and Gaussian growth for $g(Q)+g(P)$* [Per26], by the same author. The note has the proofs and the code. This text has the idea, in words. It says what the note proves, which questions it shows to be the same question, and what stays open.

# Correction (v1.0.3) {#correction}

Version 1.0.2 of this text did not say where the question of the note comes from. It now does: the question, the curve g the note studies and its candidate width come from an earlier study by the same author [Per26a], which tests such curves numerically and proves nothing about the growth studied here. Version 1.0.2 also said that the note finds this candidate width; that was wrong: the width is the smallest of those the earlier study singled out. Nothing else in the account of the note changes, and no result of the note changes.

# The objects, in words {#objects}

Think of one quantum particle on a line. Two things describe it. **Q** is its position. **P** is its momentum, which tells how the wave of the particle oscillates. They do not commute: measuring one disturbs the other.

The state of the particle is a wave. The simplest one is the **vacuum**: a bell-shaped curve, the shape of the lowest state of a simple oscillator.

Now take a curve **g**. It is the position x times the hyperbolic tangent of x over delta, where delta is a width we may choose; the hyperbolic tangent is a smooth step that rises from -1 to 1. Figure 1 shows it. For large |x| it follows the absolute value |x| closely. Near zero it rounds off the sharp corner of |x|. It is never above |x|, and it stays within about 0.28 times delta of it. The wider delta is, the rounder the corner.

![The curve g plotted against x for two widths (about 0.798 and about 1.128), with the absolute value |x| dashed. The curve hugs |x| far from zero and rounds its corner near zero.](fig1_g_curve.png){width=75%}

A worked example, at width 0.798. At x equal to 1, g is about 0.85, which is 0.15 below |x|. At x equal to 3, g is about 2.997, only 0.003 below. So far from zero, g and |x| are almost the same.

We then form the operator **A**, a rule that acts on states, which adds g of the position to g of the momentum. It is a rounded version of "size of the position plus size of the momentum". It is never negative.

# Two ways to ask how fast something grows {#two-ways}

From A we can build a stretching operation: raise the number e to the power t times A, where t is a number that we let grow from zero. We call it the **stretching**. Applied to the vacuum, it multiplies the part of the state where A is large by a big factor. A part where A equals 10 is multiplied by about 22,000 when t is 1, and a part where A equals 20 by about 485 million. The question is whether the result keeps a finite size, and how large that size gets as t grows. We call t the time of the stretching, but this is not the motion of the particle in time. It is a mathematical stretching, and the size it gives is what we measure.

Here are the two terms in the note's title.

- An **analytic vector** of A is a state on which A can be applied again and again, with the size of the n-th result growing no faster than a fixed number to the power n, times n factorial. Then the stretching applied to this state makes sense for small t, as a convergent series. This is the framework of Nelson's theorem on analytic vectors [Ne59].
- **Gaussian growth** is a bound on the squared size of the stretched vacuum: it stays below e to a power of the form a number plus another number times t squared, for all t from zero up, with both numbers fixed. The t squared in that power is the "Gaussian" part.

```{=latex}
\par\ifdim\dimexpr\pagegoal-\pagetotal\relax<10\baselineskip\ifdim\pagetotal>0pt\newpage\fi\fi
```

# What the note proves {#results}

All the results below are proved in the note. They are unconditional.

**1. The vacuum is an analytic vector of A, for every width delta above zero.** The note gives an explicit bound on the size of A applied n times to the vacuum. From it, the stretched vacuum has a finite size for small t, with an explicit estimate.

**2. A strip bound.** For every width, and every time T below pi times delta over 2, the stretched vacuum has finite size. The note bounds its squared size by e to a power whose main part is 2 times T squared. As a result, the chance that a measurement of A in the vacuum gives a value above E falls off at least as fast as an exponential, at any rate below pi times delta. The number pi times delta over 2 is the distance from the real line to the nearest poles of g, the places where g blows up, when x is allowed to be a complex number. The note also ties this to the grown states (defined next). If the stretched vacuum still has finite size at some time past T, then up to time T the average of |Q| in the grown states stays below one bound that serves every cut-off. Conversely, such a bound up to time T forces the stretched vacuum to have finite size at every earlier time.

**3. Four statements that say the same thing.** Keep only the part of the vacuum where A is at most some cut-off L, stretch it, and rescale it to size one. This is a **grown state**. One can ask for the average of |Q| in it. The note proves that, for every width, the following are equivalent:

- Gaussian growth holds for all t from zero up.
- The average of |Q| in the grown states stays below one straight line in t, the same line for every cut-off L that keeps at least half of the vacuum.
- For those same cut-offs, the spread of A in the grown states, added up over time, stays below one straight line in t, again the same line for all of them.
- A number R, the **moment radius** of the vacuum, is finite.

The last item needs a word. The moments of A in the vacuum are the averages of its even powers. The number R measures how fast they grow. The vacuum has a finite average of e to the power a times A squared for a below 1 over R, and an infinite one for a above 1 over R. If R is infinite, that average is infinite for every positive a. The equivalence turns a question about growth in time into a question about moments, and into a question about the drift, that is, how fast the average of |Q| moves as t grows.

# The question that stays open {#open-question}

The note starts from a wider question, which it calls the **no-smoothing question**. Take curves g of the kind above: even, smooth, growing like |x|, and such that A is a well-defined operator with real values. Is R infinite for every such g? Equivalently: is there no such g for which the vacuum has a finite average of e to the power a times A squared, for some positive a? The question, and the curve g used here, come from an earlier study by the same author, on a quantum version of a bound for a clock on a light cone [Per26a].

The note does not answer this. It studies one family, the curves of Figure 1, and one **candidate** width, about 0.798 (the square root of 2 over pi). It is the smallest of the widths that the earlier study [Per26a] singled out as possible exceptions. The note proves that at this width, and only at this width, two kinds of singular behaviour in the continuation of the problem into complex numbers are both absent. That is a proved fact about the method. It is a reason to look closely at this width, not a proof that anything special happens to the growth there. The curve at this width is a candidate for a finite R, that is, for a negative answer to the no-smoothing question. The note neither confirms nor excludes it. Nothing in it proves the Gaussian bound at this width, and nothing disproves it.

What the note does prove at this width is a partial result. Pick any time T below the square root of pi over 2, about 1.253. Up to time T, the average of |Q| in the grown states stays below one bound that serves every cut-off. The bound depends on T and may grow as T approaches 1.253. This is the case of the results above at this width. The missing step is a bound for all times at once: the average of |Q| in the grown states stays below one straight line in t, the same line for every cut-off, for all t from zero up. The note states it as an **open problem**, called Lemma D. Despite the name, Lemma D is not proved; it is a question. By the third result, Lemma D is equivalent to the Gaussian bound at this width, and its negation is equivalent to R being infinite there.

The note names the first step toward Lemma D: show that the stretched vacuum still has finite size a little past time 1.253, which is exactly where the proved range ends.

Why is this step hard? The estimates of the note work inside a strip around the real line, whose width is set by the poles of g. On its edge g has poles, and e to the power t times g has an essential singularity at each of them, a point of wild behaviour. To go beyond, one would need a new family of weighted measures of size, together with a growth estimate for them. The note says what such a family would have to satisfy and does not construct it.

# Two side results {#side-results}

**A model operator.** At the widths square root of 2n over pi, for n from 1 to 11, the note looks at a simpler operator: the momentum plus g of the position. For these widths it proves that the size of its stretched vacuum grows like e to the power s squared, where s is the amount of stretching, up to a factor at most exponential in s, either way, and that no smaller Gaussian rate works. The limit n up to 11 comes from one step of the proofs.

**A route that fails.** A natural way to estimate the stretched vacuum is to split the state into its positive and negative frequencies, that is, into the parts of the wave that oscillate one way or the other, and to treat each part alone. The note proves that, at these same widths and in particular at the candidate width, this cannot work. After a fixed change of phase (the one the model operator uses), each part on its own has infinite size under the stretching by the momentum, for every positive amount of stretching, while their sum has finite size for all of them.

# What was checked by computer, and what was not {#checked}

Some steps of the proofs were checked in Lean, a proof assistant: a program that checks each step of a proof by strict rules. They are the steps with plain numbers and with functions of one real variable: the arithmetic that singles out the candidate width, and the steps on convex functions behind the drift estimates and the equivalence in the third result. The steps about operators are proved on paper only. The note also has scripts that check the numerical constants. The Lean statements use only the three standard axioms, the basic assumptions of ordinary mathematics that Lean's library builds on.

The note's own list of limits is short. The analytic-vector result, the strip bound and the equivalence hold for every width and do not single out the candidate. The equivalence proves neither side at the candidate width. The sharp rate for the model operator and the failure of the split route are proved for n up to 11 only. The drift bound at the candidate width is proved below time 1.253 and not beyond. The no-smoothing question for these curves is open.

# Has this been done before? {#prior}

The note reports searches made on 30 November 2026. A search of arXiv found work on analytic and entire vectors of the Schrödinger representation [GT12], a regularity criterion for the canonical commutation relations [MSV11] and analytic vectors for oscillator groups [Ze15]. It found no result on analytic vectors of this operator, on the growth of the stretched vacuum, or on a drift criterion for it. A general web search found nothing beyond the general framework of [Ne59]. A search of GitHub code and repositories found a Lean formalisation of Nelson's theorem in the library physlib, which contains nothing on this operator. A search of Mathlib, the main library of the Lean proof assistant, on 30 November 2026 found general results on adjoints and self-adjoint operators and on Hermite polynomials. It found nothing on analytic vectors, on Nelson's theorem, on a functional calculus for unbounded operators or on the harmonic oscillator. A search of the Lean Zulip archive (messages to 25 October 2026) found no topic that treats analytic vectors of an operator. If a reader knows of earlier work, we will correct the text and give credit.

# Where to go next {#next}

- The note [Per26], with the proofs, the Lean files and the scripts that check the numerical constants. Licence: MIT for the code, CC BY 4.0 for the text.
- Nelson's paper on analytic vectors [Ne59], for the framework.

# Use of AI {#use-of-ai .unnumbered}

Claude (Anthropic) was used in November and December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#read-the-paper .unnumbered}

```{=latex}
\raggedright
```

*Analytic vectors and Gaussian growth for $g(Q)+g(P)$*, by Michaël Perreault.

DOI: [doi:10.5281/zenodo.24699270](https://doi.org/10.5281/zenodo.24699270)

```{=latex}
\par\ifdim\dimexpr\pagegoal-\pagetotal\relax<15\baselineskip\ifdim\pagetotal>0pt\newpage\fi\fi
```

# References {#refs .unnumbered}

[GT12] R. Garg and S. Thangavelu, On the structure of analytic vectors for the Schrödinger representation, [arXiv:1006.3265](https://arxiv.org/abs/1006.3265), *Monatsh. Math.* **167** (2012), 61-80, [doi:10.1007/s00605-011-0286-4](https://doi.org/10.1007/s00605-011-0286-4).

[MSV11] M. N. Mnatsakanova, S. G. Salynskiy and Yu. S. Vernov, Analytical vectors and a new criterion of regularity for representation of canonical commutation relations algebra, [arXiv:1102.2417](https://arxiv.org/abs/1102.2417), PoS QFTHEP2010:047 (2011), [doi:10.48550/arXiv.1102.2417](https://doi.org/10.48550/arXiv.1102.2417).

[Ne59] E. Nelson, Analytic vectors, *Ann. of Math.* **70** (1959), 572-615, [doi:10.2307/1970331](https://doi.org/10.2307/1970331).

[Per26] M. Perreault, *Analytic vectors and Gaussian growth for $g(Q)+g(P)$*, 2026, Zenodo, [doi:10.5281/zenodo.24699270](https://doi.org/10.5281/zenodo.24699270).

[Per26a] M. Perreault, *A one-mode quantization of the clock bound on a null cone, and its sensitivity to operator ordering*, 2026, Zenodo, [doi:10.5281/zenodo.24575468](https://doi.org/10.5281/zenodo.24575468) (concept DOI, all versions).

[Ze15] C. Zellner, Complex semigroups for oscillator groups, [arXiv:1506.06240](https://arxiv.org/abs/1506.06240), 2015, [doi:10.48550/arXiv.1506.06240](https://doi.org/10.48550/arXiv.1506.06240).
