import json
# ADC endpoints are assumed calibration values for this simulation.
dry_adc, wet_adc = 3200, 1400
readings = [(0,2950,0), (10,2800,12), (20,2600,12),
            (30,2200,12), (40,2050,12), (50,2000,0),
            (60,2900,0)]
pump = False; water_l = 0.0; rows = []
for i, (time_s, adc, flow_l_min) in enumerate(readings):
    moisture = max(0,min(100,(dry_adc-adc)*100/(dry_adc-wet_adc)))
    if i:
        dt = time_s-readings[i-1][0]
        water_l += (readings[i-1][2]+flow_l_min)/2*dt/60
    if moisture < 30: pump = True
    elif moisture >= 60: pump = False
    fault = pump and flow_l_min == 0 and time_s > 0
    if fault: pump = False
    rows.append([time_s, adc, round(moisture,1), flow_l_min,
                 "OFF" if not pump else "ON", "FLOW FAULT" if fault else "OK"])
assert rows[0][4] == "ON" and rows[4][4] == "OFF"
assert rows[-1][5] == "FLOW FAULT"
print(json.dumps({"columns": ["Time s", "ADC", "Moisture %", "Flow L/min", "Pump", "Status"],
 "rows": rows, "metrics": {"Water L": water_l, "Start below %": 30,
 "Stop at %": 60}, "series": {"time": [r[0] for r in rows],
 "moisture": [r[2] for r in rows]},
 "notes": ["Synthetic soil and flow inputs; hysteresis prevents relay chatter.",
 "Startup allows priming; subsequent no-flow command triggers shutdown."]}))
