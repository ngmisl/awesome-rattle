# Awesome Rattle

[![Awesome Blood](https://img.shields.io/badge/Awesome-Blood-7a1f2b)](https://ngmisl.github.io/awesome-blood/)

Curated resources for [Rattle](https://github.com/anthropics/rattle),
Anthropic's Rust-like dependently-typed language for end-to-end
verified programs, with contracts and proofs in AnTT.
[Read it as a site](https://ngmisl.github.io/awesome-rattle/).

[Official](#official) ·
[Getting a compiler](#getting-a-compiler) ·
[Our experiments](#our-experiments) ·
[Where it has a place](#where-it-has-a-place-today) ·
[Community](#community-tools-and-projects)
([editors](#editor-support), [proof auditing](#proof-auditing), [getting started](#getting-started),
[libraries and apps](#libraries-and-applications), [AnTT proofs](#proofs-in-antt),
[ports](#ports-and-backends)) ·
[Related lists](#related-lists) ·
[Concepts](#concepts-worth-stealing) ·
[Add yours](#contributing)

<!-- list:start. sync.py copies this part to index.html, index.md and llms.txt -->

**Status.** Rattle is a research preview: not maintained, not accepting
contributions, not security audited, with known holes. x86-64 Linux only, no
official release, and still at its first commit of 17 Dec 2026 when we checked on
28 Dec 2026. Do not use it for production or untrusted code. An unproved build
has no run-time checks either, so plain Rust is safer than that.

## Official

- [anthropics/rattle](https://github.com/anthropics/rattle) - The whole thing:
  the language, the AnTT proof assistant, the x86 and Linux model and the agent
  skills. Apache-2.0.
- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md) -
  Contracts, invariants, proofs, and what is missing. Start here.
- [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md) -
  The trusted base and the known holes. Read it before you trust a build.
- [Agent skills](https://github.com/anthropics/rattle/tree/main/skills) - For
  Rattle and AnTT, in Agent Skills format. Copy them into your agent tool before
  writing any `.rt` or `.antt`.
- [AnTT](https://github.com/anthropics/rattle/tree/main/antt) - Cubical type
  theory, Agda-like, with a small kernel. Nearly all of Lean's Mathlib is
  translated and checked.
- [x86 model](https://github.com/anthropics/rattle/tree/main/x86-model) - Boots
  Linux on the model, and runs GCC, Python, nginx and Doom.

### Demos and examples from the Rattle repository

- [Verified compiler](https://github.com/anthropics/rattle/tree/main/rattle/examples/exprc) - From an expression language to x86 executables. The spec is an interpreter, the theorem is one line.
- [Verified zlib](https://github.com/anthropics/rattle/tree/main/rattle/examples/zlib) - Three implementations against one 500-line spec, with proved AVX-512 assembly. Vendor claim: about 1.5x libdeflate, preliminary.
- [Verified ray tracer](https://github.com/anthropics/rattle/tree/main/rattle/examples/ray_tracer) - Physics over the reals, down to SIMD and threads.
- [First programs](https://github.com/anthropics/rattle/tree/main/rattle/tests/first_programs) - Small programs, including a bank.
- [Rust dialect](https://github.com/anthropics/rattle/blob/main/rattle/tests/dialect/README.md) - Ordinary Rust-like `.rs` files with memory safety proved, no contracts needed.
- [Use from outside](https://github.com/anthropics/rattle/tree/main/rattle/tests/outside) - Rattle in your own Bazel module.

## Getting a compiler

There is no official release or prebuilt binary. It takes x86-64 Linux with AVX2,
Bazelisk as `bazel`, rustup and gcc.

- **The shortcut:** our unofficial release
  [rattle-3237c1496bb7](https://github.com/ngmisl/rattle-toolchain/releases/tag/rattle-3237c1496bb7),
  image `ghcr.io/ngmisl/rattle-toolchain`. It needs 16 GiB of memory.
- **From source:** 32 GiB of memory. Upstream estimates 4 to 6 hours on 12 cores;
  ours took 3 hours 9 minutes and left 7.4 GB of stage output. Plan about 60 GB of disk.
- **First try, in the `rattle/` folder of the Rattle repository:**
  `echo hello | bazel run //tests/programs/cat`

## Our experiments

Things we ran ourselves, with the verdict each one earned. The numbers are ours,
measured as stated.

- [rattle-vs-rust](https://github.com/ngmisl/rattle-vs-rust) - What a proof costs:
  the same `wc`, line for line, in Rattle and Rust. Tokens: Rust 627, Rattle 770
  with contracts, 1,464 with spec and invariants. Speed at `-O3` on 256 MB, 2-core
  2.3 GHz Xeon VM: Rattle 0.349 s and Rust 0.545 s on made-up text, but 0.346 s
  and 0.252 s on branch-predictable text. 64 KB executable, 124 KB peak memory. Every
  Rattle build there is unproved: AnTT checked the spec and three lemmas, never the
  contracts against the code. Verdict: the proof is the expensive part.
- [rattle-toolchain](https://github.com/ngmisl/rattle-toolchain) - Podman or Docker
  image that builds the compiler from source once and reuses it. Full bootstrap on
  20 Dec 2026: 3 hours 9 minutes, 12 cores, 62.7 GiB, stages 4 and 5 byte-identical.
  Compiler SHA-256
  `f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`, the same as at
  least 7 independent bootstraps in
  [issue #13](https://github.com/anthropics/rattle/issues/13). Verdict: the binary is
  reproducible. That is no safety audit of Rattle.
- [rattle-llm-advantage](https://github.com/ngmisl/rattle-llm-advantage) - Does Rattle
  beat Rust when an LLM (Claude Opus 5.5, effort max) writes and reviews all code?
  Frozen protocol, 3 small tasks, 2 runs each. All 12 runs passed the hidden oracle,
  and both gates rejected every planted wrong version that compiled (Rust's tests
  87 of 87, Rattle's proofs 100 of 100). Rattle cost 1.54x the model spend and 1.43x the time. The owner reads
  3.5 to 5.7x less, if they read AnTT, which was not tested. Verdict: no measurable
  gain in catching bugs on these tasks. Harder bugs, maintenance and weaker models
  are untested.
- [rsattle](https://github.com/ngmisl/rsattle) - Rattle's contracts in ordinary Rust:
  `#[contract]` above the function, a `cargo rsattle` gate, proofs for every input
  with Verus, and `CONTRACTS.md` as a one-page review for the owner. 47 of 47 mutants
  stopped, 6 to 9x less to read than code plus tests, 1.4 to 3.2 s per gate, identical
  compiled instructions. Builds for ARM and wasm (compiled, not run). Version 0.1.0,
  unofficial, not audited, not on crates.io, gate tried on x86-64 Linux only.
- [escrow-ledger](https://github.com/ngmisl/awesome-rattle/tree/master/examples/escrow-ledger) -
  Milestone escrow: money released never exceeds money held. A Rattle crate with
  contracts, the same theorems in AnTT alone, and a plain Rust reference with tests.
  The Rattle crate has not been run with the compiler yet. Verdict: the shape fits
  small money cores whose spec fits on one screen.

## Where it has a place today

- **Small proved cores:** ledger and escrow math, payment state machines, permission
  checks, parsers for untrusted input. Proved builds only, a plain Rust shell around
  them, no client data.
- **As a second reviewer:** little human review is left in AI-generated code, and a
  machine-checked contract never skims.
- **Not as a platform yet:** wait for a maintained fork, official binaries, a wasm or
  ARM target, or a package registry.

## Community tools and projects

Most entries come from [lahavi/awesome-rattle](https://github.com/lahavi/awesome-rattle)
(CC0-1.0, imported 21 Dec 2026, with thanks), others from their authors. Every link
was checked on 28 Dec 2026. The descriptions and proof claims are each project's own:
we did not verify them. Read "proved" next to the threat model above.

### Editor Support

- [antt-vscode](https://github.com/zwade/antt-vscode) - A VS Code client for the AnTT language server with diagnostics, hover, go-to-definition, and formatting.
- [rattle-editors](https://github.com/christopherkarani/rattle-editors) - A tree-sitter grammar, a VS Code extension using the AnTT language server, and Neovim and Helix support, with AnTT highlighted inside contracts.
- [rattlekit](https://github.com/ohernandezdev/rattlekit) - A language server that shows open proof goals as diagnostics, with setups for VS Code, Neovim, Helix, Zed, Emacs, and JetBrains, plus a linter.
- [tree-sitter-rattle](https://github.com/dabeeruhlaq12-cell/tree-sitter-rattle) - A tree-sitter grammar with a VS Code extension and a browser playground.

### Proof Auditing

- [codeql-rattle](https://github.com/flisk-sh/codeql-rattle) - Lexer-based checks of Rattle sources and build files that report to GitHub code scanning.
- [rattle-assure](https://github.com/EuanSmith2/rattle-assure) - Reports what a project's proofs rest on, such as unproved functions, axioms, and FFI, and catches weakened contracts between commits.
- [rattle-audit](https://github.com/dhruvildarji/rattle-audit) - Lists what a person still has to review in a proved program and flags contracts that say less than they seem to.
- [rattle-contract-review](https://github.com/TheTradoor/rattle-contract-review) - Extracts contracts with Rattle's own parser and diffs them between commits.
- [rattle-guard](https://github.com/Krshs90/rattle-guard) - Finds contracts that say too little, builds that skip their proofs and changes that weaken a promise, and writes wrong code that a contract would accept. A scan builds nothing; its verify command has Rattle check the proofs.

### Getting Started

- [hiss](https://github.com/mikamika06/hiss) - A cargo-like build, run, prove, and test tool over Rattle's Bazel rules.
- [rattle-by-example](https://github.com/mikamika06/rattle-by-example) - A guide site with a map of the release, Rattle for Rust programmers, and annotated examples.
- [rattle-skill](https://github.com/gizmax/rattle-skill) - A Rattle and AnTT skill for Claude Code, Claude.ai, and Codex, with reference guides and a project generator.
- [rattle-workshop](https://github.com/pete-builds/rattle-workshop) - A tested container recipe for bootstrapping the compiler, with notes on every trap.
- [rattlings](https://github.com/fkodom/rattlings) - Small rustlings-style exercises for reading and writing Rattle, not yet checked by the compiler.

### Libraries and Applications

- [abacus-and-slate](https://github.com/IndyWH/abacus-and-slate) - A calculator and a plain-text word processor whose engines are proved in AnTT.
- [Bob](https://github.com/Bndrwe/bob) - A 3D modeling and path-tracing engine for AI agents, proved memory safe, with proved contracts for its closed-solid check and GLB writer.
- [coilson](https://github.com/iluebbe/coilson) - JSON with proved contracts, one of nine small libraries that also cover [Hex and Base64](https://github.com/iluebbe/coilback), [CSV](https://github.com/iluebbe/coilcsv), [QR codes](https://github.com/iluebbe/coiltile), [Reed-Solomon codes](https://github.com/iluebbe/coilmend), [dates](https://github.com/iluebbe/coildate), [diffs](https://github.com/iluebbe/coildiff), [shortest paths](https://github.com/iluebbe/coilroute), and [regular expressions](https://github.com/iluebbe/coilregex).
- [curdle](https://github.com/oddurs/curdle) - A curl-like HTTP/1.1 and TLS 1.3 client with no C or Rust dependencies, proved panic free, with proofs checked in CI.
- [evm-rattle](https://github.com/alt-research/evm-rattle) - An Ethereum Virtual Machine whose opcodes are proved against a specification that follows Ethereum's execution-specs, tested on the official test suite.
- [fang](https://github.com/grandimam/fang) - A Flask-style web framework built on a request parser proved safe.
- [Keratine](https://github.com/benelog/keratine) - A web framework with HTTP/2, TLS 1.3, OpenTelemetry tracing and database drivers, proved memory safe, with a proved HTTP parser.
- [lanternwold](https://github.com/mikamika06/lanternwold) - A voxel sandbox for the terminal and the browser, written in Rattle's Rust dialect.
- [otp-rattle](https://github.com/jaher/otp-rattle) - An Erlang/OTP virtual machine in Rattle with AnTT models of its behaviours, built without proofs.
- [ratio](https://github.com/xuckless/ratio) - An io_uring async runtime with work-stealing workers and proved task lifecycles.
- [rattle-mark](https://github.com/benelog/rattle-mark) - A Markdown library proved to write only escaped text and listed tags, never to panic and always to end.
- [rattle-roaringbitmap](https://github.com/OnlyMyRailgun/rattle-roaringbitmap) - A 32-bit Roaring bitmap library with AnTT proofs for conversions between arrays and bitmaps.
- [rattledex](https://github.com/Decryptu/rattledex) - A terminal Pokémon sprite viewer in the Rust dialect, compared with the same program in Zig and Go.
- [RattleSnake](https://github.com/SamG-Coder/RattleSnake) - A Windows rendering and game engine on an experimental, unverified Win64 backend.
- [Rattletoads](https://github.com/sadovsky/rattletoads) - An NES emulator proved against its own hardware specification, with a proved replay checker for tool-assisted speedruns.

### Proofs in AnTT

- [percolator-antt](https://github.com/aeyakovenko/percolator-antt) - Ports part of a perpetuals protocol's Lean proofs to AnTT and grades each theorem against the original.
- [proofscope](https://github.com/dabeeruhlaq12-cell/proofscope) - Compares dependency graphs and axioms between Lean's Mathlib and its AnTT translation.
- [svm-antt](https://github.com/aeyakovenko/svm-antt) - A model of the Solana runtime and a certificate checker in AnTT, ported from Lean.

### Ports and Backends

- [elf-in-browser](https://github.com/mikamika06/elf-in-browser) - Runs Rattle-built x86-64 executables in the browser through a WebAssembly emulator.
- [Rattle for arm64 macOS](https://github.com/punnerud/rattle-macos) - A port to native Apple Silicon that runs small programs, with proofs skipped for now.
- [Rattle on QEMU Q35](https://github.com/9elements/rattle-qemu-boot/tree/main/firmware/q35) - Firmware in Rattle that boots Linux on QEMU's Q35 machine, with partial proofs and a feasibility study of verifying firmware.
- [rattle-alu](https://github.com/innovisora-ai/rattle-alu) - Compiles an 8-bit Rattle ALU to Verilog with Google XLS, with exhaustive tests.
- [rattle-wasm](https://github.com/mikamika06/rattle-wasm) - An unverified WebAssembly backend that matches the output of the upstream example programs.

## Related lists

- [lahavi/awesome-rattle](https://github.com/lahavi/awesome-rattle) - The source of most
  community entries here. It has grown since we copied from it, and also lists articles
  and discussions.
- [mikamika06/awesome-rattle](https://github.com/mikamika06/awesome-rattle) - Another
  community list, with the research papers that Rattle builds on.
- [awesome-blood](https://github.com/ngmisl/awesome-blood) - Our sister list for Blood,
  a memory-safe systems language.

## Concepts worth stealing

- **Spec first.** The contract is what a person reviews, and the kernel checks the
  proof. Read `requires` and `ensures`, not the proof.
- **Open goals are the feedback loop** for an agent that writes proofs. Twenty
  iterations are normal. Never weaken a contract to get a pass.
- **Verified unsafe code and a verified backend:** the guarantees go down to the bytes
  of the executable, with the assumptions written out.
- **The Rust dialect as a first step:** safety proofs for free, before any proof of
  what the program does.

<!-- list:end -->

## Contributing

Send a pull request that changes only `README.md`. Put your project in the group
that fits, in alphabetical order, on one line:

```markdown
- [name](https://github.com/you/name) - What it does, and what it can't do yet.
```

It has to exist, and we read it before we merge. No production claims for a
research preview. After the merge we run `python3 sync.py`, which copies the list
to the site.

## For agents

The list stands only in `README.md`, between the two `list:` marks. Edit it there and
run `python3 sync.py`. The site also has [llms.txt](llms.txt), an
[agent brief](ai-agent-instructions.md), a [skill](skill.md) and a
[playbook](playbook.md); those three hold the facts and rules, not the projects.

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
