from tkinter import *
from PIL import Image, ImageGrab

import sklearn;
import LoadDataset;
import random
import matplotlib.pyplot as plt
import numpy as np
import sklearn.neural_network as skl_nn

def capture():
    # Les constantes ajoutés permettent de bien cadrer le screenshot
    x0 = canvas.winfo_rootx() + 4
    y0 = canvas.winfo_rooty() + 4
    x1 = x0 + canvas.winfo_width() - 7
    y1 = y0 + canvas.winfo_height() - 7
    
    im = ImageGrab.grab((x0, y0, x1, y1))
    resized = im.resize((28, 28), resample=Image.Resampling.BILINEAR)

    all_pixels = []
    pixels = resized.load()
    for y in range(28):
        for x in range(28): 
            cpixel = pixels[x, y]
            # L'image est trop sombre par rapport aux images du dataset. On fait *5 pour l'éclaircir un peu
            all_pixels.append(min(cpixel[0]*5, 255))

    pixel_array = np.array(all_pixels, dtype=np.uint8).reshape(28, 28)

    grayscale_image = Image.fromarray(pixel_array, mode='L')
    grayscale_image.save('all_pixels.png')

    pixel_array = pixel_array / np.float32(255)

    number = mlp.predict([all_pixels])
    print("Nombre trouvé : ", number)
    result_label['text'] = 'Vous avez dessiné un ' + str(number)


# Debut dessin
def savePosn(event):
    global lastx, lasty
    lastx, lasty = event.x, event.y

def addLine(event):
    canvas.create_line(lastx, lasty, event.x, event.y, fill='white', width=12)
    savePosn(event)

def reset_canvas():
    canvas.delete("all")

# Fin dessin


# Interface utilisateur
root = Tk()

canvas = Canvas(root, width=1024, height=1024, bg='black')
canvas.bind("<Button-1>", savePosn)
canvas.bind("<B1-Motion>", addLine)
canvas.pack(padx=0, pady=0)

Button(root, text='Calculer', command=capture).pack(side=LEFT, padx=5)
Button(root, text='Reset', command=reset_canvas).pack(side=LEFT, padx=5)
result_label = Label(root, text = "Dessinez un chiffre", font=("Arial", 16))
result_label.pack(side=LEFT, padx=5)

# Fin interface utilisateur

# Entrainement perceptron

mnist_dataloader = LoadDataset.MnistDataloader()
(x_train, y_train), (x_test, y_test) = mnist_dataloader.load_data()

# Ce sont des images en nuance de gris: 0=Pixel noir; 255=Pixel blanc. On divise par 255 pour avoir pour tout x_train, 0<=x_train<=1
x_train = x_train / np.float32(255)
x_test = x_test / np.float32(255)

mlp = skl_nn.MLPClassifier(
    verbose=10,
    random_state=1,
    hidden_layer_sizes=(128, 64),
    activation='relu',
    learning_rate_init=0.1,
    solver="sgd",
    alpha= 0.001
)

mlp.fit(x_train, y_train)


print("Training set score: %f" % mlp.score(x_train, y_train))
print("Test set score: %f" % mlp.score(x_test, y_test))


# Lancement interface graphique
root.mainloop()