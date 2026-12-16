def classify(point, known_points, labels):
    distances = [
        ((point[0] - kp[0]) ** 2 + (point[1] - kp[1]) ** 2) ** 0.5
        for kp in known_points
    ]
    return labels[distances.index(min(distances))]

