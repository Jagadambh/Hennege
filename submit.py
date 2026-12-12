import base64
import hashlib
import hmac
import json
import struct
import time
import urllib.request
EMAIL = "sonkarharish52584@gmail.com"
SECRET = (EMAIL + "HENNGECHALLENGE004").encode()
counter = int(time.time()) // 30
message = struct.pack(">Q", counter)
digest = hmac.new(
    SECRET,
    message,
    hashlib.sha512
).digest()
offset = digest[-1] & 0x0F
binary = (
    ((digest[offset] & 0x7F) << 24)
    | ((digest[offset + 1] & 0xFF) << 16)
    | ((digest[offset + 2] & 0xFF) << 8)
    | (digest[offset + 3] & 0xFF)
)
otp = binary % 10000000000
otp = f"{otp:010d}"
data = {
    "github_url": "https://gist.github.com/Jagadambh/98bc1c703c78e6203819562c98a6d0dd",
    "contact_email": EMAIL,
    "solution_language": "python"
}
body = json.dumps(data).encode()
credentials = f"{EMAIL}:{otp}".encode()
auth = base64.b64encode(credentials).decode()
request = urllib.request.Request(
    "https://api.challenge.hennge.com/challenges/backend-recursion/004",
    data=body,
    method="POST"
)
request.add_header("Content-Type", "application/json")
request.add_header("Authorization", f"Basic {auth}")
try:
    with urllib.request.urlopen(request) as response:
        print("Status:", response.status)
        print(response.read().decode())
except Exception as e:
    print("Error:", e)