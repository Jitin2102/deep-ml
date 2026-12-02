def dice_statistics(n: int) -> tuple[float, float]:
    exp = round((n+1) / 2,4)
    var = round((n**2 -1)/12,4)

    return (exp,var)
    
    