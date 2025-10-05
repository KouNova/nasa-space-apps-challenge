from numpy import asarray
from keras.models import load_model

def predictExoplanet(a,b,c,d,e,f,g,h):
	dataarray = asarray([a, b, c, d, e, f, g, h])
	model = load_model('keras/trained_type_model_1k.keras')
	predictions = (model.predict(asarray([dataarray])) > 0.5).astype(int)
	return dataarray.tolist(), predictions[0][0]


