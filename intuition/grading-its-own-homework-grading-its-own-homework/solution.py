import numpy as np

def honest_score(predictions, answers, trained_on):
    # predictions: what the model guessed for each of this month's customers, 1 = comes back, 0 = doesn't (a numpy array)
    # answers: what each customer really did, 1 = came back, 0 = didn't (a numpy array)
    # trained_on: 1 where the model was trained on that customer (it saw the answer), else 0 (a numpy array)
    # return the model's score: higher is better
    unseen = (trained_on == 0)
    if not np.any(unseen):
        return 0.0
    
    return float(np.mean(predictions[unseen] == answers[unseen]))

