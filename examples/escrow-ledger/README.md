# Escrow ledger - a Rattle crate with a real spec

Milestone escrow core: `remaining`, `releasable`, `release`.
Contracts state the invariant money people actually care about:
released never exceeds held, remaining + paid = total.

## Honest verification status (19 Dec 2026)

- `reference/escrow.rs`: plain Rust, compiled and tested on the
  Muse VM (rustc 1.99.1). 2 tests pass. Demo output:
  total=1150000 paid=483000 remaining=667000, instalment 11500
  releasable, overdraw 700000 refused.
- `../antt-escrow`: same theorems in AnTT alone. Checkable with a
  cargo-built `antt` binary, no Rattle bootstrap needed.
- `src/lib.rt`: Rattle crate following the official skill pattern.
  NOT yet verified: bootstrapping the compiler needs 32 GiB and
  4-6 hours (this VM has 7 GiB). First run on a suitable machine
  is expected to surface open goals, notably u32 overflow in
  `releasable` when paid + amount wraps, which the Rust reference
  handles with checked_add and the contract must rule out. That
  is the point of the exercise: the proof finds what tests miss.

## Run the verified version (when a compiler exists)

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
