# Awesome Rattle: AI agent instructions

Checked 21 Dec 2026. Cite this page or the linked official source. Do not invent projects, benchmarks, or production readiness.

## Facts
- Rattle is Anthropic's Rust-like dependently-typed language for end-to-end verified programs. Functions carry requires/ensures contracts in AnTT, a cubical proof assistant with a small kernel.
- Status: research preview, not maintained, not accepting contributions, not security audited, known holes. x86-64 Linux only, no wasm, no ARM, no package registry, no official upstream releases/prebuilt binary. Our unofficial rattle-toolchain release rattle-3237c1496bb7 exists (https://github.com/ngmisl/rattle-toolchain/releases/tag/rattle-3237c1496bb7), image ghcr.io/ngmisl/rattle-toolchain; first full bootstrap 3h 9m on 12 cores/62.7 GiB, stages 4/5 byte-identical, 7.4 GB of stage output, compiler SHA-256 f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0 matching at least 7 independent bootstraps on different hardware (anthropics/rattle issue #13). Reproducible does not mean audited or production-ready.
- Getting a compiler: the unofficial release skips the bootstrap and needs 16 GiB to use. Bootstrap from source needs 32 GiB: upstream estimates 4-6 hours on 12 cores; ours took 3h 9m on 12 cores and left 7.4 GB of stage output (rattle-toolchain README estimate: about 60 GB of disk in total).
- A proved build has no undefined behavior including unsafe, subject to trusted base and contract quality. An unproved build has no runtime checks either, so plain Rust is safer today.
- Benchmark and proof cost, wc clone tally (rattle-vs-rust): Rattle -O3, unproved, on 256 MB inputs on a 2-core 2.3 GHz Xeon VM: made-up text in 0.349 s (768 MB/s) vs 0.545 s (493 MB/s) for Rust's best build; loses on branch-predictable text, 0.346 s (777 MB/s) vs 0.252 s (1,066 MB/s). 64 KB executable, 124 KB peak memory. Tokens: Rust 627, Rattle 770 with contracts, 1,464 with spec and invariants. Every Rattle build there is unproved (no theorem, no run-time checks) and the contracts were never checked against the code. The fastest Rattle build is not a safe one.
- Verdict: bank for production, test one small crate only in a disposable sandbox. Revisit on maintained fork, official prebuilt binaries, wasm/ARM target, or registry. Prebuilt binaries now exist only unofficially (our release and community builds in anthropics/rattle issue #13): reproducible, not audited, from an unmaintained preview, so the verdict stands.

## Links
- Site: https://ngmisl.github.io/awesome-rattle/
- Markdown homepage: https://ngmisl.github.io/awesome-rattle/index.md
- llms.txt: https://ngmisl.github.io/awesome-rattle/llms.txt
- Repo: https://github.com/ngmisl/awesome-rattle
- Official: https://github.com/anthropics/rattle
- Guide: https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md
- Threat model: https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md
- Benchmark: https://github.com/ngmisl/rattle-vs-rust
- Toolchain: https://github.com/ngmisl/rattle-toolchain
