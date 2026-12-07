def bell_for_sum(dice, sides):
    centre = dice * (sides + 1) / 2
    width = (dice * (sides**2 - 1) / 12) ** 0.5
    return [centre, width]

