# check_norm.py
# Script para monitorear la norma de psi_std y psi_idmr usando datos reales
# Guarda CSV y genera gráfico de evolución de la norma

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

def check_norm(psi_std, psi_idmr, t_array, output_dir="../outputs"):
    """
    Calcula y guarda la norma de psi_std y psi_idmr.
    
    Parámetros:
        psi_std : ndarray (Nt, Nx)
            Onda estándar.
        psi_idmr : ndarray (Nt, Nx)
            Onda IDMR.
        t_array : ndarray (Nt,)
            Array de tiempos.
        output_dir : str
            Carpeta donde se guardan los archivos.
    """

    # Crear carpeta si no existe
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Calcular normas
    norm_std = np.sum(np.abs(psi_std)**2, axis=1)
    norm_idmr = np.sum(np.abs(psi_idmr)**2, axis=1)

    # Guardar en CSV
    df = pd.DataFrame({
        "t": t_array,
        "Norm_std": norm_std,
        "Norm_idmr": norm_idmr
    })
    df.to_csv(f"{output_dir}/norm.csv", index=False)
    print(f"[INFO] Norm CSV saved to {output_dir}/norm.csv")

    # Graficar
    plt.figure(figsize=(6,4))
    plt.plot(t_array, norm_std, label="Standard")
    plt.plot(t_array, norm_idmr, label="IDMR")
    plt.xlabel("Time")
    plt.ylabel("Norm")
    plt.title("Norm Evolution")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{output_dir}/idmr_v3.3_norm.png", dpi=300)
    plt.close()
    print(f"[INFO] Norm plot saved to {output_dir}/idmr_v3.3_norm.png")


# === Cargar datos reales ===
if __name__ == "__main__":
    # Ajusta la ruta y el nombre del archivo .npz según tu proyecto
    data_file = "../outputs/simulation_results.npz"
    data = np.load(data_file)
    
    psi_std = data["psi_std"]
    psi_idmr = data["psi_idmr"]
    t_array = data["t_array"]

    # Ejecutar la función de monitoreo de norma
    check_norm(psi_std, psi_idmr, t_array)
