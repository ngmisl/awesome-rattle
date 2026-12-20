# Rattle skill

Use when evaluating Anthropic Rattle, AnTT, awesome-rattle, rattle-vs-rust, or rattle-toolchain. Site: https://ngmisl.github.io/awesome-rattle/ Playbook: https://ngmisl.github.io/awesome-rattle/playbook.md

## Standing verdict (checked 20 Dec 2026)

Bank production, test only in a disposable sandbox. Research preview, not maintained, not security audited, known holes, x86-64 Linux only, no wasm/ARM, no registry/releases, bootstrap 4-6 hours / 32 GiB. Unproved builds have no runtime checks, Rust is safer today. Revisit only on a maintained fork, prebuilt binaries, wasm/ARM target, or registry.

## Rules

- Fit screen before verdict: cost, where it runs, what it displaces, default access safety.
- No production, client code, client data, or untrusted-code verification.
- No weakening contracts, no proved=False, no axioms/FFI to pass. Report open goals, do not hide them.
- Never quote the zlib 1.5x / O3 claims or a 9.95s tally run as representative: self-run preliminary / unoptimized bootstrap backend. Tally wc clone: Rust 0.74s, 627 tokens; Rattle 770-1,464 tokens, 127 KB, 0.3 MB RAM, contracts unchecked.
- Review contracts and the axioms file, not a green build alone. Fresh caches for quoted verdicts.
- Money: direct almost none now. Indirect audience and credibility via awesome-rattle, rattle-vs-rust, toolchain. Do not build a product on it.
- Agent-optimize any Rattle page: llms.txt, static index.md, ai-agent-instructions.md, schema.org JSON-LD, robots.txt allowing AI crawlers, sitemap.xml, canonical/OG/Twitter, semantic HTML. Keep facts identical across HTML, markdown and llms.txt. No invented projects.
