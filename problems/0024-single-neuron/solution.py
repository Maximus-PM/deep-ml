import math
import numpy as np
def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    z=np.array(features)@np.array(weights).T+bias
    probabilities=1/(1+np.exp(-z))
    mse=sum([(probabilities[i]-labels[i])**2 for i in range(len(labels))])/len(labels)
    return np.round(probabilities,4).tolist(), mse