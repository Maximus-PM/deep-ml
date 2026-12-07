def about(times, page_length, average_length, enough):
    # Scale the saturation threshold by the relative length of this page
    scaled_enough = enough * (page_length / average_length)
    return times / (times + scaled_enough)
