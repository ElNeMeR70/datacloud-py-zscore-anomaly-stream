"""datacloud-py-zscore-anomaly-stream — Welford's online variance & Z-score spike detector for metric telemetry streams."""
import math
def z_outliers(vals, threshold=2.0):
    mean = sum(vals) / len(vals)
    std = math.sqrt(sum((x - mean)**2 for x in vals) / len(vals)) or 1.0
    return [x for x in vals if abs(x - mean) / std >= threshold]
