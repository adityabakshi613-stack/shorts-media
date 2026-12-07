"""Publishes due Gaming Sane reels to Instagram (Instagram API with Instagram Login). Runs from GitHub Actions."""
import datetime as dt, json, os, sys, time, urllib.parse, urllib.request

SHA = "757ef4cff23465164188133b6936948c1010efbb"  # media branch commit holding the 100 MP4s
RAW = f"https://raw.githubusercontent.com/adityabakshi613-stack/shorts-media/{SHA}/"
API = "https://graph.instagram.com/v21.0"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
TOKEN, UID = os.environ.get("IG_TOKEN"), os.environ.get("IG_USER_ID")
if not (TOKEN and UID): print("IG secrets not set yet"); sys.exit(0)

def call(path, data=None):
    url = f"{API}/{path}"
    if data is None:
        url += ("&" if "?" in url else "?") + "access_token=" + TOKEN
        req = urllib.request.Request(url)
    else:
        req = urllib.request.Request(url, data=urllib.parse.urlencode({**data, "access_token": TOKEN}).encode())
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        raise RuntimeError(e.read().decode()[:400])

sched = json.load(open("schedule/gs100.json"))
state_p = "schedule/ig_state.json"
state = json.load(open(state_p)) if os.path.exists(state_p) else {}
now = dt.datetime.now(IST)
due = [s for s in sched if s["file"] not in state
       and dt.datetime.fromisoformat(f"{s['date']}T{s['time']}:00+05:30") <= now
       and now - dt.datetime.fromisoformat(f"{s['date']}T{s['time']}:00+05:30") < dt.timedelta(hours=6)]
for s in due[:2]:  # at most 2 per run so a backlog never floods the feed
    try:
        c = call(f"{UID}/media", {"media_type": "REELS", "video_url": RAW + s["file"], "caption": s["ig_caption"], "share_to_feed": "true"})
        for _ in range(40):
            st = call(f"{c['id']}?fields=status_code")
            if st.get("status_code") == "FINISHED": break
            if st.get("status_code") == "ERROR": raise RuntimeError(f"container error {st}")
            time.sleep(15)
        p = call(f"{UID}/media_publish", {"creation_id": c["id"]})
        state[s["file"]] = {"id": p["id"], "at": dt.datetime.now(IST).isoformat(timespec="minutes")}
        print("posted", s["file"], p["id"])
    except Exception as e:
        print("FAILED", s["file"], e); state.setdefault("_errors", []).append(f"{s['file']}: {e}"[:300])
json.dump(state, open(state_p, "w"), indent=1)
print(f"due {len(due)}, posted total {len([k for k in state if not k.startswith('_')])}")
