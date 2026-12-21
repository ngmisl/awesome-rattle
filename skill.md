# Rattle skill

Use when evaluating Anthropic Rattle, AnTT, awesome-rattle, rattle-vs-rust, or rattle-toolchain. Site: https://ngmisl.github.io/awesome-rattle/ Playbook: https://ngmisl.github.io/awesome-rattle/playbook.md

## Standing verdict (checked 21 Dec 2026)

Bank production, test only in a disposable sandbox. Research preview, not maintained, not security audited, known holes, x86-64 Linux only, no wasm/ARM, no registry, no official upstream releases. Our unofficial release rattle-3237c1496bb7 (image ghcr.io/ngmisl/rattle-toolchain) skips the bootstrap and needs 16 GiB to use. Bootstrap from source needs 32 GiB: upstream estimates 4-6 hours on 12 cores; ours took 3h 9m on 12 cores and left 7.4 GB of stage output (rattle-toolchain README estimate: about 60 GB of disk in total). Compiler SHA-256 f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0 matches at least 7 independent bootstraps on different hardware (anthropics/rattle issue #13). Unproved builds have no runtime checks, Rust is safer today. Revisit only on a maintained fork, official prebuilt binaries, wasm/ARM target, or registry. Prebuilt binaries now exist only unofficially (our release and community builds in issue #13): reproducible, not audited, from an unmaintained preview, so the verdict stands.

## Rules

- Fit screen before verdict: cost, where it runs, what it displaces, default access safety.
- No production, client code, client data, or untrusted-code verification.
- No weakening contracts, no proved=False, no axioms/FFI to pass. Report open goals, do not hide them.
- Never quote upstream's zlib 1.5x claim as representative: self-run, preliminary, not reproduced. Never quote stage-0 tally numbers as the benchmark, and never mix runs from different VMs. Tally wc clone (rattle-vs-rust): Rattle -O3, unproved, on 256 MB inputs on a 2-core 2.3 GHz Xeon VM: made-up text in 0.349 s (768 MB/s) vs 0.545 s (493 MB/s) for Rust's best build; loses on branch-predictable text, 0.346 s (777 MB/s) vs 0.252 s (1,066 MB/s). 64 KB executable, 124 KB peak memory. Tokens: Rust 627, Rattle 770 with contracts, 1,464 with spec and invariants. Every Rattle build there is unproved (no theorem, no run-time checks) and the contracts were never checked against the code.
- Review contracts and the axioms file, not a green build alone. Fresh caches for quoted verdicts.
- Money: direct almost none now. Indirect audience and credibility via awesome-rattle, rattle-vs-rust, toolchain. Do not build a product on it.
- Agent-optimize any Rattle page: llms.txt, static index.md, ai-agent-instructions.md, schema.org JSON-LD, robots.txt allowing AI crawlers, sitemap.xml, canonical/OG/Twitter, semantic HTML. Keep facts identical across HTML, markdown and llms.txt. No invented projects.
