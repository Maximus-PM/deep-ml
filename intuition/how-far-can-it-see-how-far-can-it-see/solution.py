def sees(widths, steps):
    # widths: how wide each layer's window is, first layer first
    # steps: how far each layer's window moves each time
    # return how many input pixels one output of the last layer sees
    receptive_field = 1
    stride = 1
    for w, s in zip(widths, steps):
        receptive_field += (w - 1) * stride
        stride *= s
    return receptive_field

