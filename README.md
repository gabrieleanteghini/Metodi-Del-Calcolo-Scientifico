# Metodi Del Calcolo Scientifico — Workspace

Questo repository contiene due progetti principali di metodi numerici e compressione immagini.

Panoramica
- `Progetto1/`: esperimenti e implementazioni per matrici sparse, decomposizioni e confronto tra linguaggi (Python, Julia, MATLAB, R). Vedere `Progetto1/README.md` per dettagli.
- `Progetto2/`: progetto di compressione immagini con implementazioni DCT/FFT in Python. Vedere `Progetto2/README.md` per dettagli.

Come iniziare
1. Clonare o aprire la cartella nel proprio ambiente.
2. Per `Progetto1`, scegliere lo script nel linguaggio preferito e assicurarsi di avere l'interprete e le librerie richieste (`numpy`, `scipy`, Julia, MATLAB, R).
3. Per `Progetto2`, installare le dipendenze Python ed eseguire gli script nella cartella `Progetto Compressione Immagine`.

Comandi rapidi (esempi)
```
# Progetto1: eseguire script Python
python3 Progetto1/PYTHON/MatriciSparse2.py

# Progetto2: eseguire compressione immagine
python3 "Progetto2/Progetto Compressione Immagine/DCT2_FFT_comp.py"
```

Dipendenze generali
- Python 3.8+ con `numpy`, `scipy`, `matplotlib`, `opencv-python` per Progetto2.
- Julia 1.x per gli script in `JULIA/`.
- MATLAB per gli script in `MATLAB/`.
- R per gli script in `R/`.