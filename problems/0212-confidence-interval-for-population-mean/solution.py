import numpy as np
T_TABLE = {
    (4, 0.95):  2.1318467863998393,
    (4, 0.975): 2.7764451051977987,
    (4, 0.995): 4.604094871415387,
    (5, 0.95):  2.0150483726691575,
    (5, 0.975): 2.5705818366147395,
    (5, 0.995): 4.032142983557536,
    (6, 0.95):  1.9431802803927816,
    (6, 0.975): 2.4469118511449624,
    (6, 0.995): 3.707428021324907,
    (7, 0.95):  1.8945786050613064,
    (7, 0.975): 2.3646242510102993,
    (7, 0.995): 3.4994832973505026,
}


def confidence_interval(data: list[float], confidence_level: float = 0.95) -> dict:
    n = len(data)
    df = n-1
    alpha = 1 - confidence_level
    p = 1 - alpha /2
    cv = T_TABLE[(df,p)]
    arr = np.array(data)
    mean = np.mean(arr)
    s = np.std(arr,ddof =1)
    se = s / np.sqrt(n)
    moe = cv * se
    return {
        "mean": mean,
        "standard_error": se,
        "margin_of_error": moe,
        "lower_bound": mean - moe,
        "upper_bound": mean + moe,
        "confidence_level": confidence_level
    }
    """
    Calculate confidence interval for population mean.

    Args:
        data: Sample data
        confidence_level: Confidence level (default 0.95)

    Returns:
        Dictionary containing:
        - mean: Sample mean (point estimate)
        - standard_error: Standard error of the mean
        - margin_of_error: Margin of error
        - lower_bound: Lower bound of CI
        - upper_bound: Upper bound of CI
        - confidence_level: Confidence level used
    """