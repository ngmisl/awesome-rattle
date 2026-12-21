# Awesome Rattle

Curated resources for [Rattle](https://github.com/anthropics/rattle), Anthropic's Rust-like dependently-typed language for end-to-end verified programs, with contracts and proofs in AnTT.

**Bank it. Watch it. Do not deploy it yet.**

Research preview, checked 21 Dec 2026: not maintained, not security audited, known holes, x86-64 Linux only, no wasm. An unproved build has no runtime checks either.

## Start here
1. [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md): contracts, invariants, proofs, what is missing.
2. [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md): trusted base and known holes.
3. [Agent skills](https://github.com/anthropics/rattle/tree/main/skills): copy into your agent tool before writing .rt or .antt.
4. [AnTT](https://github.com/anthropics/rattle/tree/main/antt): cubical type theory, small kernel, Mathlib translated and checked.
5. [rattle-vs-rust](https://github.com/ngmisl/rattle-vs-rust): wc clone measured on speed, tokens, security and memory safety. Stage 0, contracts unchecked.
6. [rattle-toolchain](https://github.com/ngmisl/rattle-toolchain): container bootstrap image. Unofficial, first full bootstrap done 20 Dec 2026 in 3h 9m, stages 4 and 5 byte-identical. [Release rattle-3237c1496bb7](https://github.com/ngmisl/rattle-toolchain/releases/tag/rattle-3237c1496bb7), compiler SHA-256 `f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`, matching an independent bootstrap on different hardware (anthropics/rattle issue #13).

## Proof cost is the story
In a small wc clone, Rust took 627 tokens. Rattle contracts took about 770, spec plus invariants toward 1,464. A proved build is a different safety class. Getting the proof is the expensive part.

## Concepts worth stealing
- Spec first. Contract is the review surface, kernel checks proofs.
- Open goals are the feedback loop. Never weaken a contract to get a pass.
- Verified unsafe and backend, assumptions stated explicitly.
- Rust dialect as incremental adoption before functional correctness.

Source repo: https://github.com/ngmisl/awesome-rattle
Agent brief: https://ngmisl.github.io/awesome-rattle/ai-agent-instructions.md

- [Skill](skill.md)
- [Playbook](playbook.md)
