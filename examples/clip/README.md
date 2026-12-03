# A shared Clip with per-use transpose

A small meaning store to show the format. One saved Clip has several uses. Playback transposes copied notes; persistence still writes the source notes. An explicit commit transform changes the source on purpose, which is the counterexample to the read-time Pattern.

`.conceptor/meaning/` holds the Clip Concept (the invariant, its exception and why it exists), a Lens that maps each role to code in several languages, and the Pattern. The Lens checks are ordinary commands; from this directory run `node checks/playback.mjs`, `python -B checks/persistence.py`, and `node checks/rust-playback.mjs` (needs `rustc`). They cover the JS, Python and Rust behavior, not the C#, TSX or browser code.

Try judging a change against it: "make playback write the transposed notes back to the saved Clip" is a break of the Clip's invariant, while "add a Rust exporter that reads the source notes" is a realization.
