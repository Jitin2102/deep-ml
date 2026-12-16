def overlap(likes_a, likes_b):
    set_a = set(likes_a)
    set_b = set(likes_b) 
    union = set_a | set_b
    if not union:
        return 1.0  
    intersection = set_a & set_b
    return len(intersection) / len(union)
