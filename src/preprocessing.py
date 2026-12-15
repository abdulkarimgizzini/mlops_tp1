import os, sys
import math

def clean_prices(prices):
    cleaned = []
    for p in prices:
        if p is not None and p > 0:
            cleaned.append( float(p) )   
    return cleaned

def normalize_value(val, min_val, max_val):
    if max_val == min_val:
        return 0.0
    return (val - min_val) / (max_val - min_val)
