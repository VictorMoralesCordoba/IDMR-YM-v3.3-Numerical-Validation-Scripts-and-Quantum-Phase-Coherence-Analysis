# check_norm_with_mask.py
# Script para monitorear la norma de psi_std y psi_idmr con máscara absorbente
# Guarda CSV y genera gráfico de evolución de la norma

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

def apply_absorbing_mask(psi, sigma=0.1):
    """
    Aplica una máscara absorbente tipo gaussiana en los extremos del dominio espacial.

    Parámetros:
        psi : ndarray (Nt, Nx)
            Onda a enmascarar.
        sigma : float
            Anchura de la gaussiana en fracción del dominio.
    
    Retorna:
        psi_masked : ndarray
            Onda con máscara absorbente aplicada.
    """
    Nt, Nx = psi.shape
    x = np.linspace(-1, 1, Nx)
    mask = np.exp(-((x/np.max(np.abs(x)))**2) / sigma**2)
    psi_masked = psi * mask  # broadcast automático
    return psi_masked

def check_norm(psi_std, psi_idmr, t_array, output_dir, sigma=0.1):
    """
    Calcula y guarda la norma de psi_std y psi_idmr, aplicando máscara absorbente.
    
    Parámetros:
        psi_std : ndarray (Nt, Nx)
            Onda estándar.
        psi_idmr : ndarray (Nt, Nx)
            Onda IDMR.
        t_array : ndarray (Nt,)
            Array de tiempos.
        output_dir : str
            Carpeta donde se guardan los archivos.
        sigma : float
            Anchura de la máscara absorbente.
    """

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Aplicar máscara
    psi_std_masked = apply_absorbing_mask(psi_std, sigma)
    psi_idmr_masked = apply_absorbing_mask(psi_idmr, sigma)

    # Calcular normas
    norm_std = np.sum(np.abs(psi_std_masked)**2, axis=1)
    norm_idmr = np.sum(np.abs(psi_idmr_masked)**2, axis=1)

    # Guardar en CSV
    df = pd.DataFrame({
        "t": t_array,
        "Norm_std": norm_std,
        "Norm_idmr": norm_idmr
    })
    csv_file = os.path.join(output_dir, "norm_masked.csv")
    df.to_csv(csv_file, index=False)
    print(f"[INFO] Norm CSV saved to {csv_file}")

    # Graficar
    plt.figure(figsize=(6,4))
    plt.plot(t_array, norm_std, label="Standard")
    plt.plot(t_array, norm_idmr, label="IDMR")
    plt.xlabel("Time")
    plt.ylabel("Norm")
    plt.title("Norm Evolution with Absorbing Mask")
    plt.legend()
    plt.tight_layout()
    plot_file = os.path.join(output_dir, "idmr_v3.3_norm_masked.png")
    plt.savefig(plot_file, dpi=300)
    plt.close()
    print(f"[INFO] Norm plot saved to {plot_file}")


# === MAIN ===
if __name__ == "__main__":
    # Ruta absoluta al escritorio
    output_dir = r"C:\Users\victormc\OneDrive - Samtec\Desktop"
    data_file = os.path.join(output_dir, "simulation_results.npz")

    # Verificar que el archivo exista
    if not os.path.exists(data_file):
        raise FileNotFoundError(f"{data_file} not found. Run generate_test_data.py first.")

    # Cargar datos
    data = np.load(data_file)
    psi_std = data["psi_std"]
    psi_idmr = data["psi_idmr"]
    t_array = data["t_array"]

    # Ejecutar la función con sigma=0.1
    check_norm(psi_std, psi_idmr, t_array, output_dir, sigma=0.1)
