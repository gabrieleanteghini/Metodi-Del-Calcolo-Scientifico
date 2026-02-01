import numpy as np
import time
import matplotlib.pyplot as plt


def dct2_custom(image):

    M, N = image.shape
    # matrice di tutti 0 utilizzato per memorizzare i valori della dct2
    dct_image = np.zeros((M, N))
    
    for u in range(M):
        for v in range(N):
            
            # calcolo del coefficiente di scala orizzontale e verticale per la frequenza orizzontale e verticale
            # si fa per calcolare i coefficienti della trasformazione dct2
            cu = 1 if u == 0 else np.sqrt(2)
            cv = 1 if v == 0 else np.sqrt(2)
            # variabile per la somma dei valori dei pixel moltiplicati per il coseno
            sum_value = 0

            for i in range(M):
                for j in range(N):
                    
                    # calcolo dell'angolo theta per la frequenza u e v 
                    # e la posizione dei pixel (i, j)
                    theta_u = (2 * i + 1) * u * np.pi / (2 * M)
                    theta_v = (2 * j + 1) * v * np.pi / (2 * N)
                    sum_value += image[i, j] * np.cos(theta_u) * np.cos(theta_v)
            
            # calcolo del valore della dct2
            dct_image[u, v] = cu * cv * sum_value / np.sqrt(M * N)

    return dct_image

# Genera un array quadrato di dimensione N x N con N crescente
Ns = [100, 200, 300, 400, 500, 600]
times_custom = []
times_library = []

for N in Ns:
    image = np.random.rand(N, N)

    # Misura il tempo di esecuzione della DCT2 personalizzata
    start_time = time.time()
    dct_custom = dct2_custom(image)
    custom_time = time.time() - start_time
    times_custom.append(custom_time)

    # Misura il tempo di esecuzione della DCT2 usando la libreria FFT
    start_time = time.time()
    dct_library = np.fft.fft2(image)
    library_time = time.time() - start_time
    times_library.append(library_time)

# Traccia i tempi di esecuzione su un grafico in scala semilogaritmica
plt.semilogy(Ns, times_custom, label='DCT2 personalizzata')
plt.semilogy(Ns, times_library, label='DCT2 libreria FFT')
plt.xlabel('Dimensione N')
plt.ylabel('Tempo di esecuzione (secondi)')
plt.title('Confronto dei tempi di esecuzione DCT2 personalizzata vs DCT2 libreria FFT')
plt.legend()
plt.grid(True)
plt.show()