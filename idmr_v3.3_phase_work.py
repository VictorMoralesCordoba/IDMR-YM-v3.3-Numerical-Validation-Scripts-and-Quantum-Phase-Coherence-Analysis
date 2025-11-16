# ===============================================================
# idmr_v3.3_phase_work.py
# Phase 2 — Compute total energy and IDMR field work
# ===============================================================

import numpy as np
import matplotlib.pyplot as plt
import os
import pandas as pd

def compute_energy_and_work(psi_std, psi_idmr, t_array, output_dir):
    """
    Compute total energy and accumulated work for Standard and IDMR systems.
    
    Parameters
    ----------
    psi_std : ndarray (Nt, Nx)
        Standard wavefunction array.
    psi_idmr : ndarray (Nt, Nx)
        IDMR wavefunction array.
    t_array : ndarray (Nt,)
        Time array.
    output_dir : str
        Directory to save outputs.
    """

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    Nt, Nx = psi_std.shape
    dx = 2.0 / Nx       # Domain [-1,1]
    dt = t_array[1] - t_array[0]

    # --- 1. Define a simple synthetic potential ---
    x = np.linspace(-1, 1, Nx)
    V_std = 0.5 * x**2                         # Harmonic potential
    V_idmr = 0.5 * x**2 + 0.05 * np.sin(2*np.pi*t_array[:, None])  # Time-dependent IDMR term

    # --- 2. Compute energy densities ---
    # Gradient operator (finite difference)
    def kinetic_energy(psi):
        dpsi_dx = np.gradient(psi, dx, axis=1)
        return np.sum(np.abs(dpsi_dx)**2, axis=1) * dx

    def potential_energy(psi, V):
        return np.sum(np.abs(psi)**2 * V, axis=1) * dx

    E_kin_std = kinetic_energy(psi_std)
    E_pot_std = potential_energy(psi_std, V_std)
    E_total_std = E_kin_std + E_pot_std

    E_kin_idmr = kinetic_energy(psi_idmr)
    E_pot_idmr = potential_energy(psi_idmr, V_idmr)
    E_total_idmr = E_kin_idmr + E_pot_idmr

    # --- 3. Compute work of the IDMR field ---
    # Time derivative of V_idmr averaged over space
    dVdt = np.gradient(V_idmr, dt, axis=0)
    W_idmr = np.cumsum(np.mean(dVdt, axis=1)) * dt

    # --- 4. Save results to CSV ---
    df = pd.DataFrame({
        "t": t_array,
        "E_total_std": E_total_std,
        "E_total_idmr": E_total_idmr,
        "Work_IDMR": W_idmr
    })
    csv_file = os.path.join(output_dir, "energy_work.csv")
    df.to_csv(csv_file, index=False)
    print(f"[INFO] Energy and work data saved to {csv_file}")

    # --- 5. Plot results ---
    plt.figure(figsize=(7,5))
    plt.plot(t_array, E_total_std, label="E_total (Standard)", color="blue")
    plt.plot(t_array, E_total_idmr, label="E_total (IDMR)", color="orange")
    plt.plot(t_array, W_idmr, label="Work (IDMR)", color="green", linestyle="--")
    plt.xlabel("Time")
    plt.ylabel("Energy / Work")
    plt.title("Total Energy and IDMR Field Work — Phase 2")
    plt.legend()
    plt.tight_layout()

    plot_file = os.path.join(output_dir, "idmr_v3.3_energy_work.png")
    plt.savefig(plot_file, dpi=300)
    plt.close()
    print(f"[INFO] Energy–Work plot saved to {plot_file}")


# === MAIN EXECUTION ===
if __name__ == "__main__":
    # Update to your current working directory
    output_dir = r"C:\Users\nuria\OneDrive\Escritorio\3.3"
    data_file = os.path.join(output_dir, "simulation_results.npz")

    # Verify data file exists
    if not os.path.exists(data_file):
        raise FileNotFoundError(f"{data_file} not found. Run generate_test_data.py first.")

    # Load data
    data = np.load(data_file)
    psi_std = data["psi_std"]
    psi_idmr = data["psi_idmr"]
    t_array = data["t_array"]

    # Compute and save results
    compute_energy_and_work(psi_std, psi_idmr, t_array, output_dir)
