# Lean 4 / Mathlib Formalization Modules

This folder contains the exact Lean 4 formalization module(s) backing this paper
(zero `sorry`, zero custom axioms, zero `native_decide`).

Because these modules import Mathlib4 and shared definitions from the full
formalization library, to compile and verify them with `lake build`, clone the
parent workspace at the pinned verified commit `65939e6`:

```bash
git clone https://github.com/Elouderb/operator_theory.git
cd operator_theory
git checkout 65939e6
cd lean
lake build
```

All Lean 4 files preserve their original Apache-2.0 headers for upstream
Mathlib4 compatibility.
