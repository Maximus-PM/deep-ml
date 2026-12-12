def find_treasure(start_x: float) -> float:
    x = float(start_x)
    learning_rate = 0.01
    velocity = 0.0
    momentum = 0.9

    for _ in range(1000):
        # Step past the zero-gradient trap if starting on or near x = 0
        if abs(x) < 0.05:
            x = 0.05

        grad = 4 * (x ** 3) - 9 * (x ** 2)

        # Only stop once we have passed the flat shelf and reached the true valley
        if abs(grad) < 1e-6 and x > 1.0:
            break

        velocity = momentum * velocity - learning_rate * grad
        x += velocity

    return x
