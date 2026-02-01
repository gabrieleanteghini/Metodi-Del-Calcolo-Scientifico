# Prestare molta attenzione a come viene scalata la DCT2 (o la DCT). Infatti non sempre si usa lo scaling che 
# abbiamo visto a lezione per le funzioni di base. Come caso test dovete verificare che il seguente blocchetto 8 × 8:

import cv2
import numpy as np

matrixVerify = np.array([
    [231, 32, 233, 161, 24, 71, 140, 245],
    [247, 40, 248, 245, 124, 204, 36, 107],
    [234, 202, 245, 167, 9, 217, 239, 173],
    [193, 190, 100, 167, 43, 180, 8, 70],
    [11, 24, 210, 177, 81, 243, 8, 112],
    [97, 195, 203, 47, 125, 114, 165, 181],
    [193, 70, 174, 167, 41, 30, 127, 245],
    [87, 149, 57, 192, 65, 129, 178, 228]
], dtype=np.float32)

# Applica la DCT2 sulla matrice
dct_matrix = cv2.dct(matrixVerify)

# Stampa la matrice DCT2 risultante
print("Matrice DCT2:")
print(dct_matrix)

matrixVerifyM = np.array([
    [231, 32, 233, 161, 24, 71, 140, 245]
], dtype=np.float32)

# Applicare la DCT sulla matrice
dct_matrixM = cv2.dct(matrixVerifyM)

# Stampare la matrice DCT risultate 
print("Matrice DCT:")
print(dct_matrixM)

# Il risultato che viene è corretto ed è uguale al risultato che ci si aspettava

