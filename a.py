import json, time, uuid
from datetime import timedelta
from flask import Flask, request, Response, session, jsonify, render_template_string
from werkzeug.security import check_password_hash
from crypto import decrypt_for_user
from d import tarpit_stream
from log import log

app = Flask(__name__)
app.secret_key = uuid.uuid4().hex
app.permanent_session_lifetime = timedelta(minutes=15)

USERS = json.load(open("secure/users.json"))
THRESHOLD = 50
risk, flagged, last_req = {}, set(), {}

def add_risk(cid, pts, why):
    risk[cid] = risk.get(cid, 0) + pts
    log(cid, "RISK+", f"{why} (+{pts}) total={risk[cid]}")
    if risk[cid] >= THRESHOLD and cid not in flagged:
        flagged.add(cid)
        log(cid, "DEFENSE_MODE", "session flagged, moved to deception")

@app.before_request
def track():
    session.permanent = True
    if "cid" not in session:
        session["cid"] = uuid.uuid4().hex
    cid, now = session["cid"], time.time()
    if now - last_req.get(cid, 0) < 0.3:
        add_risk(cid, 10, "very fast requests")
    last_req[cid] = now

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Active Defense & Deception Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; padding: 20px; }
        .container { max-width: 800px; margin: auto; background: #1e293b; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
        h1 { color: #38bdf8; text-align: center; }
        .card { background: #334155; padding: 15px; margin-bottom: 15px; border-radius: 6px; }
        pre { background: #0f172a; padding: 10px; border-radius: 4px; overflow-x: auto; color: #34d399; font-size: 13px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Active Defense Dashboard</h1>
        <div class="card">
            <h3>System Status</h3>
            <p>Status: <span style="color: #4ade80;">Active & Monitoring</span></p>
            <p>Protection Mechanism: <strong>AES-256-GCM Envelope Encryption + Tarpit Deception</strong></p>
        </div>
        <div class="card">
            <h3>Live Security Logs (attack_log.jsonl)</h3>
            <pre id="log-display">Loading security events...</pre>
        </div>
    </div>
    <script>
        setInterval(async () => {
            try {
                let res = await fetch('/api/logs');
                let data = await res.text();
                document.getElementById('log-display').innerText = data || "No events logged yet.";
            } catch(e) {
                document.getElementById('log-display').innerText = "Server offline.";
            }
        }, 2000);
    </script>
</body>
</html>
"""

@app.route("/")
def dashboard():
    return render_template_string(DASHBOARD_HTML)

@app.route("/api/logs")
def get_logs():
    try:
        with open("attack_log.jsonl", "r") as f:
            lines = f.readlines()
        return "".join(lines[-15:])
    except FileNotFoundError:
        return "No logs generated yet."

@app.route("/login", methods=["POST"])
def login():
    cid, body = session["cid"], request.get_json(silent=True) or {}
    user, pw = body.get("username", ""), body.get("password", "")
    
    if cid in flagged:
        session["user"] = user
        return jsonify(status="ok")
        
    if user in USERS and check_password_hash(USERS[user], pw):
        session["user"] = user
        log(cid, "LOGIN_OK", user)
        return jsonify(status="ok")
        
    add_risk(cid, 15, f"failed login for '{user}'")
    return jsonify(status="invalid credentials"), 401

@app.route("/data")
def data():
    cid = session["cid"]
    if "user" not in session:
        add_risk(cid, 20, "/data without login")
        return jsonify(status="login required"), 401
        
    if cid in flagged:
        log(cid, "DECOY_SERVED")
        print('>> "Kyun aa gaya na maza? Dekha apni laaparwahi ka natija!"')
        return Response(tarpit_stream(cid), mimetype="application/json")
        
    try:
        real = decrypt_for_user(session["user"])
    except Exception as e:
        log(cid, "ERROR", str(e))
        return jsonify(status="access denied"), 500
        
    log(cid, "REAL_DATA_SERVED", session["user"])
    return Response(real, mimetype="application/json")

if __name__ == "__main__":
    app.run()