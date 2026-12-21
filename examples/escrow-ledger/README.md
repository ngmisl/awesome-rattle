# Escrow ledger - a Rattle crate with a real spec

Milestone escrow core: `remaining`, `releasable`, `release`.
Contracts state the invariant money people actually care about:
released never exceeds held, remaining + paid = total.

## Honest verification status (21 Dec 2026)

- `reference/escrow.rs`: plain Rust with example figures, re-run
  21 Dec 2026 with rustc 1.100.1. `rustc --test` runs 2 tests,
  both pass. Demo output of
  `rustc --edition 2021 -O escrow.rs -o /tmp/escrow && /tmp/escrow`:

  ```
  total=1000000 paid=400000 remaining=600000
  instalment 10000 releasable=true
  after release paid=410000
  overdraw 700,000 releasable=false
  ```

- `../antt-escrow`: same theorems in AnTT alone. Checkable with a
  cargo-built `antt` binary, no Rattle bootstrap needed.
- `src/lib.rt`: Rattle crate following the official skill pattern.
  NOT yet verified. A compiler now exists: our unofficial
  [rattle-3237c1496bb7 release](https://github.com/ngmisl/rattle-toolchain/releases/tag/rattle-3237c1496bb7)
  (16 GiB to use), but this crate has not been run with it yet.
  The first run is expected to surface open goals, notably u32
  overflow in `releasable` when paid + amount wraps, which the Rust
  reference handles with checked_add and the contract must rule
  out. That is the point of the exercise: the proof finds what
  tests miss.

## Run the verified version

Copy `skills/rattle` and `skills/antt` from anthropics/rattle into
your agent tool first. Then from a Bazel module that overrides
`@rattle` to the repo's `rattle/` folder (see `tests/outside`):

```sh
bazel run //examples/escrow-ledger:escrow.dev   # open goals
bazel build //examples/escrow-ledger:escrow     # exit 0 = proved
```

Never weaken a contract to close a goal. Read the axioms file
after a green build; it must be empty.

AnTT checker build attempt on a 7 GiB VM, 19 Dec 2026: OOM in
antt-elab (release), still compiling after ~40 min across profiles.
Use a 32 GiB machine. Theorems above are unverified until then.
