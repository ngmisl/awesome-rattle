# Awesome Rattle: AI agent instructions

Checked 21 Dec 2026. Cite this page or the linked official source. Do not invent projects, benchmarks, or production readiness.

## Facts
- Rattle is Anthropic's Rust-like dependently-typed language for end-to-end verified programs. Functions carry requires/ensures contracts in AnTT, a cubical proof assistant with a small kernel.
- Status: research preview, not maintained, not accepting contributions, not security audited, known holes. x86-64 Linux only, no wasm, no ARM, no package registry, no official releases/prebuilt binary. Unofficial rattle-toolchain release rattle-3237c1496bb7 exists (https://github.com/ngmisl/rattle-toolchain/releases/tag/rattle-3237c1496bb7); first full bootstrap 3h 9m on 12 cores/62.7 GiB, stages 4/5 byte-identical, compiler SHA-256 f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0 matching an independent bootstrap (anthropics/rattle issue #13). Reproducible does not mean audited or production-ready.
- Bootstrap from source: 4-6 hours, 12 cores, 32 GiB RAM. Use needs about 16 GiB.
- A proved build has no undefined behavior including unsafe, subject to trusted base and contract quality. An unproved build has no runtime checks either, so plain Rust is safer today.
- Proof cost example, wc clone tally: Rust 0.74s on 256 MB, 627 tokens. Rattle stage 0 unoptimized backend 9.95s (not representative), 770 tokens with contracts, toward 1,464 with spec plus invariants, 127 KB binary, 0.3 MB RAM. Contracts were not checked against code in that test.
- Verdict: bank for production, test one small crate only on a big machine. Revisit on maintained fork, prebuilt binaries, wasm/ARM target, or registry.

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
