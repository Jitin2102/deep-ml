def about(times, page_length, average_length, enough):
    if times <= 0:
        return 0.0
    adjusted_enough = enough * (page_length / average_length)
    return times / (times + adjusted_enough)

