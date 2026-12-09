metrics = ("cosine_distance", "manhaten_distance")

def accuracy(y_true, y_pred):

    if len(y_true) != len(y_pred):
        raise ValueError("Input lengths must match.")

    if len(y_true) == 0:
        raise ValueError("Inputs cannot be empty.")

    correct = sum(
        actual == predicted
        for actual, predicted in zip(y_true, y_pred)
    )

    return correct/len(y_true)