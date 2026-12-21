# HLTH-20120: Pure Lean 4 Formal Resolution of HLTH-20120: Global Healthy Aging, Dependency Ratio Offset, and WHO Intrinsic Capacity-Environment Fit

[![Verify Lean 4](https://github.com/sntntHb/hlth-20120-global-healthy-aging-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20120-global-healthy-aging-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20120** (Colette Browning, Marcia Ory, SangNam Ahn, and Shane Thomas, *"Grand challenge: addressing the global challenge of healthy aging"*, *Frontiers in Public Health*, 2025, `doi:10.3389/fpubh.2025.1657102`).

## Verification
```bash
lean -o GlobalHealthyAgingResolution.olean GlobalHealthyAgingResolution.lean
python3 verify_all.py
```
