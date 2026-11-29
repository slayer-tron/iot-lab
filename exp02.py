import json, numpy as np
reference = np.array([10, 20, 30, 40, 50], dtype=float)
raw = np.array([11.2, 21.7, 32.2, 42.7, 53.2])
check_ref = np.array([15, 25, 35, 45], dtype=float)
check_raw = np.array([16.4, 27.1, 37.5, 48.2])
offset = np.mean(reference - raw)
a, b = np.polyfit(raw, reference, 1)
methods = [("Uncorrected", check_raw),
           ("Offset only", check_raw + offset),
           ("Two-point", 10 + (check_raw-raw[0])*40/(raw[-1]-raw[0])),
           ("Least squares", a*check_raw + b)]
rows = []
for name, estimate in methods:
    error = estimate - check_ref
    rows.append([name, round(np.mean(np.abs(error)), 4),
                 round(np.sqrt(np.mean(error**2)), 4)])
repeat = np.array([30.04, 29.98, 30.02, 30.00, 30.01])
assert rows[-1][2] < rows[0][2]
print(json.dumps({"columns": ["Calibration", "MAE units", "RMSE units"],
 "rows": rows, "metrics": {"Slope a": round(a,6),
 "Intercept b": round(b,6), "Repeatability SD": round(np.std(repeat,ddof=1),4)},
 "series": {"reference": check_ref.tolist(), "raw": check_raw.tolist(),
 "calibrated": (a*check_raw+b).tolist()},
 "notes": ["Synthetic calibration standards; independent check points.",
 "Fit: calibrated = a * raw + b; repeatability is sample SD."]}))
