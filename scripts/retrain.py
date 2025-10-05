import numpy as np
from numpy import loadtxt
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.models import load_model

dataset = loadtxt('l8k.csv', delimiter=',')
# split into input (X) and output (y) variables
X = dataset[:,0:3]
Y = dataset[:,-1]

model = load_model('model.h5')

model.fit(X, Y, epochs=128, batch_size=10, verbose=1)

model.save("model.h5")
print("Saved model to disk")
