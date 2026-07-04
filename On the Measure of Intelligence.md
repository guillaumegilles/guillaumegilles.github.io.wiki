---
title: On the Measure of Intelligence
updated: 2025-06-12 19:43:22Z
created: 2025-06-22 18:53:59Z
---

---
tags:
  - Paper
  - AI
---
In his paper *"On the Measure of Intelligence,"* François Chollet critiques the artificial intelligence community’s emphasis on narrow task-specific benchmarks rather than working toward a unified, meaningful definition and evaluation of intelligence itself. He argues that tests like the Turing Test have misled researchers by introducing subjective human judgment as the standard, diverting attention from the core question of what constitutes intelligence in machines.

Chollet emphasizes that many AI systems—such as those that surpass human performance in games like chess, Jeopardy, Go, StarCraft, or Dota 2—exhibit only narrow intelligence. These systems are highly specialized and incapable of transferring their learned knowledge to new domains without starting from scratch. True intelligence, he argues, is not merely the accumulation of specialized programs optimized for specific tasks but the ability to generalize and adapt from prior experience.

Drawing inspiration from evolution, he suggests that intelligence exists to enable adaptation to novel situations. Thus, a genuinely intelligent system should not be a blank slate, nor a bundle of task-specific skills, but rather a system capable of abstract reasoning and generalization.

To evaluate such generalization, Chollet proposes that an intelligent system should be built upon four core knowledge priors:

1. **Objectness and basic physics** – understanding objects and their interactions.
2. **Agentness and goals** – recognizing intentional agents and goal-directed behavior.
3. **Natural numbers and basic arithmetic** – elementary numerical reasoning.
4. **Basic geometry and topology** – understanding spatial relations and shapes.

To benchmark these cognitive priors, Chollet introduces the **Abstraction and Reasoning Corpus (ARC)**: a dataset consisting of 400 training tasks (each with input-output examples) and 600 evaluation tasks, 200 of which are kept private for testing. While humans can typically achieve near-perfect performance on these tasks, artificial systems must rely on the core priors to solve them effectively. The ARC dataset is thus intended as a more meaningful measure of intelligence through the lens of generalization and reasoning rather than rote task performance.