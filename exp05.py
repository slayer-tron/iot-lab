import json
# Indian National AQI PM2.5 breakpoints; 24-hour input averages.
bands = [(0,30,0,50,"Good"), (31,60,51,100,"Satisfactory"),
 (61,90,101,200,"Moderate"), (91,120,201,300,"Poor"),
 (121,250,301,400,"Very poor"), (251,500,401,500,"Severe")]
def pm_index(value):
    for low, high, ilo, ihi, label in bands:
        if low <= value <= high:
            return round(ilo+(ihi-ilo)*(value-low)/(high-low)), label
    raise ValueError("PM2.5 outside demonstration range")
rows = []
for site, pm, temp, humidity in [("Campus",25,29,52),
 ("Roadside",85,31,45), ("Workshop",150,30,48), ("Park",18,28,58)]:
    index, category = pm_index(pm)
    rows.append([site,pm,temp,humidity,index,category])
assert rows[0][4] == 42 and rows[1][4] == 183
print(json.dumps({"columns": ["Site", "PM2.5 ug/m3", "Temp C", "RH %", "PM subindex", "Category"],
 "rows": rows, "metrics": {"Sites": 4, "Worst subindex": max(r[4] for r in rows),
 "Averaging h": 24}, "series": {"site": [r[0] for r in rows],
 "pm25": [r[1] for r in rows]},
 "notes": ["Synthetic site data; PM2.5 subindex only, not a complete official AQI.",
 "Full Indian AQI requires at least 3 pollutants including PM2.5 or PM10."]}))
