import matplotlib.pyplot as plt
import os

# İşlemci sayıları (X ekseni)
p = [1, 2, 4, 8, 16]

# ESRA 
esra_c = [1.00, 1.93, 3.50, 3.61, 2.06]
esra_py = [1.00, 1.87, 1.94, 2.74, 0.43]

# ALİHAN VERİLERİ
alihan_c = [1.00, 1.77, 3.41, 3.48, 2.90]
alihan_py = [1.00, 3.16, 3.18, 0.70, 0.19]

if not os.path.exists('grafikler'):
    os.makedirs('grafikler')


# C Karşılaştırması 
plt.figure(figsize=(10, 6))
plt.plot(p, esra_c, marker='o', linewidth=2, label='Esra (C)')
plt.plot(p, alihan_c, marker='s', linestyle='--', label='Alihan (C)')
plt.title('C Dili Speedup Karşılaştırması', fontsize=14)
plt.xlabel('İşlemci Sayısı (P)', fontsize=12)
plt.ylabel('Speedup (S)', fontsize=12)
plt.xticks(p)
plt.legend()
plt.grid(True, linestyle=':', alpha=0.7)
plt.savefig('grafikler/grafik1_c_speedup.png', dpi=300)

# Python Karşılaştırması 
plt.figure(figsize=(10, 6))
plt.plot(p, esra_py, marker='o', linewidth=2, color='green', label='Esra (Python)')
plt.plot(p, alihan_py, marker='s', linestyle='--', color='lime', label='Alihan (Python)')
plt.title('Python Dili Speedup Karşılaştırması', fontsize=14)
plt.xlabel('İşlemci Sayısı (P)', fontsize=12)
plt.ylabel('Speedup (S)', fontsize=12)
plt.xticks(p)
plt.legend()
plt.grid(True, linestyle=':', alpha=0.7)
plt.savefig('grafikler/grafik2_python_speedup.png', dpi=300)

# Esra - C vs Python Kıyaslaması
plt.figure(figsize=(10, 6))
plt.plot(p, esra_c, marker='o', linewidth=2, label='Esra - C', color='blue')
plt.plot(p, esra_py, marker='s', linewidth=2, label='Esra - Python', color='red')
plt.title('Esra: C ve Python Speedup Kıyaslaması', fontsize=14)
plt.xlabel('İşlemci Sayısı (P)', fontsize=12)
plt.ylabel('Speedup (S)', fontsize=12)
plt.xticks(p)
plt.legend()
plt.grid(True, linestyle=':', alpha=0.7)
plt.savefig('grafikler/grafik3_esra_comparison.png', dpi=300)

