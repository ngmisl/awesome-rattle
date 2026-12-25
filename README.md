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
our own entries are things we have opened; the imported community
section below is existence-checked, with descriptions copied from
its source list. No invented projects.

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
- [rattle-llm-advantage](https://github.com/ngmisl/rattle-llm-advantage) -
  Question: with Claude Opus 5.5 (effort max) writing and reviewing
  all code, does Rattle beat Rust? Hash-frozen protocol, 3 small
  tasks (CompactSize encode/decode of untrusted bytes, wallet amount
  arithmetic near u64::MAX and MAX_MONEY, ML-KEM Barrett reduction
  over all 65,536 i16 values), 2 replicates per task and arm, hidden
  oracle, seeded mutants. Result: 12 of 12 runs converged and passed
  the hidden oracle; in the seeded mutant sample each gate rejected
  every compiled mutant that failed the hidden oracle (Rust's
  LLM-written tests 87 of 87, Rattle's proofs 100 of 100), so no
  wrong program reached the LLM reviewers. Rattle cost 1.54x the
  model spend and 1.43x the coder time. What the owner must read to
  trust the code was 3.5 to 5.7x shorter in Rattle (contracts and
  spec definitions vs code plus tests, in tokens), if the owner
  reads AnTT, which this experiment did not test. Verdict: no
  measurable advantage at catching the sampled first-order bugs on
  these three tasks. Both arms were at the ceiling, so harder bugs,
  maintenance and weaker models remain untested.

- [rsattle](https://github.com/ngmisl/rsattle) - Rattle contracts
  back in ordinary Rust: `#[contract]` above the function,
  `cargo rsattle` gate, proven for every input via Verus, with
  `CONTRACTS.md` as the one-page owner review. Gate refuses LLM
  shortcuts and silent promise weakening. Measured on the
  rattle-llm-advantage kernels: 47/47 mutants stopped,
  CONTRACTS.md 358 to 1,024 tokens (6 to 9x less than code plus
  tests), gate 1.4 to 3.2s, identical compiled instructions,
  builds ARM and wasm (compiled, not run). Version 0.1.0,
  22 Dec 2026, unofficial, not audited, not on crates.io, gate
  tried on x86-64 Linux only. Keeps the contract idea, leaves
  the language: compiler, crates and targets stay Rust.

## Our experiments

Things we actually ran, with the verdict each one earned. Numbers
are ours, measured as stated, not vendor claims.

- **Bootstrap reproducibility** ([rattle-toolchain](https://github.com/ngmisl/rattle-toolchain)):
  full bootstrap from source on a desktop, 20 Dec 2026, 3 hours
  9 minutes, 12 cores, 62.7 GiB, rootless Podman, stages 4 and 5
  byte-identical. Compiler SHA-256
  `f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`
  matched at least 7 independent bootstraps on different hardware
  in [anthropics/rattle issue #13](https://github.com/anthropics/rattle/issues/13).
  Verdict: the binary is reproducible, which is a trust signal for
  the artifact, not a safety audit of Rattle.
- **Proof cost, wc clone** ([rattle-vs-rust](https://github.com/ngmisl/rattle-vs-rust)):
  same program line for line in Rattle and Rust. Tokens: Rust 627,
  Rattle 770 with contracts, 1,464 with spec and invariants.
  Speed at `-O3` on 256 MB inputs, 2-core 2.3 GHz Xeon VM: Rattle
  0.349 s vs Rust 0.545 s on made-up text, loses 0.346 s vs
  0.252 s on branch-predictable text. 64 KB executable, 124 KB
  peak memory. Every Rattle build there is unproved, so no theorem
  covers it and it has no run-time checks either; AnTT checked the
  spec and three lemmas, contracts were never checked against the
  code. Verdict: contracts cost about 1.2x tokens, spec plus
  invariants about 2.3x. The proof is the expensive part, and an
  unproved build is less safe than Rust.
- **Escrow ledger core** ([examples/escrow-ledger](examples/escrow-ledger)):
  milestone escrow, money released never exceeds money held, as a
  Rattle crate with contracts, an AnTT-only version of the same
  theorems, and a plain Rust reference with tests. Honestly
  labelled: the Rattle crate has not been run with the compiler
  yet. Verdict: the shape fits small money cores where the spec
  fits on one screen.
- **LLM coder, Rattle vs Rust** ([rattle-llm-advantage](https://github.com/ngmisl/rattle-llm-advantage)):
  Question: with Claude Opus 5.5 (effort max) writing and reviewing
  all code, does Rattle beat Rust? Hash-frozen protocol, 3 small
  tasks (CompactSize encode/decode of untrusted bytes, wallet amount
  arithmetic near u64::MAX and MAX_MONEY, ML-KEM Barrett reduction
  over all 65,536 i16 values), 2 replicates per task and arm, hidden
  oracle, seeded mutants. Result: 12 of 12 runs converged and passed
  the hidden oracle; in the seeded mutant sample each gate rejected
  every compiled mutant that failed the hidden oracle (Rust's
  LLM-written tests 87 of 87, Rattle's proofs 100 of 100), so no
  wrong program reached the LLM reviewers. Rattle cost 1.54x the
  model spend and 1.43x the coder time. What the owner must read to
  trust the code was 3.5 to 5.7x shorter in Rattle (contracts and
  spec definitions vs code plus tests, in tokens), if the owner
  reads AnTT, which this experiment did not test. Verdict: no
  measurable advantage at catching the sampled first-order bugs on
  these three tasks. Both arms were at the ceiling, so harder bugs,
  maintenance and weaker models remain untested.
- **Where it already has a place**: there is very little human
  review left in AI-generated code, so a machine-checked contract
  is a second reviewer that never skims. Small proved cores now:
  ledger and escrow math, payment state machines, permission
  checks, parsers for untrusted input. Proved builds only, boring
  Rust shell around it, not the whole product, no client data on
  an unmaintained preview. Platform bet stays banked until a
  maintained fork, official prebuilt binaries, wasm or ARM target, or a
  package registry appears. Our LLM-coder experiment found no
  measurable bug-catching gain over LLM-written Rust tests on three
  small kernels; the gain it did measure was in what the owner has
  to read.
- **Agent workflow**: [skill.md](skill.md) and
  [playbook.md](playbook.md) in this repo are the distilled
  workflow: spec first, open goals as the feedback loop, never
  weaken a contract to get a pass.

## Community tools and projects (imported)

Imported 21 Dec 2026 from
[lahavi/awesome-rattle](https://github.com/lahavi/awesome-rattle)
(CC0-1.0), with thanks. Every linked repository was checked to
exist on GitHub that day (44 links). Descriptions are copied from
that list; proof and maturity claims are each project's own and
were not independently verified here. Treat "proved" as a claim
to check against the threat model above, not as our verdict.

### Tools

#### Editor Support

- [rattlekit](https://github.com/ohernandezdev/rattlekit) - A language server that shows open proof goals as diagnostics, with setups for VS Code, Neovim, Helix, Zed, Emacs, and JetBrains, plus a linter.
- [rattle-editors](https://github.com/christopherkarani/rattle-editors) - A tree-sitter grammar, a VS Code extension using the AnTT language server, and Neovim and Helix support, with AnTT highlighted inside contracts.
- [tree-sitter-rattle](https://github.com/dabeeruhlaq12-cell/tree-sitter-rattle) - A tree-sitter grammar with a VS Code extension and a browser playground.
- [antt-vscode](https://github.com/zwade/antt-vscode) - A VS Code client for the AnTT language server with diagnostics, hover, go-to-definition, and formatting.

#### Proof Auditing

- [rattle-assure](https://github.com/EuanSmith2/rattle-assure) - Reports what a project's proofs rest on, such as unproved functions, axioms, and FFI, and catches weakened contracts between commits.
- [rattle-audit](https://github.com/dhruvildarji/rattle-audit) - Lists what a person still has to review in a proved program and flags contracts that say less than they seem to.
- [codeql-rattle](https://github.com/flisk-sh/codeql-rattle) - Lexer-based checks of Rattle sources and build files that report to GitHub code scanning.
- [rattle-contract-review](https://github.com/TheTradoor/rattle-contract-review) - Extracts contracts with Rattle's own parser and diffs them between commits.
- [rattle-guard](https://github.com/Krshs90/rattle-guard) - Finds Rattle contracts that say too little and builds that skip proofs, and writes wrong code a contract would accept (cheat). Reads source/build files statically and does not replace AnTT.

#### Getting Started

- [rattle-workshop](https://github.com/pete-builds/rattle-workshop) - A tested container recipe for bootstrapping the compiler, with notes on every trap.
- [hiss](https://github.com/mikamika06/hiss) - A cargo-like build, run, prove, and test tool over Rattle's Bazel rules.
- [rattle-skill](https://github.com/gizmax/rattle-skill) - A Rattle and AnTT skill for Claude Code, Claude.ai, and Codex, with reference guides and a project generator.
- [rattle-by-example](https://github.com/mikamika06/rattle-by-example) - A guide site with a map of the release, Rattle for Rust programmers, and annotated examples.
- [rattlings](https://github.com/fkodom/rattlings) - Small rustlings-style exercises for reading and writing Rattle, not yet checked by the compiler.

### Projects

#### Libraries and Applications

- [fang](https://github.com/grandimam/fang) - A Flask-style web framework built on a request parser proved safe.
- [ratio](https://github.com/xuckless/ratio) - An io_uring async runtime with work-stealing workers and proved task lifecycles.
- [abacus-and-slate](https://github.com/IndyWH/abacus-and-slate) - A calculator and a plain-text word processor whose engines are proved in AnTT.
- [lanternwold](https://github.com/mikamika06/lanternwold) - A voxel sandbox for the terminal and the browser, written in Rattle's Rust dialect.
- [rattledex](https://github.com/Decryptu/rattledex) - A terminal Pokémon sprite viewer in the Rust dialect, compared with the same program in Zig and Go.
- [RattleSnake](https://github.com/SamG-Coder/RattleSnake) - A Windows rendering and game engine on an experimental, unverified Win64 backend.
- [otp-rattle](https://github.com/jaher/otp-rattle) - An Erlang/OTP virtual machine in Rattle with AnTT models of its behaviours, built without proofs.
- [rattle-roaringbitmap](https://github.com/OnlyMyRailgun/rattle-roaringbitmap) - A 32-bit Roaring bitmap library with AnTT proofs for conversions between arrays and bitmaps.
- [coilson](https://github.com/iluebbe/coilson) - JSON with proved contracts, one of nine small libraries that also cover [Hex and Base64](https://github.com/iluebbe/coilback), [CSV](https://github.com/iluebbe/coilcsv), [QR codes](https://github.com/iluebbe/coiltile), [Reed-Solomon codes](https://github.com/iluebbe/coilmend), [dates](https://github.com/iluebbe/coildate), [diffs](https://github.com/iluebbe/coildiff), [shortest paths](https://github.com/iluebbe/coilroute), and [regular expressions](https://github.com/iluebbe/coilregex).
- [rattle-mark](https://github.com/benelog/rattle-mark) - A Markdown library proved to write only escaped text and listed tags, never to panic and always to end.
- [Keratine](https://github.com/benelog/keratine) - A web framework with HTTP/2, TLS 1.3, OpenTelemetry tracing and database drivers, proved memory safe, with a proved HTTP parser.
- [Bob](https://github.com/Bndrwe/bob) - A 3D modeling and path-tracing engine for AI agents, proved memory safe, with proved contracts for its closed-solid check and GLB writer.
- [evm-rattle](https://github.com/jiayaoqijia/evm-rattle) - An Ethereum Virtual Machine whose opcodes are proved against a specification that follows Ethereum's execution-specs, tested on the official test suite.
- [Rattletoads](https://github.com/sadovsky/rattletoads) - An NES emulator proved against its own hardware specification, with a proved replay checker for tool-assisted speedruns.
- [curdle](https://github.com/oddurs/curdle) - A curl-like HTTP/1.1 and TLS 1.3 client with no C or Rust dependencies, proved panic free, with proofs checked in CI.

#### Proofs in AnTT

- [percolator-antt](https://github.com/aeyakovenko/percolator-antt) - Ports part of a perpetuals protocol's Lean proofs to AnTT and grades each theorem against the original.
- [svm-antt](https://github.com/aeyakovenko/svm-antt) - A model of the Solana runtime and a certificate checker in AnTT, ported from Lean.
- [proofscope](https://github.com/dabeeruhlaq12-cell/proofscope) - Compares dependency graphs and axioms between Lean's Mathlib and its AnTT translation.

#### Ports and Backends

- [rattle-wasm](https://github.com/mikamika06/rattle-wasm) - An unverified WebAssembly backend that matches the output of the upstream example programs.
- [Rattle for arm64 macOS](https://github.com/punnerud/rattle-macos) - A port to native Apple Silicon that runs small programs, with proofs skipped for now.
- [rattle-alu](https://github.com/innovisora-ai/rattle-alu) - Compiles an 8-bit Rattle ALU to Verilog with Google XLS, with exhaustive tests.
- [elf-in-browser](https://github.com/mikamika06/elf-in-browser) - Runs Rattle-built x86-64 executables in the browser through a WebAssembly emulator.
- [Rattle on QEMU Q35](https://github.com/9elements/rattle-qemu-boot/tree/main/firmware/q35) - Firmware in Rattle that boots Linux on QEMU's Q35 machine, with partial proofs and a feasibility study of verifying firmware.

## Related lists

- [lahavi/awesome-rattle](https://github.com/lahavi/awesome-rattle) -
  the source of the imported section above, also carries articles,
  discussion threads and official demos.
- [mikamika06/awesome-rattle](https://github.com/mikamika06/awesome-rattle) -
  another community list, including the research papers Rattle
  builds on.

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
