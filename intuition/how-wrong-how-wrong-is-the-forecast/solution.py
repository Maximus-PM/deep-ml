def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    return sum([(forecast[i]-actual[i])**2 for i in range(len(actual))])/len(actual)
    pass
