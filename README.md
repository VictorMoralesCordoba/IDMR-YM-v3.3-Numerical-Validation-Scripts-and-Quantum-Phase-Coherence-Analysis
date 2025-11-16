Aquí tienes la versión final del `README.md` con todas las correcciones aplicadas, lista para Zenodo/arXiv:

```markdown
# IDMR–YM v3.3

**Author:** Víctor Eduardo Morales Córdoba  
**Affiliation:** Independent Researcher, Universidad Estatal a Distancia (UNED), Costa Rica  
**Email:** [vmorales@uned.cr](mailto:vmorales@uned.cr)  
**ORCID:** [0009-0000-8787-6141](https://orcid.org/0009-0000-8787-6141)  
**Creation Date:** 12 Nov 2025  
**Version:** 3.3  
**DOI:** to be minted in Zenodo

---

## Project Structure

```
IDMR_YM_v3.3/
│
├── simulation/   (Python scripts)
├── outputs/      (Generated figures and CSV files)
├── docs/         (LaTeX files, PDF, README)
└── metadata/     (DOI, ORCID, licenses)
```

---

## Project Description

This project implements the **IDMR–YM v3.3 model**, focused on:

- Numerical validation and norm consistency.  
- Quantum phase and work analysis.  
- Robustness under variations of parameters (A, α, p₀).  
- Full traceability using CSV files and script hashes.  
- Preparation for publication and DOI in Zenodo/arXiv.

---

## Dependencies

- Python ≥ 3.10  
- NumPy ≥ 1.25  
- SciPy ≥ 1.11  
- Matplotlib ≥ 3.8  
- pandas ≥ 2.0  

> Recommended: create a **virtual environment** for reproducibility:

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install numpy scipy matplotlib pandas
```

---

## Running the Scripts

### 1. Generate Test Data

Run the synthetic data generator to produce the `.npz` dataset used by other scripts:

```bash
python simulation/generate_test_data.py
```

This script will create `simulation_results.npz` in the `outputs/` directory.

---

### 2. Apply Absorbing Mask and Monitor Norm

```bash
python simulation/check_norm_with_mask.py
```

This script:

* Loads the generated `simulation_results.npz` file.  
* Applies an **absorbing Gaussian mask** at the spatial domain boundaries.  
* Calculates and plots the time evolution of the norm for both `ψ_std` and `ψ_idmr`.  
* Saves:  
  * `norm_masked.csv`  
  * `idmr_v3.3_norm_masked.png`

---

## Results and Interpretation

* The **Standard (ψ_std)** signal maintains a stable norm across time.  
* The **IDMR** signal shows controlled fluctuations due to Gaussian noise injection.  
* The **absorbing mask** eliminates boundary reflections and improves physical realism.  
* The **convergence analysis** confirms a quadratic ($$p \approx 2$$) order, validating the numerical kernel.

---

## Phase 1 Summary

Phase 1 validated the **numerical stability** (norm conservation) and **accuracy** (quadratic convergence) of the IDMR–YM v3.3 framework.  
This forms the foundation for **Phase 2 – Energy and Quantum Phase Analysis** and **Phase 3 – Parametric Robustness**.

---

## Related Works and DOIs

| Module           | Title                                             | DOI                                                                |
| ---------------- | ------------------------------------------------- | ------------------------------------------------------------------ |
| **IDMR–YM**      | Quantum Coherent Control via Temporal Modulation  | [10.5281/zenodo.17288234](https://doi.org/10.5281/zenodo.17288234) |
| **IDMR–MIRM**    | Modulated Interference Resonance Mechanism        | [10.5281/zenodo.17573792](https://doi.org/10.5281/zenodo.17573792) |
| **IDMR–Unified** | Unified Framework for Synthetic Quantum Coherence | [10.5281/zenodo.17573738](https://doi.org/10.5281/zenodo.17573738) |

---

## License

**Creative Commons Attribution–NonCommercial–NoDerivatives 4.0 International**  
(CC BY-NC-ND 4.0)

---

## Statement of Significance

This repository consolidates the **IDMR–YM v3.3 numerical validation framework**.  
It enables reproducible quantum simulations, verifies energy and phase coherence,  
and establishes the foundation for experimental extensions in synthetic time–coherence fields.  
All scripts are self-documented, open for peer inspection, and compatible with Zenodo and arXiv standards.
```