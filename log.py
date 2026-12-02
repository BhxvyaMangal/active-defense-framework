import json, time, hashlib

prev_hash = "0" * 64

def log(cid, event, detail=""):
    global prev_hash
    entry = {"ts": round(time.time(), 2), "client": cid[:8], "event": event,
             "detail": detail, "prev": prev_hash}
    prev_hash = hashlib.sha256(json.dumps(entry, sort_keys=True).encode()).hexdigest()
    entry["hash"] = prev_hash
    open("attack_log.jsonl", "a").write(json.dumps(entry) + "\n")
    print(f"[LOG] {entry['client']} | {event} | {detail}")