import json, sqlite3, threading, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer
db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE telemetry (seq INTEGER, temp REAL)")
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args): pass
    def do_POST(self):
        if self.headers.get("Authorization") != "Bearer demo-token":
            self.send_response(401); self.end_headers(); return
        item = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        db.execute("INSERT INTO telemetry VALUES (?,?)",(item["seq"],item["temp_c"]))
        db.commit(); self.send_response(201); self.end_headers()
server = HTTPServer(("127.0.0.1",0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/telemetry"
rows = []
for seq, temp in enumerate([24.5,25.0,25.8],1):
    req = urllib.request.Request(url,json.dumps({"seq":seq,"temp_c":temp}).encode(),
      {"Authorization":"Bearer demo-token","Content-Type":"application/json"})
    with urllib.request.urlopen(req) as response: status = response.status
    rows.append([seq,temp,status,"Stored"])
try: urllib.request.urlopen(urllib.request.Request(url,b"{}"))
except urllib.error.HTTPError as error: unauthorized = error.code
count, avg = db.execute("SELECT COUNT(*), AVG(temp) FROM telemetry").fetchone()
server.shutdown(); server.server_close(); db.close()
assert count == 3 and unauthorized == 401
print(json.dumps({"columns":["Sequence","Temp C","HTTP status","Storage"],"rows":rows,
 "metrics":{"Stored records":count,"Mean C":round(avg,2),"Unauthorized HTTP":unauthorized},
 "series":{"seq":[r[0] for r in rows],"temp_c":[r[1] for r in rows]},
 "notes":["Actual localhost HTTP ingestion, authentication and SQLite storage.",
 "Local cloud-service emulator; AWS/Azure connection was not performed."]}))
