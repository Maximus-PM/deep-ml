def out_size(n, window, pad, step):
    # n: how many pixels long one side of the picture is (13 across, 10 down)
    # window: how many pixels wide the square window is
    # pad: how many blank pixels are added at each end before it slides
    # step: how many pixels the window moves each time
    # return how many places along this side the window stops
    return (n + 2 * pad - window) // step + 1
