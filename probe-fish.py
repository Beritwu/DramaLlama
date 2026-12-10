import json, urllib.request

BASE = "http://127.0.0.1:18081/v1"
KEY = "sk-infernix-UG3RyQa8gStUP736yl8yYj4i1jxm1F1w"

def post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"},
    )
    try:
        r = urllib.request.urlopen(req, timeout=120)
        body = r.read()
        ct = r.headers.get("Content-Type", "")
        return r.status, ct, body
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), e.read()

# 1. plain openai speech
for payload in [
    {"model": "fishaudio/drama-3", "input": "你好,我是测试。", "voice": "default", "response_format": "wav"},
    {"model": "fishaudio/drama-3", "input": "<|speaker:0|>你好,我是测试。", "voice": "default", "response_format": "wav"},
    {"model": "fishaudio/drama-3", "input": "你好,我是测试。", "response_format": "wav"},
]:
    st, ct, body = post("/audio/speech", payload)
    print(st, ct, len(body), body[:120] if "json" in ct or st != 200 else "(audio bytes)")

# 2. what voices exist?
for path in ["/voices", "/audio/voices"]:
    req = urllib.request.Request(BASE + path, headers={"Authorization": f"Bearer {KEY}"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        print(path, r.status, r.read()[:300])
    except urllib.error.HTTPError as e:
        print(path, e.code, e.read()[:200])
