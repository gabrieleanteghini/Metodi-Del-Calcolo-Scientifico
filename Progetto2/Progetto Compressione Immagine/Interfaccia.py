from tkinter import Label, Entry, W, E
from PIL import Image, ImageTk
import numpy as np
import cv2
import matplotlib.pyplot as plt
from tkinter import filedialog
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import filedialog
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
    global selected_image_path, window, block_size_entry, threshold_entry, image_label
    image = np.asarray(Image.open(selected_image_path).convert('L'))
    if len(image.shape) > 2:
        # Carica l'immagine in toni di grigio
        image = cv2.imread(selected_image_path, 0)

    # Calcola le dimensioni dell'immagine
    height, width = image.shape

    block_size = int(block_size_entry.get())
    threshold = int(threshold_entry.get())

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

    # Gestisci l'ultimo blocco se viene tagliato
    #if height % block_size != 0:
    #    last_block = image[actual_height:, :actual_width]
    #    blocks = np.concatenate((blocks, [[last_block]]), axis=0)
    #    num_blocks_height += 1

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


def create_interface():
    global selected_image_path, window, block_size_entry, threshold_entry, image_label

    window = tk.Tk()
    window.title("Image Processing")
    window.geometry("500x750")
    window.configure(bg="#C0C0C0")

    # Create a frame to contain the elements
    frame_form = tk.Frame(window, bg="#3e3d3d")
    frame_form.pack(pady=20, padx=50)

    choose_image_button = tk.Button(frame_form, text="Scegli immagine", command=choose_image, width=18, bg="#747373", fg="white")
    label_block_size = tk.Label(frame_form, text="Ampiezza finestrelle (F):", width=18, bg="#3e3d3d", fg="white")
    label_threshold = tk.Label(frame_form, text="Soglia di taglio (d):", width=18, bg="#3e3d3d", fg="white")
    process_button = tk.Button(frame_form, text="Processa", command=process_image, width=18, bg="#747373", fg="white")
    reset_button = tk.Button(frame_form, text="Reset", command=reset_variables, width=18, bg="#747373", fg="white")

    choose_image_button.grid(row=0, column=0, pady=15, columnspan=1)
    label_block_size.grid(row=1, column=0, pady=5, padx=140)
    label_threshold.grid(row=3, column=0, pady=5)
    process_button.grid(row=5, column=0, pady=5)
    reset_button.grid(row=6, column=0, pady=5)

    # Entry widgets, used to take entry from the user
    block_size_entry = tk.Entry(frame_form,bg="#747373", fg="white")
    threshold_entry = tk.Entry(frame_form,bg="#747373", fg="white")

    block_size_entry.grid(row=2, column=0, pady=5, padx=5)
    threshold_entry.grid(row=4, column=0, pady=5, padx=5)

    # Center the frame vertically
    frame_form.pack(pady=(window.winfo_height() - frame_form.winfo_reqheight()) // 2)

    # frame for images
    frame_image = tk.Frame(window,)
    frame_image.pack(pady=20)
    frame_image.configure(bg="#C0C0C0")

    # Create a label to display the selected image
    image_label = tk.Label(frame_image,bg="#C0C0C0")
    image_label.grid(row=0, column=0, pady=5)

    # Label to display the selected image file name
    selected_image_label = tk.Label(frame_image,bg="#C0C0C0")
    selected_image_label.grid(row=1, column=0, pady=5)

    # Center the frame horizontally
    frame_image.pack(anchor="center")

    # Avvio del ciclo di eventi dell'interfaccia
    window.mainloop()


# Function to handle the "Choose Image" button event
def choose_image():
    global selected_image_path, image_label

    selected_image_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.bmp")])
    selected_image = Image.open(selected_image_path)

    max_width = 400  # Larghezza massima desiderata
    max_height = 400  # Altezza massima desiderata

    # Ridimensiona l'immagine proporzionalmente
    new_width, new_height = proportionally_resize(selected_image.width, selected_image.height, max_width, max_height)
    resized_image = selected_image.resize((new_width, new_height))

    selected_image_tk = ImageTk.PhotoImage(resized_image)
    image_label.configure(image=selected_image_tk)
    image_label.image = selected_image_tk

def reset_variables():
    global selected_image_path, block_size_entry, threshold_entry, image_label

    selected_image_path = ""
    block_size_entry.delete(0, tk.END)
    threshold_entry.delete(0, tk.END)
    image_label.configure(image=None)
    image_label.image = None

def proportionally_resize(width, height, max_width, max_height):
    if width > height:
        new_width = max_width
        new_height = int(height * max_width / width)
    else:
        new_width = int(width * max_height / height)
        new_height = max_height
    return new_width, new_height

create_interface()
