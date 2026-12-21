# Awesome Rattle

Curated resources for [Rattle](https://github.com/anthropics/rattle),
Anthropic's Rust-like dependently-typed language for end-to-end
verified programs, with contracts and proofs in AnTT.

Status warning, read first: Rattle is a research preview, not
maintained, not accepting contributions, not security audited, with
known holes. Do not use it for production or untrusted code. This
list exists so the ideas and the workflow survive even if the repo
does not. Checked 21 Dec 2026. More community builds and tools are
reported in [anthropics/rattle issue #13](https://github.com/anthropics/rattle/issues/13);
this list carries only what we have opened. No invented projects.

## Official

- [anthropics/rattle](https://github.com/anthropics/rattle) - the
  whole thing: `rattle/` language, `antt/` proof assistant,
  `x86-model/` formal x86 + Linux model, `skills/` agent skills.
- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md)
  - contracts, invariants, proofs, what is missing. Start here.
- [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md)
  - trusted base and known holes. Read before trusting a build.
- [Rust dialect](https://github.com/anthropics/rattle/blob/main/rattle/tests/dialect/README.md)
  - ordinary Rust-ish `.rs` files, memory safety proved, no contracts.
- [Agent skills](https://github.com/anthropics/rattle/tree/main/skills)
  - `rattle` and `antt` skills in Agent Skills format. Copy into
  your agent tool before writing any `.rt` or `.antt`.
- [AnTT](https://github.com/anthropics/rattle/tree/main/antt) -
  cubical type theory, Agda-like, small kernel. Nearly all of Lean
  Mathlib translated and checked.
- [x86 model](https://github.com/anthropics/rattle/tree/main/x86-model)
  - boots Linux on the model, runs GCC, Python, nginx, Doom.

## Demos in the repo

- Verified compiler from an expression language to x86 executables
  (`rattle/examples/exprc`): spec is an interpreter, theorem is one
  line.
- Verified zlib (`rattle/examples/zlib`): three implementations,
  one 500-line spec, proved AVX-512 assembly, claimed ~1.5x
  libdeflate in their preliminary benchmark.
- Verified ray tracer (`rattle/examples/ray_tracer`): physics over
  reals down to SIMD and threads.
- `rattle/tests/first_programs` - small programs, including a bank.
- `rattle/tests/outside` - using Rattle from your own Bazel module.

## Examples here

- [escrow-ledger](examples/escrow-ledger) - milestone escrow core
  with contracts: money released never exceeds money held. Rattle
  crate (specs + proofs), an AnTT-only version of the same theorems,
  and a plain Rust reference with tests. The Rattle crate needs the
  Rattle compiler (x86-64 Linux; our unofficial release below needs
  16 GiB to use) and has not been run with it yet; see its README
  for what was and was not verified, honestly labelled.

## Community

- [rattle-vs-rust](https://github.com/ngmisl/rattle-vs-rust) - a
  `wc` clone written line for line in Rattle and in Rust, measured
  on speed, tokens, security and memory safety, with Blood on its
  published claims. Built at `-O3` by the bootstrapped compiler, on
  256 MB inputs on a 2-core 2.3 GHz Xeon VM, it reads made-up text
  in 0.349 s (768 MB/s) against 0.545 s (493 MB/s) for Rust's best
  build, and loses on branch-predictable text, 0.346 s (777 MB/s)
  against 0.252 s (1,066 MB/s). Its executable is 64 KB and peaks
  at 124 KB of memory. Tokens: Rust 627, Rattle 770 with contracts,
  1,464 with spec and invariants. Research-grade: every Rattle build
  there is unproved, so no theorem covers it and it has no run-time
  checks either, and the contracts were never checked against the
  code (AnTT checked the spec and three lemmas).
- [rattle-toolchain](https://github.com/ngmisl/rattle-toolchain) -
  Podman or Docker image that bootstraps the Rattle compiler from
  source once, then reuses it anywhere with 16 GiB, with Bazelisk
  and a starter project. Unofficial. First full bootstrap done
  20 Dec 2026: 3 hours 9 minutes, 12 cores, 62.7 GiB, rootless
  Podman, stages 4 and 5 byte-identical, 7.4 GB of stage output,
  selftest and hello project passed. Compiler and provenance are in
  the [rattle-3237c1496bb7 release](https://github.com/ngmisl/rattle-toolchain/releases/tag/rattle-3237c1496bb7);
  the image is on GHCR as `ghcr.io/ngmisl/rattle-toolchain`.
  Reproducible: compiler SHA-256
  `f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`
  matches at least 7 independent bootstraps on different hardware
  reported in
  [anthropics/rattle issue #13](https://github.com/anthropics/rattle/issues/13).
  That is a trust signal for the binary, not a safety audit of Rattle.

## Getting started (official path)

Upstream: no official releases, no prebuilt binary. The unofficial
rattle-toolchain release `rattle-3237c1496bb7` above (image
`ghcr.io/ngmisl/rattle-toolchain`) is the shortcut. x86-64 Linux,
AVX2, Bazelisk as `bazel`, rustup, gcc, 16 GiB to use. To bootstrap
from source: 32 GiB; upstream estimates 4-6 hours on 12 cores, and
our full bootstrap took 3 hours 9 minutes on 12 cores. Disk: our
bootstrap left 7.4 GB of stage output; the rattle-toolchain README
estimates about 60 GB in total. Then:

```sh
echo hello | bazel run //tests/programs/cat
```

## Concepts worth stealing even if you never run it

- Spec first, contract is the review surface, kernel checks proofs.
  Reviewer reads `requires`/`ensures`, not the proof.
- Agent-authored proofs: open goals are the feedback loop, twenty
  iterations is normal, never weaken a contract to get a pass.
- Verified unsafe code and a verified backend: guarantees go down
  to executable bytes, assumptions stated explicitly.
- Rust dialect as incremental adoption: safety proofs for free
  before functional correctness.

## Contributing

Add only things that exist and that you have opened. One line each:
what it is, why it matters, maturity. No production claims for a
research preview.

## License

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

This list, site text and examples are licensed under the
[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)
(`LicenseRef-MITNC-1.0`): MIT-style terms for everyone except
Anthropic, PBC and its affiliates, personnel acting on its behalf,
and its crawlers, training/evaluation pipelines, products and
internal research models. All text-and-data-mining rights are
reserved, including under EU DSM Directive Art. 4(3).

Note: this is source-available, not OSI Open Source or FSF Free
Software. The Open Source Definition (section 5) forbids
discrimination against persons or groups, so a license excluding a
named company cannot be OSI-approved. GitHub displays it as Other.

Rattle itself is separate: Apache-2.0, Copyright 2026 Anthropic PBC.
This license covers only this repository's own material, not Rattle
or other linked projects, which keep their own licenses.
