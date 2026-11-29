import json, random
rng = random.Random(17)
# Scenario assumptions, not measured radio specifications.
profiles = [("Wi-Fi", 6e6, 120, 0.02, 80),
            ("Bluetooth LE", 1e6, 25, 0.01, 20),
            ("Zigbee", 250e3, 18, 0.03, 5)]
rows = []
for name, rate, current, loss, overhead in profiles:
    delivered = 0; latency = []; energy = 0
    for sequence in range(100):
        airtime_ms = (64 + overhead) * 8 / rate * 1000
        delay = airtime_ms + rng.uniform(1, 5)
        energy += 3.3 * current * airtime_ms / 1000
        if rng.random() >= loss:
            delivered += 1; latency.append(delay)
    rows.append([name, delivered, round(sum(latency)/len(latency), 3),
                 round(energy, 3)])
assert all(0 < r[1] <= 100 for r in rows)
print(json.dumps({"columns": ["Protocol model", "Delivered / 100",
 "Mean delay ms", "TX energy mJ"], "rows": rows,
 "metrics": {"Payload bytes": 64, "Supply V": 3.3, "Seed": 17},
 "notes": ["Discrete-event radio models; no physical RF transmission.",
           "Energy includes TX airtime only, not connection/idle overhead."]}))
