import json
samples = [(0,230,0.5,0.90), (60,230,0.8,0.90),
           (120,230,1.2,0.85), (180,230,0.4,0.95),
           (240,230,0.4,0.95)]
energy = 0.0; rows = []; powers = []
for i, (time_s, volts, amps, pf) in enumerate(samples):
    watts = volts * amps * pf; powers.append(watts)
    if i:
        dt = time_s - samples[i-1][0]
        energy += (powers[i-1]+watts)/2 * dt/3600
    rows.append([time_s, amps, pf, round(watts,2), round(energy,4)])
high_load = sum(p > 200 for p in powers)
assert abs(energy - 9.7175) < 1e-6
print(json.dumps({"columns": ["Time s", "Current A", "PF", "Power W", "Energy Wh"],
 "rows": rows, "metrics": {"Cumulative Wh": round(energy,4),
 "Tariff INR/kWh": 8, "Cost INR": round(energy/1000*8,4),
 "Peak W": max(powers), "High-load samples": high_load},
 "series": {"seconds": [s[0] for s in samples], "power_w": powers},
 "notes": ["Synthetic RMS voltage/current and power factor readings.",
 "Energy uses trapezoidal integration; loads above 200 W are flagged."]}))
