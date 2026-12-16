def encode(color, all_colors):
    return [1 if c == color else 0 for c in all_colors]
