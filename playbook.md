# Rattle playbook

Checked 21 Dec 2026. Source: https://github.com/anthropics/rattle
Site: https://ngmisl.github.io/awesome-rattle/ Skill: https://ngmisl.github.io/awesome-rattle/skill.md

## Verdict: bank production, test one small crate in a sandbox

Known: research preview, not maintained and not accepting contributions, not security audited, known holes, do not use for production or untrusted code. That decides production: no.

A test is still worth it: it is a credible shot at "agent writes code, proof checker verifies it end to end". One disposable crate, timeboxed, no client code, no client data.

Revisit trigger: maintained fork, official prebuilt binaries, a second target (wasm32 / ARM), or a package registry. Prebuilt binaries now exist only unofficially (our release rattle-3237c1496bb7 and community builds in anthropics/rattle issue #13): reproducible, not audited, from an unmaintained preview, so the verdict stands.

## What it is

- Rattle: Rust-like, dependently typed language. Functions carry requires / ensures contracts in AnTT. Unsafe blocks are verified too.
- AnTT: cubical dependent type theory proof assistant, small kernel rechecks elaborator output.
- Verified backend to x86 executable bytes. Frontend (source to MIR) is trusted.
- Rust dialect: ordinary Rust-ish code can prove memory safety with no contracts. Panics, non-termination and wrong answers still allowed.
- Agent skills shipped upstream: skills/rattle/SKILL.md, skills/antt/SKILL.md.

## Fit screen

- Cost: no API, no account, Apache-2.0, local toolchain.
- Runs: x86-64 Linux only, no glibc, AVX2. No wasm32, ARM, macOS or Windows target.
- Build: no official upstream releases. Our unofficial release rattle-3237c1496bb7 (image ghcr.io/ngmisl/rattle-toolchain) skips the bootstrap and needs 16 GiB to use. Bootstrap from source needs 32 GiB: upstream estimates 4-6 hours on 12 cores; ours took 3h 9m on 12 cores and left 7.4 GB of stage output (rattle-toolchain README estimate: about 60 GB of disk in total). Compiler SHA-256 f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0 matches at least 7 independent bootstraps on different hardware (anthropics/rattle issue #13).
- Safety: unproved builds have no guarantees, even safe code can corrupt memory. Stale caches have accepted false statements. Sandbox tests.
- Maturity: no registry, incomplete std, no proc macros or build scripts.

## Risks

- Known holes in AnTT and Rattle. Stale caches and custom axioms have verified false contracts in upstream testing.
- Large trusted base: kernel, elaborator, frontend, MIR semantics, std contracts, x86/Linux model, Bazel and caches, bootstrap.
- Stack overflow satisfies any contract. No timing or side-channel guarantees.
- FFI contract is an axiom. One false axiom voids everything.
- Misleading contracts: review specs, never trust a green build alone.

## Proof cost

Tally wc clone (rattle-vs-rust): Rattle -O3, unproved, on 256 MB inputs on a 2-core 2.3 GHz Xeon VM: made-up text in 0.349 s (768 MB/s) vs 0.545 s (493 MB/s) for Rust's best build; loses on branch-predictable text, 0.346 s (777 MB/s) vs 0.252 s (1,066 MB/s). 64 KB executable, 124 KB peak memory. Tokens: Rust 627, Rattle 770 with contracts, 1,464 with spec and invariants. Every Rattle build there is unproved (no theorem, no run-time checks) and the contracts were never checked against the code; AnTT checked the spec and three lemmas. Proof cost is the story.

## Checklist

- Fit screen before verdict
- Licence and threat model read, known holes named
- Build machine, RAM, wall time, exit code recorded
- Axioms file read, contracts reviewed
- No weakening contracts, no proved=False, no axioms to pass
- Verdict and revisit trigger recorded
