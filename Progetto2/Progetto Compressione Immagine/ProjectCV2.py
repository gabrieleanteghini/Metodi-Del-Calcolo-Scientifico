from tkinter import W, E
import numpy as np
import cv2
import matplotlib.pyplot as plt
from PIL import Image
import os


# Utilizziamo il package cv2 che calcola la DCT2 utilizzando una versione ottimizzata dell'algoritmo,
# sfrutta le operazioni di trasformazione veloce (FFT) per migliorare le prestazioni.
def apply_dct2(image):
    return cv2.dct(np.float32(image))

# DCT2 inversa utilizzata per ricostruire l'immagine dopo l'applicazione della DCT2 e il taglio delle frequenze.
def apply_inverse_dct2(coefficients):
    return cv2.idct(coefficients)

# Serve a tagliare le frequenze ad alta frequenza nell'array dei coefficienti della DCT2. 
# Questa funzione viene utilizzata per eliminare i coefficienti delle frequenze indesiderate al di sopra di una determinata soglia.
def threshold_cutoff(coefficients, threshold):
    size = coefficients.shape[0]
    for i in range(size):
        for j in range(size):
            if i + j >= threshold:
                coefficients[i, j] = 0
    return coefficients

# Processo e utilizzo di funzioni precedenti
def process_image():
    global selected_image_path
    image = np.asarray(Image.open(selected_image_path).convert('L'))
    if len(image.shape) > 2:
        # Carica l'immagine in toni di grigio
        image = cv2.imread(selected_image_path, 0)

    # Calcola le dimensioni dell'immagine
    height, width = image.shape

    # Calcola il numero di blocchi da creare
    num_blocks_height = height // block_size
    num_blocks_width = width // block_size

    # Calcola la dimensione effettiva dell'immagine
    actual_height = num_blocks_height * block_size
    actual_width = num_blocks_width * block_size

    # Ritaglia l'immagine alla dimensione effettiva
    image2 = image[:actual_height, :actual_width]

    # Suddivide l'immagine in blocchi
    blocks = np.split(image2, num_blocks_height, axis=0)
    blocks = [np.split(block, num_blocks_width, axis=1) for block in blocks]
    blocks = np.array(blocks)

    # Applica il processo a ciascun blocco
    for i in range(num_blocks_height):
        for j in range(num_blocks_width):
            block = blocks[i, j]

            # Applica la DCT2
            coefficients = apply_dct2(block)

            # Taglia le frequenze
            coefficients = threshold_cutoff(coefficients, threshold)

            # Applica l'inversa della DCT2
            reconstructed_block = apply_inverse_dct2(coefficients)

            # Arrotonda e normalizza i valori
            reconstructed_block = np.round(reconstructed_block)
            reconstructed_block = np.clip(reconstructed_block, 0, 255)

            # Aggiorna il blocco ricostruito
            blocks[i, j] = reconstructed_block

    # Ricompone l'immagine a partire dai blocchi
    reconstructed_image = np.block([[block for block in row] for row in blocks])

    # Converte l'immagine in formato byte
    reconstructed_image = reconstructed_image.astype(np.uint8)

    # Salva l'immagine ricostruita su disco
    output_path = "reconstructed_image.bmp"
    Image.fromarray(reconstructed_image).save(output_path)

    # Calcola la dimensione dell'immagine ricostruita in KB
    file_size_kb = os.path.getsize(output_path) / 1024
    file_size_kb_original = os.path.getsize(selected_image_path) / 1024

    # Visualizza la dimensione dell'immagine ricostruita
    print(f"Dimensione dell'immagine originale: {file_size_kb_original:.2f} KB")
    print(f"Dimensione dell'immagine ricostruita: {file_size_kb:.2f} KB")

    print("Shape immagine originale:", image.shape)
    print("Shape immagine ricostruita:", reconstructed_image.shape)

    # Visualizza l'immagine originale e l'immagine ricostruita affiancate
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    axes[0].imshow(image, cmap='gray')
    axes[0].set_title("Immagine originale")
    axes[0].axis('off')
    axes[1].imshow(reconstructed_image, cmap='gray')
    axes[1].set_title("Immagine ricostruita")
    axes[1].axis('off')
    plt.show()

# Esempio di utilizzo
selected_image_path = input("Inserisci il percorso dell'immagine in toni di grigio (.bmp): ")
block_size = int(input("Inserisci l'ampiezza delle finestrelle (macro-blocchi) (F): "))
threshold = int(input("Inserisci la soglia di taglio delle frequenze (d): "))

#choose_image()
process_image()