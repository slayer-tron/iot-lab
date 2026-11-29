import json, numpy as np
# Constructed teaching dataset; moisture is the only regression predictor.
moisture = np.array([20,25,30,35,40,45,50,55], dtype=float)
yield_t = np.array([2.2,2.6,3.1,3.5,4.0,4.4,4.8,5.2])
a, b = np.polyfit(moisture, yield_t, 1)
estimate = a*moisture+b
residual = yield_t-estimate
r2 = 1-np.sum(residual**2)/np.sum((yield_t-np.mean(yield_t))**2)
rows = [[int(m),float(y),round(float(p),3)]
        for m,y,p in zip(moisture,yield_t,estimate)]
recommendation = "Inspect irrigation in plots below 30% moisture."
assert a > 0 and 0 <= r2 <= 1
print(json.dumps({"columns": ["Soil moisture %", "Yield t/ha", "Fit t/ha"],
 "rows": rows, "metrics": {"Slope": round(a,5), "Intercept": round(b,5),
 "R squared": round(float(r2),5),
 "RMSE t/ha": round(float(np.sqrt(np.mean(residual**2))),5)},
 "series": {"moisture": moisture.tolist(), "yield": yield_t.tolist(),
 "fit": estimate.tolist()}, "notes": ["Synthetic retrospective agricultural data.",
 recommendation, "Association does not prove that extra irrigation causes higher yield."]}))
