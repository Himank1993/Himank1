"""Render entrypoint. Preview mode never accepts personal information."""
import os
from waitress import serve
from app import application as marketplace
LIVE = os.getenv("PUBLIC_REGISTRATION", "0") == "1"
if LIVE and not os.getenv("DATA_DIR"):
    raise RuntimeError("Set DATA_DIR to a persistent disk before enabling public registration.")

def application(env, start):
    path = env.get("PATH_INFO", "/")
    if path == "/healthz":
        start("200 OK", [("Content-Type", "text/plain")])
        return [b"OK"]
    if not LIVE and (env.get("REQUEST_METHOD") not in ("GET", "HEAD") or path not in ("/", "/static/style.css", "/terms")):
        body = b"<!doctype html><html lang='en-NZ'><meta name='viewport' content='width=device-width,initial-scale=1'><title>OpenHomes NZ - Preview</title><link rel='stylesheet' href='/static/style.css'><main class='form-shell narrow'><h1>Coming soon</h1><p>This is a public preview. Free membership and property ads will open when permanent storage and launch safeguards are configured.</p><a class='btn' href='/'>Back to homepage</a></main></html>"
        start("200 OK", [("Content-Type","text/html; charset=utf-8"),("Cache-Control","no-store"),("X-Content-Type-Options","nosniff")])
        return [body]
    if not LIVE and path == "/":
        def preview_start(status, headers, exc_info=None):
            return start(status, [(k,v) for k,v in headers if k.lower() != "content-length"], exc_info)
        content = b"".join(marketplace(env, preview_start))
        notice = b"<div class='notice' role='status'>Public preview only. Membership and listing submissions are not open yet.</div>"
        return [content.replace(b"<main>", b"<main>"+notice,1)]
    return marketplace(env, start)

if __name__ == "__main__":
    serve(application, host="0.0.0.0", port=int(os.getenv("PORT","8000")), max_request_body_size=26*1024*1024)
