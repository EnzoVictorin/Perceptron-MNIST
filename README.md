# Approfondissement du cours d'analyse de document scientifique: MNIST

Ce projet montre une application des perceptrons multi-couche: la reconnaissance de chiffres manuscrits. Pour cela, nous utilisons le dataset MNIST, contenant 60 000 échantillons d'écriture manuscrite de chiffre.

## Comment utiliser ?

```bash
source sklearn-env/bin/activate
pip install -r requirements.txt
```

### Afficher un échantillon d'écriture du dataset

```bash
python3 src/ShowRandomSample.py
```

### Tester les combinaisons d'hyperparametres

Ce script va chercher parmis des combinaisons d'hyperparametres, celle où la précision est la plus élevée.

```bash
python3 src/HyperparameterGridSearch.py
```
