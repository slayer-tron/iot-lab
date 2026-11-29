import json
volts, capacity_mah = 3.3, 2000
period_s, active_s = 60, 2
currents = [("Always active",80,80),
            ("Duty cycle idle",80,15), ("Deep sleep",80,0.15)]
rows = []
for mode, active_ma, rest_ma in currents:
    mean_ma = (active_ma*active_s+rest_ma*(period_s-active_s))/period_s
    energy_mj = volts*(active_ma*active_s+rest_ma*(period_s-active_s))
    lifetime_h = capacity_mah/mean_ma
    saving = (1-mean_ma/80)*100
    rows.append([mode,round(mean_ma,3),round(energy_mj,2),
                 round(saving,2),round(lifetime_h/24,2)])
payload = 32; headers = [("HTTP example",400),("MQTT example",20),("CoAP example",12)]
bytes_rows = [[n,payload+h] for n,h in headers]
assert rows[2][1] < rows[1][1] < rows[0][1]
print(json.dumps({"columns":["Mode","Mean mA","Energy mJ/cycle","Saving %","Ideal days"],
 "rows":rows,"metrics":{"Cycle s":period_s,"Active s":active_s,
 "Battery mAh":capacity_mah,"Payload bytes":payload},
 "extra":{"columns":["Assumed protocol framing","Bytes/message"],"rows":bytes_rows},
 "notes":["Analytical simulation with assumed board currents and framing sizes.",
 "Battery life is ideal; regulator losses, reconnects and battery derating excluded.",
 "Sleep is logical time; no physical deep sleep or radio energy measured."]}))
