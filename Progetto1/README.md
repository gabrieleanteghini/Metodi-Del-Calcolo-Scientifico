# Progetto1

Breve descrizione
- Raccolta di script e dati per esperimenti su matrici sparse e decomposizioni (Cholesky, ecc.). Contiene implementazioni in diversi linguaggi per confronto e verifica.

Struttura
- `JULIA/`: script Julia (`MatriciSparse.jl`).
- `MATLAB/`: script MATLAB (`prog_dec.m`) e risultati (`result3.csv`).
- `PYTHON/`: script Python (`MatriciSparse2.py`, `Script_Fixed.py`).
- `R/`: script R (`cholesky_prog_ver3.R`).
- file CSV di risultati: `result_complete.csv`, `result_linux.csv`, `result_windows.csv`, `resultMatrixSparse.csv`, `result1.csv`.
- `RISULTATI VM/Windows/`: risultati ottenuti su macchine virtuali Windows.

Esempi di esecuzione
- Python (richiede Python 3.8+ e NumPy/SciPy):
  - Eseguire `PYTHON/MatriciSparse2.py` o `PYTHON/Script_Fixed.py` con `python3`.
- Julia (richiede Julia 1.x):
  - Eseguire `julia JULIA/MatriciSparse.jl`.
- MATLAB:
  - Aprire `MATLAB/prog_dec.m` in MATLAB e lanciare lo script.
- R:
  - Eseguire `Rscript R/cholesky_prog_ver3.R`.

Dipendenze consigliate
- Python: `numpy`, `scipy`, eventualmente `matplotlib` per visualizzazioni.
- Julia: pacchetti standard per matrici sparse.
- MATLAB: versione compatibile con gli script forniti.
- R: pacchetti per algebra lineare (base R spesso sufficiente).


Note
- I CSV in root contengono i risultati delle comparazioni; verificare i nomi dei file per capire quale esperimento corrispondono.
