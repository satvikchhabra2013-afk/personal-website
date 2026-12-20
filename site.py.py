import http.server
import socketserver

PAGES = {
    "/": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Home</title>
  <style>{css}</style>
</head>
<body>
  <nav>
    <a href="/" class="active">Home</a>
    <a href="/about">About</a>
    <a href="/projects">Projects</a>
  </nav>
  <main>
    <div class="avatar">🧑‍💻</div>
    <h1>Hi, I'm Satvik 👋</h1>
    <p class="lead">Welcome to my first site, built with a tutorial at 3 am in VS Code, using Python.</p>
    <div class="card">
      <h2>Currently</h2>
      <p>Working on this website. This is the first prototype.</p>
      <p><strong>Goal:</strong> 29 hours of coding</p>
      <div class="progress"><div class="progress-bar" style="width: 2.2%;"></div></div>
      <p class="small">Progress toward 29 hours: updating the bar as i build.</p>
    </div>
    <div class="card">
      <h2>Start here</h2>
      <p>Learn more on the <a href="/about">About</a> page, or see what I've built on <a href="/projects">Projects</a>.</p>
    </div>
  </main>
  <footer>© 2026 Satvik · Built with Python 🐍</footer>
</body>
</html>""",

    "/about": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>About</title>
  <style>{css}</style>
</head>
<body>
  <nav>
    <a href="/">Home</a>
    <a href="/about" class="active">About</a>
    <a href="/projects">Projects</a>
  </nav>
  <main>
    <h1>About</h1>
    <p class="lead">I'm a student, just starting with Hack Club. This is my first project.</p>
    <div class="card">
      <h2>A bit about me</h2>
      <p>I like playing games and relaxing at home. 🎮🛋️</p>
    </div>
    <div class="card">
      <h2>Contact</h2>
      <p>📧 <a href="mailto:satvikchhabra2013@gmail.com">satvikchhabra2013@gmail.com</a></p>
    </div>
    <div class="card">
      <h2>Hack Club</h2>
      <p>
        <a href="https://hackclub.com" target="_blank" class="btn">Visit Hack Club</a>
      </p>
      <p>
        <a href="https://voyage.hackclub.com/?ref=julius_caeser" target="_blank" class="btn">Join using my referral link</a>
      </p>
      <p>
        <a href="https://voyage.hackclub.com/u/julius_caeser" target="_blank" class="btn btn-outline">Follow me on Hack Club's latest campaign</a>
      </p>
    </div>
  </main>
  <footer>© 2026 Satvik · Built with Python 🐍</footer>
</body>
</html>""",

    "/projects": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Projects</title>
  <style>{css}</style>
</head>
<body>
  <nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
    <a href="/projects" class="active">Projects</a>
  </nav>
  <main>
    <h1>Projects</h1>
    <p class="lead">Things I've built so far.</p>
    <div class="card">
      <h2>This website 🌐</h2>
      <p>My first site, written in Python as a single file. <strong>Status: first prototype released.</strong></p>
    </div>
    <div class="card">
      <h2>Hack Club journey 🚀</h2>
      <p>Working through Hack Club projects, one step at a time.</p>
    </div>
  </main>
  <footer>© 2026 Satvik · Built with Python 🐍</footer>
</body>
</html>""",
}

CSS = """
* {
  box-sizing: border-box;
}
body {
  font-family: system-ui, sans-serif;
  margin: 0;
  min-height: 100vh;
  line-height: 1.6;
  color: #1f2937;
  background: linear-gradient(135deg, #fff5f7 0%, #eef4ff 100%);
  display: flex;
  flex-direction: column;
}
nav {
  background: #ec3750;
  padding: 1rem 2rem;
  display: flex;
  gap: 1rem;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
nav a {
  color: white;
  text-decoration: none;
  font-weight: bold;
  padding: 0.35rem 0.7rem;
  border-radius: 8px;
  transition: background 0.2s, transform 0.2s;
}
nav a:hover {
  background: rgba(255, 255, 255, 0.25);
  transform: translateY(-2px);
}
nav a.active {
  background: rgba(255, 255, 255, 0.3);
}
main {
  flex: 1;
  width: 100%;
  max-width: 680px;
  margin: 2.5rem auto;
  padding: 2rem;
  background: white;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
  animation: fadeUp 0.5s ease-out;
}
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
.avatar {
  width: 96px;
  height: 96px;
  border-radius: 50%;
  background: linear-gradient(135deg, #ec3750, #338eda);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2.5rem;
  margin: 0 auto 1rem;
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.15);
}
h1 {
  color: #ec3750;
  font-size: 2.5rem;
  margin-top: 0;
}
h2 {
  color: #338eda;
  margin-top: 0;
}
.lead {
  font-size: 1.15rem;
  color: #4b5563;
}
.small {
  font-size: 0.85rem;
  color: #6b7280;
  margin-bottom: 0;
}
a {
  color: #338eda;
}
.card {
  background: #fff;
  border-left: 6px solid #33d6a6;
  padding: 1rem 1.25rem;
  margin: 1rem 0;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  transition: transform 0.2s, box-shadow 0.2s;
}
.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.12);
}
.progress {
  background: #e5e7eb;
  border-radius: 999px;
  height: 12px;
  overflow: hidden;
  margin: 0.5rem 0;
}
.progress-bar {
  background: linear-gradient(90deg, #33d6a6, #338eda);
  height: 100%;
  border-radius: 999px;
}
.btn {
  display: inline-block;
  background: #338eda;
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  text-decoration: none;
  font-weight: bold;
  transition: transform 0.2s;
}
.btn:hover {
  transform: scale(1.04);
}
.btn-outline {
  background: white;
  color: #338eda;
  border: 2px solid #338eda;
}
footer {
  text-align: center;
  padding: 1rem;
  color: #6b7280;
  font-size: 0.9rem;
}
"""

class SiteHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.rstrip("/") or "/"
        if path in PAGES:
            body = PAGES[path].format(css=CSS).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_error(404, "Page not found")

if __name__ == "__main__":
    PORT = 8000
    with socketserver.TCPServer(("", PORT), SiteHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        httpd.serve_forever()
