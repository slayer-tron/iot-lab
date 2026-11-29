import json
samples = [(0,76,98,36.8), (10,79,98,36.9),
           (20,124,91,38.2), (30,126,92,38.1),
           (40,88,97,37.0)]
rows = []; consecutive = 0; notifications = []
for time_s, hr, spo2, temp in samples:
    reasons = []
    if hr < 50 or hr > 120: reasons.append("HR")
    if spo2 < 94: reasons.append("SpO2")
    if temp >= 38: reasons.append("Temperature")
    consecutive = consecutive+1 if reasons else 0
    event = "ALERT" if consecutive == 2 else "CHECK" if reasons else "NORMAL"
    if event == "ALERT": notifications.append({"t":time_s,"reasons":reasons})
    rows.append([time_s, hr, spo2, temp, event])
assert len(notifications) == 1 and notifications[0]["t"] == 30
print(json.dumps({"columns": ["Time s", "Heart rate bpm", "SpO2 %", "Temp C", "State"],
 "rows": rows, "metrics": {"Samples": len(samples), "Local alerts":len(notifications),
 "Debounce samples": 2}, "series": {"time": [r[0] for r in rows],
 "spo2": [r[2] for r in rows]},
 "notes": ["Synthetic patient data; thresholds are classroom examples.",
 "Alert recorded locally only; no email/SMS sent and no clinical validation."]}))
