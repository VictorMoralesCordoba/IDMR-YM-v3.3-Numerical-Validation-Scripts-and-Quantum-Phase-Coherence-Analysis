# scan_damping.py
# Fase 3.2 — Análisis paramétrico: barrido de amortiguamiento (alpha)
# Calcula frecuencia dominante y energía de pico ΔE_PTP para cada valor de alpha

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

def generate_signal(A=8, alpha=0.02, t_max=10, Nt=2000):
    """
    Genera una señal tipo IDMR sintética con amortiguamiento exponencial.
    """
    t = np.linspace(0, t_max, Nt)
    freq = 1.0  # frecuencia base
    signal = A * np.exp(-alpha * t) * np.sin(2 * np.pi * freq * t)
    return t, signal

def analyze_frequency(t, signal):
    """
    Calcula la frecuencia dominante mediante FFT y el pico ΔE_PTP.
    """
    dt = t[1] - t[0]
    fft_vals = np.fft.rfft(signal)
    freqs = np.fft.rfftfreq(len(signal), dt)
    idx_max = np.argmax(np.abs(fft_vals))
    f_dom = freqs[idx_max]
    deltaE = np.ptp(signal)
    return f_dom, deltaE

if __name__ == "__main__":
    # === Configuración general ===
    output_dir = r"C:\Users\nuria\OneDrive\Escritorio\3.3"
    alphas = [0.02, 0.05, 0.1]
    A = 8.0

    results = []

    for alpha in alphas:
        t, signal = generate_signal(A, alpha)
        f_dom, deltaE = analyze_frequency(t, signal)
        results.append({"alpha": alpha, "f_dom": f_dom, "DeltaE_PTP": deltaE})
        print(f"[INFO] alpha={alpha:.3f} → f_dom={f_dom:.3f}, ΔE_PTP={deltaE:.3f}")

    # Guardar resultados en CSV
    df = pd.DataFrame(results)
    csv_file = os.path.join(output_dir, "alpha_vs_frequency.csv")
    df.to_csv(csv_file, index=False)
    print(f"[INFO] Results saved to {csv_file}")

    # === Gráfico ===
    fig, ax1 = plt.subplots(figsize=(6,4))

    color = 'tab:blue'
    ax1.set_xlabel("Damping coefficient α")
    ax1.set_ylabel("f_dom [a.u.]", color=color)
    ax1.plot(df["alpha"], df["f_dom"], 'o-', color=color, label="f_dom")
    ax1.tick_params(axis='y', labelcolor=color)

    ax2 = ax1.twinx()
    color = 'tab:orange'
    ax2.set_ylabel("ΔE_PTP [a.u.]", color=color)
    ax2.plot(df["alpha"], df["DeltaE_PTP"], 's--', color=color, label="ΔE_PTP")
    ax2.tick_params(axis='y', labelcolor=color)

    plt.title("Damping Scan — IDMR–YM v3.3")
    fig.tight_layout()

    plot_file = os.path.join(output_dir, "idmr_v3.3_alpha_scan.png")
    plt.savefig(plot_file, dpi=300)
    plt.close()
    print(f"[INFO] Plot saved to {plot_file}")
