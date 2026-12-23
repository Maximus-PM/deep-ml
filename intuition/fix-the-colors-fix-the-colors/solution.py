import numpy as np

def fix(photo):
    # Convert to float to avoid integer truncation/overflow during division and multiplication
    img = photo.astype(np.float64)
    
    # 1. Average each colour channel over the whole photo -> shape (3,)
    channel_means = img.mean(axis=(0, 1))
    
    # 2. Overall average brightness of the original photo
    overall_mean = img.mean()
    
    # 3. Scale each channel so all three channels share the same average brightness
    balanced = img * (overall_mean / channel_means)
    
    # Clip to valid [0, 255] range and restore original data type
    return np.clip(balanced, 0, 255).astype(photo.dtype)
