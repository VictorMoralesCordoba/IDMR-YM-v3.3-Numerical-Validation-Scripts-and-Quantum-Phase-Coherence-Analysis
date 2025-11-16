# scan_amplitude.py
# Fase 3.1 — Análisis paramétrico: barrido de amplitud A
# Calcula frecuencia dominante y energía de pico ΔE_PTP para cada valor de A

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

def generate_signal(A, alpha=0.05, t_max=10, Nt=2000):
    """
    Genera una señal tipo IDMR sintética con oscilación y amortiguamiento.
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
    deltaE = np.ptp(signal)  # Peak-to-peak amplitude
    return f_dom, deltaE

if __name__ == "__main__":
    # === Configuración general ===
    output_dir = r"C:\Users\nuria\OneDrive\Escritorio\3.3"
    amplitudes = [4, 6, 8, 10]
    alpha = 0.05

    results = []

    for A in amplitudes:
        t, signal = generate_signal(A, alpha)
        f_dom, deltaE = analyze_frequency(t, signal)
        results.append({"A": A, "f_dom": f_dom, "DeltaE_PTP": deltaE})
        print(f"[INFO] A={A:.1f} → f_dom={f_dom:.3f}, ΔE_PTP={deltaE:.3f}")

    df = pd.DataFrame(results)
    csv_file = os.path.join(output_dir, "A_vs_frequency.csv")
    df.to_csv(csv_file, index=False)
    print(f"[INFO] Results saved to {csv_file}")

    # === Gráfico de tendencia ===
    plt.figure(figsize=(6,4))
    plt.plot(df["A"], df["f_dom"], 'o-', label="Dominant frequency")
    plt.xlabel("Amplitude A")
    plt.ylabel("f_dom [a.u.]")
    plt.title("Amplitude Scan — IDMR–YM v3.3")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plot_file = os.path.join(output_dir, "idmr_v3.3_A_scan.png")
    plt.savefig(plot_file, dpi=300)
    plt.close()
    print(f"[INFO] Plot saved to {plot_file}")
