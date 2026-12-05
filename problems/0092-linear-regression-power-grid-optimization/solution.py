import math

PI = 3.14159

def power_grid_forecast(consumption_data):
    n = len(consumption_data)
    x = list(range(1, n + 1))
    
    # 1) Subtract daily fluctuation
    y = [consumption_data[i - 1] - (10 * math.sin(2 * PI * i / 10)) for i in x]
    
    # 2) Linear regression (y = mx + b)
    x_mean = sum(x) / n
    y_mean = sum(y) / n
    
    m = sum((x[i] - x_mean) * (y[i] - y_mean) for i in range(n)) / sum((x[i] - x_mean) ** 2 for i in range(n))
    b = y_mean - m * x_mean
    
    # 3) Predict day 15 base consumption
    base_15 = m * 15 + b
    
    # 4) Add day 15 fluctuation back
    pred_15 = base_15 + (10 * math.sin(2 * PI * 15 / 10))
    
    # 5) Round, then add 5% safety margin (rounded up)
    rounded_pred = round(pred_15)
    final_forecast = math.ceil(rounded_pred * 1.05)
    
    # 6) Return final integer
    return int(final_forecast)
