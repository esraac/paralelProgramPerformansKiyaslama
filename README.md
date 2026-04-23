# MPI ile Paralel Matris-Matris Çarpımı

Bu proje, MPI (Message Passing Interface) kullanarak hem C hem de Python dillerinde paralel matris-matris çarpımı performansını ölçmek ve analiz etmek amacıyla geliştirilmiştir.

## Özellikler
- **C Uygulaması:** OpenMPI/MS-MPI kütüphaneleri ve `Scatter/Gather` operasyonları kullanılarak düşük seviyeli paralelleştirme.
- **Python Uygulaması:** `mpi4py` ve `numpy` kütüphaneleri ile yüksek seviyeli paralelleştirme.
- **Otomatik Analiz:** Farklı işlemci sayıları için Speedup (Hızlanma) ve Efficiency (Verimlilik) değerlerini hesaplayan otomasyon betiği.