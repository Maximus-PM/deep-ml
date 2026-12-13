import numpy as np

def digit_network_forward(image, weights, biases):
    """Run an image through a fully connected sigmoid network.
    Returns (output activations rounded to 4 decimals, predicted digit)."""
    # Flatten 2D images (e.g., 28x28 -> 784) into a 1D vector
    a = np.array(image, dtype=float).ravel()
    
    for w, b in zip(weights, biases):
        w = np.array(w, dtype=float)
        b = np.array(b, dtype=float).ravel()
        
        # Flip multiplication if weights are shaped (in_features, out_features)
        if w.shape[0] == a.shape[0] and w.shape[1] != a.shape[0]:
            z = a @ w + b
        else:
            z = w @ a + b
            
        a = 1.0 / (1.0 + np.exp(-z))
        
    output_activations = np.round(a, 4)
    predicted_digit = int(np.argmax(a))
    
    return output_activations.tolist(), predicted_digit
