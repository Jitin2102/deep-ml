import math

def wasted(P, Q):
  total_extra = 0.0
  for p, q in zip(P,Q):
    if p > 0:
      if q <= 0:
        return float("inf")
      total_extra += p * math.log2(p / q)
  return total_extra

