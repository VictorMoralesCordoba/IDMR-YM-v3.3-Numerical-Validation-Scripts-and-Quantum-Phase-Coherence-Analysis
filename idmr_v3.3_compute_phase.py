# compute_phase.py
# Calcula la fase cuántica relativa entre psi_std y psi_idmr
# Guarda los datos en CSV y genera la figura idmr_v3.3_phase.png

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

def compute_phase_overlap(psi_std, psi_idmr):
    """
    Calcula el solapamiento complejo <psi_std | psi_idmr> y su fase en función del tiempo.

    Parámetros:
        psi_std : ndarray (Nt, Nx)
        psi_idmr : ndarray (Nt, Nx)

    Retorna:
        phase_array : ndarray (Nt,)
            Fase relativa Φ(t)
        overlap_mod : ndarray (Nt,)
            Módulo del solapamiento |<ψ_std|ψ_idmr>|
    """
    overlap = np.sum(np.conjugate(psi_std) * psi_idmr, axis=1)
    phase_array = np.unwrap(np.angle(overlap))
    overlap_mod = np.abs(overlap)
    return phase_array, overlap_mod


if __name__ == "__main__":
    # === Configuración ===
    output_dir = r"C:\Users\nuria\OneDrive\Escritorio\3.3"
    data_file = os.path.join(output_dir, "simulation_results.npz")

    # Verificar archivo de datos
    if not os.path.exists(data_file):
        raise FileNotFoundError(f"{data_file} not found. Run generate_test_data.py first.")

    # Cargar datos simulados
    data = np.load(data_file)
    psi_std = data["psi_std"]
    psi_idmr = data["psi_idmr"]
    t_array = data["t_array"]

    # Calcular fase y módulo del solapamiento
    phase_array, overlap_mod = compute_phase_overlap(psi_std, psi_idmr)

    # Guardar resultados en CSV
    df = pd.DataFrame({
        "t": t_array,
        "Phase": phase_array,
        "Overlap_mod": overlap_mod
    })
    csv_file = os.path.join(output_dir, "phase_data.csv")
    df.to_csv(csv_file, index=False)
    print(f"[INFO] Phase data saved to {csv_file}")

    # Graficar resultados
    plt.figure(figsize=(6,4))
    plt.plot(t_array, phase_array, label="Phase Φ(t)", color='tab:blue')
    plt.xlabel("Time")
    plt.ylabel("Phase [rad]")
    plt.title("Quantum Phase Evolution (IDMR–YM v3.3)")
    plt.legend()
    plt.tight_layout()

    plot_file = os.path.join(output_dir, "idmr_v3.3_phase.png")
    plt.savefig(plot_file, dpi=300)
    plt.close()
    print(f"[INFO] Phase plot saved to {plot_file}")
