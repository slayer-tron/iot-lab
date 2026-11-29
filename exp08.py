import json, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
key = AESGCM.generate_key(bit_length=128)
aes = AESGCM(key); aad = b"device-01|topic=telemetry"
seen = set()
def receive(seq, nonce, ciphertext, identity):
    if identity != "device-01": return "REJECT identity"
    try: payload = aes.decrypt(nonce,ciphertext,aad)
    except InvalidTag: return "REJECT integrity"
    if seq in seen: return "REJECT replay"
    if json.loads(payload)["seq"] != seq: return "REJECT sequence"
    seen.add(seq); return "ACCEPT"
payload = json.dumps({"seq":1,"temp_c":25.6}).encode()
nonce = os.urandom(12); ciphertext = aes.encrypt(nonce,payload,aad)
tampered = ciphertext[:-1] + bytes([ciphertext[-1]^1])
rows = [["Valid telemetry",receive(1,nonce,ciphertext,"device-01")],
 ["Bit-flipped ciphertext",receive(2,nonce,tampered,"device-01")],
 ["Replay valid packet",receive(1,nonce,ciphertext,"device-01")],
 ["Unknown identity",receive(2,nonce,ciphertext,"intruder")]]
assert [r[1] for r in rows] == ["ACCEPT","REJECT integrity",
                              "REJECT replay","REJECT identity"]
print(json.dumps({"columns": ["Security test", "Receiver decision"], "rows": rows,
 "metrics": {"AES key bits":128, "Nonce bytes":12, "Tag bytes":16,
 "Ciphertext bytes":len(ciphertext)},
 "notes": ["Actual AES-GCM encryption and verification executed locally.",
 "Random key is never displayed; identity/replay policy is a local demo.",
 "TLS, secure provisioning and persistent replay state are deployment requirements."]}))
