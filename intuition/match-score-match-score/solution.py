def match(taste, movie):
    return sum( taste[i]*movie[i] for i in range(len(taste)))

