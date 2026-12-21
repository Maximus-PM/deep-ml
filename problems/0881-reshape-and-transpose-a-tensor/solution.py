import torch


def flatten_then_reshape(x: torch.Tensor, new_shape) -> torch.Tensor:
    # Flatten x to 1-D, then rearrange into new_shape
    flat = x.reshape(-1)
    return flat.reshape(new_shape)


def transpose_last_two(x: torch.Tensor) -> torch.Tensor:
    # Swap the last two dimensions of x
    return x.transpose(-2, -1)
