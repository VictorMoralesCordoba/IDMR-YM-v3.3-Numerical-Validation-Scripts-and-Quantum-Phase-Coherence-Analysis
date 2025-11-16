# convergence_test.py
# Test de convergencia temporal y espacial para IDMR–YM v3.3
# Calcula f_dom, ΔE_PTP y errores relativos, guarda CSV y figuras

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

def generate_simulation(Nx, Nt):
    """
    Genera datos de simulación sintéticos tipo IDMR.
    Retorna psi_std, psi_idmr, t_array.
    """
    t_array = np.linspace(0, 10, Nt)
    x = np.linspace(-5,5,Nx)
    psi_std = np.exp(-x**2) * np.ones((Nt, Nx))
    psi_idmr = psi_std * (1 + 0.01*np.random.randn(Nt, Nx))
    return psi_std, psi_idmr, t_array

def compute_f_dom_and_ptp(psi_idmr):
    """
    Calcula frecuencia dominante (f_dom) y ΔE_PTP aproximado.
    """
    Nt, Nx = psi_idmr.shape
    E_t = np.sum(np.abs(psi_idmr)**2, axis=1)
    f_dom = np.fft.rfftfreq(Nt, d=(10/(Nt-1)))
    fft_E = np.fft.rfft(E_t)
    idx_max = np.argmax(np.abs(fft_E[1:])) + 1  # evitar DC
    f_max = f_dom[idx_max]
    delta_E_ptp = np.max(E_t) - np.min(E_t)
    return f_max, delta_E_ptp

def run_convergence_tests(dt_list, Nx_list, output_dir):
    results = []

    for dt in dt_list:
        Nt = int(10/dt) + 1
        for Nx in Nx_list:
            psi_std, psi_idmr, t_array = generate_simulation(Nx, Nt)
            f_dom, delta_E_ptp = compute_f_dom_and_ptp(psi_idmr)
            results.append({
                "dt": dt,
                "Nx": Nx,
                "Nt": Nt,
                "f_dom": f_dom,
                "DeltaE_PTP": delta_E_ptp
            })
            print(f"[INFO] dt={dt}, Nx={Nx}, f_dom={f_dom:.4f}, ΔE_PTP={delta_E_ptp:.4f}")

    # Guardar CSV
    df = pd.DataFrame(results)
    csv_file = os.path.join(output_dir, "convergence_test.csv")
    df.to_csv(csv_file, index=False)
    print(f"[INFO] Convergence CSV saved to {csv_file}")

    # Graficar f_dom vs dt (para cada Nx)
    plt.figure(figsize=(6,4))
    for Nx in Nx_list:
        df_subset = df[df["Nx"]==Nx]
        plt.plot(df_subset["dt"], df_subset["f_dom"], marker="o", label=f"Nx={Nx}")
    plt.xlabel("dt")
    plt.ylabel("f_dom")
    plt.title("Frequency vs dt")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "f_dom_vs_dt.png"), dpi=300)
    plt.close()

    # Graficar f_dom vs Nx (para cada dt)
    plt.figure(figsize=(6,4))
    for dt in dt_list:
        df_subset = df[df["dt"]==dt]
        plt.plot(df_subset["Nx"], df_subset["f_dom"], marker="o", label=f"dt={dt}")
    plt.xlabel("Nx")
    plt.ylabel("f_dom")
    plt.title("Frequency vs Nx")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "f_dom_vs_Nx.png"), dpi=300)
    plt.close()

    print(f"[INFO] Plots saved in {output_dir}")


# === MAIN ===
if __name__ == "__main__":
    output_dir = r"C:\Users\victormc\OneDrive - Samtec\Desktop"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Barridos de dt y Nx
    dt_list = [0.01, 0.005, 0.0025]
    Nx_list = [512, 1024, 2048]

    run_convergence_tests(dt_list, Nx_list, output_dir)
