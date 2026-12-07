def average_wait(gaps):
    # gaps: the minutes between one bus and the next, through the day, e.g. [5, 15] (a numpy array)
    # return how long a passenger who turns up at a random moment waits for the next bus, on average, in minutes
    total_time = sum(gaps)
    if total_time == 0:
        return 0.0
    return sum(g ** 2 for g in gaps) / (2 * total_time)

    pass
