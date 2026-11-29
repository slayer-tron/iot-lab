# IoT Lab

Ten small Python experiments on sensing, communication and power. Each script prints a JSON table of its inputs, calculated results and assumptions. The inputs are constructed for the lab.

| Script | Experiment |
| --- | --- |
| `exp01.py` | Compare delivery and energy under different radio assumptions |
| `exp02.py` | Measure the error before and after sensor calibration |
| `exp03.py` | Integrate sampled power to calculate energy consumption |
| `exp04.py` | Simulate moisture-based pump control |
| `exp05.py` | Convert particulate concentrations into PM₂.₅ air-quality subindices |
| `exp06.py` | Apply alert rules to simulated wearable readings |
| `exp07.py` | Fit a moisture–yield regression on a constructed dataset |
| `exp08.py` | Verify integrity and freshness of authenticated telemetry |
| `exp09.py` | Send readings to a local HTTP service backed by in-memory SQLite |
| `exp10.py` | Compare duty cycles and estimate battery life |

```sh
python -m pip install -r requirements.txt
python exp03.py
```
