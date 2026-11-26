<picture>
  <img src="assets/banner.svg" alt="Pankaj Bhadrecha — systems that listen, software that earns trust. Voice AI, conversational systems, and local tools." width="100%">
</picture>

<p align="center">
  <a href="#selected-builds">Selected builds</a> &nbsp; / &nbsp;
  <a href="#on-the-workbench">On the workbench</a> &nbsp; / &nbsp;
  <a href="https://github.com/PANKAJBHADRECHA?tab=repositories">All repositories</a>
</p>

I'm **Pankaj**. I build and explore voice AI, stateful conversations, and tools that run close to the user.

The interesting part starts when the happy path ends: a customer changes their mind, someone interrupts a voice reply, or a file changes between review and removal. My projects explore how software should respond.

## Selected builds

### 01 / [AegisRM ↗](https://github.com/PANKAJBHADRECHA/AegisRM)
**A conversation should have a state, an owner, and a clear next step.**

A turn-based relationship-manager workbench with explicit consent, confirmed facts, and human approval before publication. Includes a separate synthetic collections lab for exploring promises, reconciliation, and bottlenecks.

`Python` · `SQLite` · `State machines` · `Human review`

[Try it locally](https://github.com/PANKAJBHADRECHA/AegisRM#quick-start) · [Read the architecture](https://github.com/PANKAJBHADRECHA/AegisRM/blob/main/ARCHITECTURE.md)

<sub>Synthetic prototype. No live banking or payments.</sub>

---

### 02 / [Local Speech Lab ↗](https://github.com/PANKAJBHADRECHA/STS)
**What can a small Mac do when the conversation stays local?**

Speech-to-speech experiments on Apple Silicon: native turn-based audio, an experimental streaming cascade, interruption handling, and reproducible evaluation. Results include the failures and the tradeoffs.

`Python` · `MLX` · `Audio streaming` · `Evaluation`

[Explore the experiments](https://github.com/PANKAJBHADRECHA/STS/blob/main/docs/EXPERIMENTS.md) · [See the results](https://github.com/PANKAJBHADRECHA/STS/blob/main/reports/VOICE_RESULTS.md)

<sub>Local research project. Streaming conversation remains experimental.</sub>

---

### 03 / [Mac Cleanup ↗](https://github.com/PANKAJBHADRECHA/mac-cleanup)
**Review first. Act deliberately. Keep recovery possible.**

A native macOS utility for selected cache cleanup and individual local-file review. Explicit selection, fresh filesystem checks, and recoverable Trash moves keep the user in control.

`Swift` · `SwiftUI` · `macOS` · `Filesystem safety`

[Build and run](https://github.com/PANKAJBHADRECHA/mac-cleanup#development) · [Safety boundaries](https://github.com/PANKAJBHADRECHA/mac-cleanup/blob/main/docs/SAFETY.md)

## On the workbench

- **Conversational state:** consent, corrections, exact retries, and review boundaries.
- **Voice interaction:** interruption recovery, stale audio, and local inference constraints.
- **Practical reliability:** bounded actions, reproducible checks, and documented limits.

## How I build

Start with a small working loop. Make the state visible. Exercise the failure paths. Write down what the evidence supports, and what still needs work.

If one of these projects overlaps with what you're building, its repository is the best place to explore the code or start a technical discussion.

<p align="center"><sub>Listen carefully. Model the state. Build the next useful thing.</sub></p>
