# Rewrite entire codebase with Agentic AI

---

- <https://bun.com/blog/bun-in-rust>
  - <https://andrewkelley.me/post/my-thoughts-bun-rust-rewrite.html>
  - <https://news.ycombinator.com/item?id=48843352>
  - <https://simonwillison.net/2026/Jul/8/rewriting-bun-in-rust/>
  - <https://www.theregister.com/devops/2026/07/14/zig-creator-calls-buns-claude-rust-rewrite-unreviewed-slop/5270743>
  - <https://claude.com/blog/introducing-dynamic-workflows-in-claude-code>

---

> What are the solutions for agentic AI creating more and more rewrite of OSS
> Solution:
>
> 1. changing or creating new license of OSS
> 2. complete and well documented **private** test suite.

## Cloudflare “vinext”

<https://blog.cloudflare.com/vinext/>

Cloudflare describes how a single engineer, using AI, rebuilt a large portion of the popular React framework Next.js in under a week. The result is **vinext**, a drop-in replacement that mimics Next.js’s API but is built on top of Vite instead of Next.js’s own tooling. ([The Cloudflare Blog][1])

### The problem

Next.js works well for development but is difficult to deploy across different serverless platforms. Existing solutions (like OpenNext) rely on adapting Next.js output, which is fragile and breaks often due to internal changes. ([The Cloudflare Blog][1])

### The solution: vinext

Instead of adapting Next.js, Cloudflare reimplemented its core features (routing, server rendering, React Server Components, etc.) directly on Vite. This allows:

- Easier deployment (especially to Cloudflare Workers)
- A simpler, more portable build system
- Compatibility with existing Next.js apps with minimal changes ([The Cloudflare Blog][1])

### Performance improvements

Early benchmarks show:

- Up to ~4× faster build times
- ~57% smaller client bundles
  These results are promising but still experimental and not fully representative of all real-world apps. ([The Cloudflare Blog][1])

### New ideas: traffic-aware pre-rendering

vinext introduces a new concept called **Traffic-aware Pre-Rendering (TPR)**:

- Instead of pre-rendering all pages at build time, it only pre-renders the most visited pages based on real traffic data
- Less popular pages are rendered on demand and cached later
  This reduces build times dramatically for large sites. ([The Cloudflare Blog][1])

### Built with AI

The project was largely written by AI, guided by a human engineer. Key factors that made this possible:

- Next.js is well-documented and widely used
- A large test suite provided a clear specification
- Modern AI models can handle complex codebases
  The workflow relied heavily on tests and iteration to ensure correctness. ([The Cloudflare Blog][1])

### Current status

vinext is **experimental**:

- ~94% API compatibility with Next.js
- Not fully battle-tested at scale
- Missing some features (e.g., full static pre-rendering)
  Despite this, early real-world usage shows encouraging results. ([The Cloudflare Blog][1])

### Bigger takeaway

The article argues that AI is changing how software is built:

- Complex frameworks can now be recreated quickly from specifications and tests
- Some layers of abstraction in software may become unnecessary
- Future development may rely more on combining specs, tools, and AI rather than building everything manually ([The Cloudflare Blog][1])

---

If you want, I can also give you a **short 3–4 sentence TL;DR** or break down the implications for developers.

[1]: https://blog.cloudflare.com/vinext/?utm_source=chatgpt.com "How we rebuilt Next.js with AI in one week"

Here’s a clear summary of the second article, followed by how it connects to the Cloudflare post you shared earlier.

---

# Summary of the Pragmatic Engineer article

## Core idea

The article argues that Cloudflare’s **vinext** project is not just a technical experiment—it’s a **signal that AI could fundamentally disrupt commercial open-source business models**. ([newsletter.pragmaticengineer.com][1])

## What happened

- A single engineer used AI to rebuild most of Next.js in about a week
- The result (~67k lines of code) replicates ~94% of Next.js’s API
- It replaces Vercel’s proprietary Turbopack with the more standard Vite ([daily.dev][2])

## Why this matters

The article highlights several deeper implications:

### 1. AI makes “impossible” engineering tasks cheap

What would normally take years and a large team can now be done:

- in days
- by one person
- for ~$1,100 in compute ([daily.dev][2])

This dramatically lowers the barrier to recreating complex software.

---

### 2. Commercial open-source moats are weakening

Companies like Vercel rely on a strategy:

- Open-source the framework (Next.js)
- Keep parts of the ecosystem proprietary (build output, infrastructure)
- Monetize hosting and tooling around it

The problem:
AI makes it easy to **clone the open API and bypass the proprietary layer**, undermining that moat. ([newsletter.pragmaticengineer.com][1])

---

### 3. “Piggybacking” becomes trivial

Instead of building from scratch, competitors can:

- Copy the public API
- Use tests as a specification
- Reimplement behavior with AI

This lets them benefit from years of upstream work with minimal effort. ([newsletter.pragmaticengineer.com][1])

---

### 4. Code is no longer the main defensible asset

The article suggests future competitive advantages will shift to:

- Infrastructure
- Community
- Support
- Ecosystem integration

—not just code itself. ([newsletter.pragmaticengineer.com][1])

---

### 5. Caveats: vinext isn’t “done”

The author pushes back on hype:

- It’s not fully production-ready
- AI-generated code still needs auditing and maintenance
- “AI slop” (low-quality output) is a real risk ([newsletter.pragmaticengineer.com][1])

---

# Connection to the Cloudflare article

These two articles describe the **same event—but from very different angles**:

## 1. Builder perspective vs industry analysis

- The Cloudflare post focuses on **how vinext was built**:

  - technical approach (Vite-based reimplementation)
  - performance improvements
  - new ideas like traffic-aware pre-rendering

- The Pragmatic Engineer article focuses on **what it means**:

  - disruption of business models
  - erosion of competitive advantages
  - long-term impact of AI on software

👉 In short:

- Cloudflare: *“Look what we built.”*
- Pragmatic Engineer: *“Look what this changes.”*

---

## 2. Same facts, different emphasis

Both agree on key facts:

- One engineer + AI rebuilt Next.js quickly
- It achieves high compatibility (~94%)
- It’s faster and simpler in some ways

But they interpret them differently:

- Cloudflare frames it as **innovation and opportunity**
- Pragmatic Engineer frames it as **disruption and risk**

---

## 3. The deeper shared takeaway

Together, they point to a bigger shift:

> Software is moving from being **hand-crafted systems** to **AI-reproducible artifacts**

- Cloudflare shows this is *technically feasible*
- Pragmatic Engineer shows this is *economically disruptive*

---

## 4. Tension: hype vs reality

- Cloudflare is optimistic about early production use
- Pragmatic Engineer is skeptical, emphasizing:

  - missing edge cases
  - maintenance burden
  - long-term reliability

👉 This highlights an important tension in AI development today:

- **Speed vs robustness**
- **possibility vs production readiness**

---

# One-sentence synthesis

Cloudflare demonstrates that AI can rapidly recreate complex frameworks, while the Pragmatic Engineer argues that this capability could **reshape the entire economics of open source by making code itself far less defensible**.

---

If you want, I can go deeper into **what this means for developers or startups** (it gets pretty interesting).

[2]: https://app.daily.dev/posts/the-pulse-cloudflare-rewrites-next-js-as-ai-rewrites-commercial-open-source-2nedvfoud?utm_source=chatgpt.com "The Pulse: Cloudflare rewrites Next.js as AI ..."
