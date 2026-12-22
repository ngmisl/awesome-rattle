# Awesome Rattle

Curated resources for [Rattle](https://github.com/anthropics/rattle), Anthropic's Rust-like dependently-typed language for end-to-end verified programs, with contracts and proofs in AnTT.

**Bank it. Watch it. Do not deploy it yet.**

Research preview, checked 21 Dec 2026: not maintained, not security audited, known holes, x86-64 Linux only, no wasm. An unproved build has no runtime checks either.

## Start here
1. [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md): contracts, invariants, proofs, what is missing.
2. [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md): trusted base and known holes.
3. [Agent skills](https://github.com/anthropics/rattle/tree/main/skills): copy into your agent tool before writing .rt or .antt.
4. [AnTT](https://github.com/anthropics/rattle/tree/main/antt): cubical type theory, small kernel, Mathlib translated and checked.
5. [rattle-vs-rust](https://github.com/ngmisl/rattle-vs-rust): wc clone measured on speed, tokens, security and memory safety. Rattle -O3, unproved, on 256 MB inputs on a 2-core 2.3 GHz Xeon VM: made-up text in 0.349 s (768 MB/s) vs 0.545 s (493 MB/s) for Rust's best build; loses on branch-predictable text, 0.346 s (777 MB/s) vs 0.252 s (1,066 MB/s). 64 KB executable, 124 KB peak memory. Every Rattle build there is unproved (no theorem, no run-time checks) and the contracts were never checked against the code.
6. [rattle-toolchain](https://github.com/ngmisl/rattle-toolchain): container bootstrap image. Unofficial, first full bootstrap done 20 Dec 2026 in 3h 9m on 12 cores, stages 4 and 5 byte-identical, 7.4 GB of stage output. [Release rattle-3237c1496bb7](https://github.com/ngmisl/rattle-toolchain/releases/tag/rattle-3237c1496bb7), image `ghcr.io/ngmisl/rattle-toolchain`, compiler SHA-256 `f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`, matching at least 7 independent bootstraps on different hardware (anthropics/rattle issue #13).

## Our experiments

- Bootstrap reproducibility ([rattle-toolchain](https://github.com/ngmisl/rattle-toolchain)): full bootstrap 20 Dec 2026, 3h 9m, 12 cores, 62.7 GiB, stages 4 and 5 byte-identical, compiler SHA-256 f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0 matched at least 7 independent bootstraps. Reproducible binary, not a safety audit.
- Proof cost, wc clone ([rattle-vs-rust](https://github.com/ngmisl/rattle-vs-rust)): Rust 627 tokens, Rattle 770 with contracts, 1,464 with spec and invariants. Unproved builds, no theorem, no run-time checks, less safe than Rust until proved.
- Escrow ledger core ([examples/escrow-ledger](https://github.com/ngmisl/awesome-rattle/tree/master/examples/escrow-ledger)): contracts plus AnTT theorems plus Rust reference, honestly labelled not yet run with the Rattle compiler.
- LLM coder, Rattle vs Rust ([rattle-llm-advantage](https://github.com/ngmisl/rattle-llm-advantage)): Question: with Claude Opus 5.5 (effort max) writing and reviewing all code, does Rattle beat Rust? Hash-frozen protocol, 3 small tasks (CompactSize encode/decode of untrusted bytes, wallet amount arithmetic near u64::MAX and MAX_MONEY, ML-KEM Barrett reduction over all 65,536 i16 values), 2 replicates per task and arm, hidden oracle, seeded mutants. Result: 12 of 12 runs converged and passed the hidden oracle; in the seeded mutant sample each gate rejected every compiled mutant that failed the hidden oracle (Rust's LLM-written tests 87 of 87, Rattle's proofs 100 of 100), so no wrong program reached the LLM reviewers. Rattle cost 1.54x the model spend and 1.43x the coder time. What the owner must read to trust the code was 3.5 to 5.7x shorter in Rattle (contracts and spec definitions vs code plus tests, in tokens), if the owner reads AnTT, which this experiment did not test. Verdict: no measurable advantage at catching the sampled first-order bugs on these three tasks. Both arms were at the ceiling, so harder bugs, maintenance and weaker models remain untested.
- [rsattle](https://github.com/ngmisl/rsattle): Rattle contracts back in ordinary Rust, `#[contract]` above the function, `cargo rsattle` gate, proven for every input via Verus, `CONTRACTS.md` one-page owner review, gate refuses LLM shortcuts and silent promise weakening. Measured on the rattle-llm-advantage kernels: 47/47 mutants stopped, CONTRACTS.md 358 to 1,024 tokens (6 to 9x less than code plus tests), gate 1.4 to 3.2s, identical compiled instructions, builds ARM and wasm (compiled, not run). Version 0.1.0, 22 Dec 2026, unofficial, not audited, not on crates.io, gate tried on x86-64 Linux only.
- Verdict: small proved cores already have a place, ledger math, payment state machines, permission checks, untrusted-input parsers. Platform bet banked until a maintained fork, official prebuilt binaries, wasm or ARM, or a registry. Our LLM-coder experiment found no measurable bug-catching gain over LLM-written Rust tests on three small kernels; the gain it did measure was in what the owner has to read.

## Community tools and projects (imported)

Imported 21 Dec 2026 from [lahavi/awesome-rattle](https://github.com/lahavi/awesome-rattle) (CC0-1.0). All 44 linked repositories existence-checked that day; descriptions copied from that list, proof claims are each project's own, not independently verified here. Full descriptions in the [README](https://github.com/ngmisl/awesome-rattle#community-tools-and-projects-imported).

### Editor Support
- [rattlekit](https://github.com/ohernandezdev/rattlekit) - A language server that shows open proof goals as diagnostics, with setups for VS Code, Neovim, Helix, Zed, Emacs, and JetBrains, plus a linter.
- [rattle-editors](https://github.com/christopherkarani/rattle-editors) - A tree-sitter grammar, a VS Code extension using the AnTT language server, and Neovim and Helix support, with AnTT highlighted inside contracts.
- [tree-sitter-rattle](https://github.com/dabeeruhlaq12-cell/tree-sitter-rattle) - A tree-sitter grammar with a VS Code extension and a browser playground.
- [antt-vscode](https://github.com/zwade/antt-vscode) - A VS Code client for the AnTT language server with diagnostics, hover, go-to-definition, and formatting.

### Proof Auditing
- [rattle-assure](https://github.com/EuanSmith2/rattle-assure) - Reports what a project's proofs rest on, such as unproved functions, axioms, and FFI, and catches weakened contracts between commits.
- [rattle-audit](https://github.com/dhruvildarji/rattle-audit) - Lists what a person still has to review in a proved program and flags contracts that say less than they seem to.
- [codeql-rattle](https://github.com/flisk-sh/codeql-rattle) - Lexer-based checks of Rattle sources and build files that report to GitHub code scanning.
- [rattle-contract-review](https://github.com/TheTradoor/rattle-contract-review) - Extracts contracts with Rattle's own parser and diffs them between commits.

### Getting Started
- [rattle-workshop](https://github.com/pete-builds/rattle-workshop) - A tested container recipe for bootstrapping the compiler, with notes on every trap.
- [hiss](https://github.com/mikamika06/hiss) - A cargo-like build, run, prove, and test tool over Rattle's Bazel rules.
- [rattle-skill](https://github.com/gizmax/rattle-skill) - A Rattle and AnTT skill for Claude Code, Claude.ai, and Codex, with reference guides and a project generator.
- [rattle-by-example](https://github.com/mikamika06/rattle-by-example) - A guide site with a map of the release, Rattle for Rust programmers, and annotated examples.
- [rattlings](https://github.com/fkodom/rattlings) - Small rustlings-style exercises for reading and writing Rattle, not yet checked by the compiler.

### Libraries and Applications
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

### Proofs in AnTT
- [percolator-antt](https://github.com/aeyakovenko/percolator-antt) - Ports part of a perpetuals protocol's Lean proofs to AnTT and grades each theorem against the original.
- [svm-antt](https://github.com/aeyakovenko/svm-antt) - A model of the Solana runtime and a certificate checker in AnTT, ported from Lean.
- [proofscope](https://github.com/dabeeruhlaq12-cell/proofscope) - Compares dependency graphs and axioms between Lean's Mathlib and its AnTT translation.

### Ports and Backends
- [rattle-wasm](https://github.com/mikamika06/rattle-wasm) - An unverified WebAssembly backend that matches the output of the upstream example programs.
- [Rattle for arm64 macOS](https://github.com/punnerud/rattle-macos) - A port to native Apple Silicon that runs small programs, with proofs skipped for now.
- [rattle-alu](https://github.com/innovisora-ai/rattle-alu) - Compiles an 8-bit Rattle ALU to Verilog with Google XLS, with exhaustive tests.
- [elf-in-browser](https://github.com/mikamika06/elf-in-browser) - Runs Rattle-built x86-64 executables in the browser through a WebAssembly emulator.
- [Rattle on QEMU Q35](https://github.com/9elements/rattle-qemu-boot/tree/main/firmware/q35) - Firmware in Rattle that boots Linux on QEMU's Q35 machine, with partial proofs and a feasibility study of verifying firmware.

## Getting a compiler
Upstream has no official releases or prebuilt binary. Our unofficial release rattle-3237c1496bb7 (image ghcr.io/ngmisl/rattle-toolchain) skips the bootstrap and needs 16 GiB to use. Bootstrap from source needs 32 GiB: upstream estimates 4-6 hours on 12 cores; ours took 3h 9m on 12 cores and left 7.4 GB of stage output (rattle-toolchain README estimate: about 60 GB of disk in total).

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
