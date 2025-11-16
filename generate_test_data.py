# generate_test_data.py
# Genera datos de prueba para IDMR–YM v3.3 y los guarda en el escritorio

import numpy as np
import os

# Ruta absoluta al escritorio
output_dir = r"C:\Users\victormc\OneDrive - Samtec\Desktop"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Datos de ejemplo
Nt = 1000
Nx = 256
t_array = np.linspace(0, 10, Nt)
psi_std = np.exp(-((np.linspace(-5,5,Nx))**2)) * np.ones((Nt, Nx))
psi_idmr = psi_std * (1 + 0.01*np.random.randn(Nt, Nx))

# Guardar en .npz
np.savez(os.path.join(output_dir, "simulation_results.npz"),
         psi_std=psi_std, psi_idmr=psi_idmr, t_array=t_array)

print(f"[INFO] simulation_results.npz saved in {output_dir}")
