# Rattle playbook

Checked 19-20 Dec 2026. Source: https://github.com/anthropics/rattle
Site: https://ngmisl.github.io/awesome-rattle/ Skill: https://ngmisl.github.io/awesome-rattle/skill.md

## Verdict: bank production, test one small crate in a sandbox

Known: research preview, not maintained and not accepting contributions, not security audited, known holes, do not use for production or untrusted code. That decides production: no.

A test is still worth it: it is a credible shot at "agent writes code, proof checker verifies it end to end". One disposable crate, timeboxed, no client code, no client data.

Revisit trigger: maintained fork, prebuilt binaries, a second target (wasm32 / ARM), or a package registry.

## What it is

- Rattle: Rust-like, dependently typed language. Functions carry requires / ensures contracts in AnTT. Unsafe blocks are verified too.
- AnTT: cubical dependent type theory proof assistant, small kernel rechecks elaborator output.
- Verified backend to x86 executable bytes. Frontend (source to MIR) is trusted.
- Rust dialect: ordinary Rust-ish code can prove memory safety with no contracts. Panics, non-termination and wrong answers still allowed.
- Agent skills shipped upstream: skills/rattle/SKILL.md, skills/antt/SKILL.md.

## Fit screen

- Cost: no API, no account, Apache-2.0, local toolchain.
- Runs: x86-64 Linux only, no glibc, AVX2. No wasm32, ARM, macOS or Windows target.
- Build: no releases. Bootstrap 4-6 hours, 12 cores, 32 GiB RAM, about 10 GB disk.
- Safety: unproved builds have no guarantees, even safe code can corrupt memory. Stale caches have accepted false statements. Sandbox tests.
- Maturity: no registry, incomplete std, no proc macros or build scripts.

## Risks

- Known holes in AnTT and Rattle. Stale caches and custom axioms have verified false contracts in upstream testing.
- Large trusted base: kernel, elaborator, frontend, MIR semantics, std contracts, x86/Linux model, Bazel and caches, bootstrap.
- Stack overflow satisfies any contract. No timing or side-channel guarantees.
- FFI contract is an axiom. One false axiom voids everything.
- Misleading contracts: review specs, never trust a green build alone.

## Proof cost

Tally wc clone: Rust 0.74s, 627 tokens. Rattle stage 0 unoptimized backend 9.95s, 770 tokens with contracts, 1,464 with spec plus invariants, 127 KB binary, 0.3 MB RAM. AnTT checked the spec and three lemmas, not contracts against code. Proof cost is the story.

## Checklist

- Fit screen before verdict
- Licence and threat model read, known holes named
- Build machine, RAM, wall time, exit code recorded
- Axioms file read, contracts reviewed
- No weakening contracts, no proved=False, no axioms to pass
- Verdict and revisit trigger recorded
