# Progetto2 — Progetto Compressione Immagine

Breve descrizione
- Progetto per sperimentare tecniche di compressione delle immagini (DCT, FFT) con script Python.

Contenuto principale
- `Progetto Compressione Immagine/`:
  - `DCT2_FFT_comp.py`: implementazione DCT/FFT per compressione.
  - `Interfaccia.py`: semplice interfaccia (GUI o CLI) per testare gli algoritmi.
  - `ProjectCV2.py`, `verifyDCT2.py`: script di supporto e verifica.
  - `Image/`: immagini di esempio per test.

Esempio di esecuzione
- Requisiti: Python 3.8+, `numpy`, `scipy`, `opencv-python` (cv2), `matplotlib`.
- Installazione (esempio):
```
python3 -m pip install numpy scipy opencv-python matplotlib
```
- Eseguire uno script di prova:
```
python3 "Progetto Compressione Immagine/DCT2_FFT_comp.py"
```

Suggerimenti
- Testare con immagini nella cartella `Image/` e confrontare qualità/ratios nei risultati.
- Usare `verifyDCT2.py` per controlli e confronti numerici.

