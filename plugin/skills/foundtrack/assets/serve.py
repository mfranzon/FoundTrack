#!/usr/bin/env python3
"""FoundTrack: serve the dashboard and save edits to tracker.json.

  python3 serve.py [--port 8765] [--data tracker.json]   serve on http://127.0.0.1:PORT
  python3 serve.py --check [--data tracker.json]         validate the data file and exit

The page (index.html) sits next to this script; the data file defaults to
tracker.json in the same folder. Standard library only.
"""
import argparse, json, os, re, shutil, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ENUMS = {
    "status": {"Idea", "Draft", "Scheduled", "Published"},
    "category": {"Build post", "Light post", "Community", "Other"},
    "type": {"Text", "Image", "Video", "Article", "Document", "Carousel"},
    "effort": {"Low", "Medium", "High"},
}
POST_NUMS = ("impressions", "reactions", "comments", "reposts", "saves")
SPRINT_NUMS = ("followers", "profileViews", "impressions", "engagements", "newFollowers", "linkClicks")


def problems(d):
    """Return a list of human-readable problems; empty means valid."""
    out = []
    if not isinstance(d, dict):
        return ["top level must be an object"]
    for k, t in (("posts", list), ("formats", list), ("accounts", list), ("sprints", dict)):
        if not isinstance(d.get(k), t):
            out.append(f"'{k}' must be a {t.__name__}")
    if out:
        return out
    s = d.get("settings", {})
    if not isinstance(s, dict):
        out.append("'settings' must be an object")
    else:
        if s.get("sprintStart") and not DATE.match(str(s["sprintStart"])):
            out.append("settings.sprintStart must be YYYY-MM-DD")
        if "sprintDays" in s and not (isinstance(s["sprintDays"], int) and s["sprintDays"] > 0):
            out.append("settings.sprintDays must be a positive integer")
    for kind in ("posts", "formats", "accounts"):
        ids = set()
        for i, r in enumerate(d[kind]):
            where = f"{kind}[{i}]"
            if not isinstance(r, dict):
                out.append(f"{where} must be an object"); continue
            rid = r.get("id")
            if not isinstance(rid, str) or not rid:
                out.append(f"{where} needs a string id")
            elif rid in ids:
                out.append(f"{where} repeats id '{rid}'")
            ids.add(rid)
            if kind == "posts":
                if r.get("date") and not DATE.match(str(r["date"])):
                    out.append(f"{where} ({rid}) date must be YYYY-MM-DD")
                for f, allowed in ENUMS.items():
                    if r.get(f) not in (None, "") and r[f] not in allowed:
                        out.append(f"{where} ({rid}) {f} '{r[f]}' is not one of {sorted(allowed)}")
                for f in POST_NUMS:
                    if r.get(f) not in (None, "") and not isinstance(r[f], (int, float)):
                        out.append(f"{where} ({rid}) {f} must be a number or \"\"")
    for key, sp in d["sprints"].items():
        if not re.match(r"^s\d+$", key) or not isinstance(sp, dict) or sp.get("n") != int(key[1:] or -1):
            out.append(f"sprints.{key}: key must be s<N> and the object must have n = N")
            continue
        for f in SPRINT_NUMS:
            if sp.get(f) not in (None, "") and not isinstance(sp[f], (int, float)):
                out.append(f"sprints.{key}.{f} must be a number or \"\"")
    return out


def make_handler(data_path):
    page = os.path.join(HERE, "index.html")

    class Handler(BaseHTTPRequestHandler):
        def send(self, code, body, ctype="application/json; charset=utf-8"):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path in ("/", "/index.html"):
                self.send(200, open(page, "rb").read(), "text/html; charset=utf-8")
            elif self.path == "/api/data":
                self.send(200, open(data_path, "rb").read())
            else:
                self.send(404, b'{"error":"not found"}')

        def do_PUT(self):
            if self.path != "/api/data":
                return self.send(404, b'{"error":"not found"}')
            try:
                data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            except Exception as e:
                return self.send(400, json.dumps({"error": f"not JSON: {e}"}).encode())
            errs = problems(data)
            if errs:
                return self.send(400, json.dumps({"error": "; ".join(errs[:5])}).encode())
            shutil.copyfile(data_path, data_path + ".bak")
            tmp = data_path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.write("\n")
            os.replace(tmp, data_path)
            self.send(200, b'{"ok":true}')

        def log_message(self, *a):
            pass

    return Handler


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--data", default=os.path.join(HERE, "tracker.json"))
    ap.add_argument("--check", action="store_true", help="validate the data file and exit")
    a = ap.parse_args()
    try:
        data = json.load(open(a.data, encoding="utf-8"))
    except Exception as e:
        sys.exit(f"cannot read {a.data}: {e}")
    errs = problems(data)
    if a.check:
        print("\n".join(errs) if errs else f"OK: {len(data['posts'])} posts, {len(data['sprints'])} sprints")
        sys.exit(1 if errs else 0)
    if errs:
        sys.exit("tracker.json has problems, fix them first:\n" + "\n".join(errs))
    print(f"FoundTrack on http://127.0.0.1:{a.port}  (Ctrl+C to stop)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(os.path.abspath(a.data))).serve_forever()


if __name__ == "__main__":
    main()
