import math

def standout(score, class_scores):
    n = len(class_scores)
    if n == 0:
        return 0.0 
    m = sum(class_scores) / n
    var = sum((x - m) ** 2 for x in class_scores) / n
    std = math.sqrt(var)
    if std == 0:
        return 0.0
        
    return (score - m) / std
