def chance_sick(base_rate, catch_rate, false_alarm_rate):
    # True positives: people who are sick AND test positive
    true_positives = base_rate * catch_rate
    
    # False positives: people who are healthy AND test positive
    false_positives = (1 - base_rate) * false_alarm_rate
    
    # Total positive tests = true positives + false positives
    return true_positives / (true_positives + false_positives)
