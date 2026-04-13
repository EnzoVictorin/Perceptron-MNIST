import sklearn;
import LoadDataset;
import random
import matplotlib.pyplot as plt
import numpy as np
import sklearn.neural_network as skl_nn

mnist_dataloader = LoadDataset.MnistDataloader()
(x_train, y_train), (x_test, y_test) = mnist_dataloader.load_data()

# Ce sont des images en nuance de gris: 0=Pixel noir; 255=Pixel blanc. On divise par 255 pour avoir pour tout x_train, 0<=x_train<=1
x_train = x_train / np.float32(255)

mlp = skl_nn.MLPClassifier(
    verbose=10,
    random_state=1,
)

param_grid = {
    'hidden_layer_sizes': [(64,), (128,), (128, 64)],
    'activation': ['relu', 'tanh', 'logistic'],
    'learning_rate_init': [0.001, 0.01, 0.1],
    'solver': ['adam', "sgd"],
    'alpha': [0.0001, 0.001]
}

grid_search = sklearn.model_selection.GridSearchCV(
    estimator=mlp,
    param_grid=param_grid,
    cv=5,
    scoring='accuracy',
    verbose=2
)

print(x_train.shape)
grid_search.fit(x_train, y_train)

print("Meilleurs paramètres :", grid_search.best_params_)
print("Meilleur score :", grid_search.best_score_)