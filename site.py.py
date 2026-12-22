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
    <a href="/now">Now</a>
  </nav>
  <main>
    <div class="intro">
      <div class="avatar" aria-hidden="true">S</div>
      <div>
        <p class="eyebrow">Personal corner of the internet</p>
        <h1>Hi, I'm Satvik.</h1>
      </div>
    </div>
    <p class="lead">I’m learning by making things and leaving the rough edges in. This is the first version of my site, mostly built in VS Code with Python, a few tutorials open, and probably too many tabs.</p>
    <p class="aside">yes, the 3 am tutorial attempt is real. no, I do not recommend starting a project that late.</p>
    <div class="card">
      <h2>Right now</h2>
      <p>Working on this website and trying to make it feel a little more like me instead of something that came out of a template.</p>
      <dl class="facts">
        <div><dt>Listening to</dt><dd>whatever is open in the tab while I code</dd></div>
        <div><dt>Usually doing</dt><dd>games, homework, or poking at a project</dd></div>
        <div><dt>On the desk</dt><dd>VS Code, Python, snacks, and a questionable number of tabs</dd></div>
      </dl>
      <p><strong>Small coding goal:</strong> 29 hours total</p>
      <div class="progress"><div class="progress-bar" style="width: 2.2%;"></div></div>
      <p class="small">The bar is not especially scientific. I’m updating it as I go.</p>
    </div>
    <div class="card">
      <h2>Where to wander</h2>
      <p>The <a href="/about">about page</a> has a bit of context. The <a href="/projects">projects page</a> is small on purpose — I’d rather show things that exist than a long list of things I might make someday.</p>
    </div>
    <div class="card log-card">
      <h2>Recent-ish</h2>
      <ul class="log">
        <li><time>Today</time> changed this from “welcome to my website” to something that sounds more like a person.</li>
        <li><time>Last session</time> got the pages routing and fixed the layout enough that I don’t immediately close the tab.</li>
        <li><time>Earlier</time> started with a tutorial and slowly took it apart to understand it.</li>
      </ul>
    </div>
  </main>
  <footer>© 2026 Satvik · handmade-ish, served by Python · <a href="/now">what I'm doing now</a></footer>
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
    <a href="/now">Now</a>
  </nav>
  <main>
    <p class="eyebrow">About / the slightly longer version</p>
    <h1>About me</h1>
    <p class="lead">I'm a student just starting with Hack Club. I’m new enough that I’m still figuring out which little errors are normal and which ones mean I have completely misunderstood the file.</p>
    <div class="card">
      <h2>A bit about me</h2>
      <p>I like playing games and relaxing at home. I’m the kind of person who opens a project to “just check it quickly” and comes back later having changed several things that did not need changing.</p>
      <p>At the moment, that project is usually learning enough code to build whatever idea was stuck in my head.</p>
    </div>
    <div class="card">
      <h2>How this site happened</h2>
      <p>This was originally a tutorial project. I followed the setup, got something running, and then began changing words and details so it would stop looking like everyone else’s result.</p>
      <p>The current version is not trying to be a polished company website. It’s a place to practise, show what I’ve made, and remember what I was trying to learn.</p>
    </div>
    <div class="card">
      <h2>Things I’m interested in</h2>
      <ul class="plain-list">
        <li>making small programs and websites</li>
        <li>games, especially when I should probably be doing something else</li>
        <li>finding out how projects actually work instead of only watching someone explain them</li>
        <li>learning what to do when it doesn’t work the first time</li>
      </ul>
    </div>
    <div class="card">
      <h2>Contact</h2>
      <p>📧 <a href="mailto:satvikchhabra2013@gmail.com">satvikchhabra2013@gmail.com</a></p>
      <p class="small">Email is best. I might take a little while to reply, especially if I’m busy or mid-project.</p>
    </div>
    <div class="card">
      <h2>Hack Club</h2>
      <p>I’m still getting started, but I’ve found Hack Club useful for seeing what other people make and giving myself something concrete to work toward.</p>
      <p><a href="https://hackclub.com" target="_blank" rel="noopener" class="btn">Visit Hack Club</a>
        <a href="https://voyage.hackclub.com/?ref=julius_caeser" target="_blank" rel="noopener" class="btn">Join with my referral link</a>
        <a href="https://voyage.hackclub.com/u/julius_caeser" target="_blank" rel="noopener" class="btn btn-outline">My Hack Club campaign</a></p>
    </div>
  </main>
  <footer>© 2026 Satvik · more coming, probably</footer>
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
    <a href="/now">Now</a>
  </nav>
  <main>
    <p class="eyebrow">Projects / work in progress</p>
    <h1>Things I've made</h1>
    <p class="lead">Not a massive portfolio (yet). Here are the things that have crossed the line from “idea” to “actually exists.”</p>
    <div class="card project-card">
      <h2>This website 🌐</h2>
      <p>My first site, served by a small Python HTTP server and kept in a single file. It started from a tutorial and has slowly become a place for my own words and experiments.</p>
      <p><strong>Status:</strong> first prototype, actively changing.</p>
      <p class="small">What I’m learning: Python routing, HTML, CSS, spacing, and why browser refreshes sometimes feel like a debugging tool.</p>
    </div>
    <div class="card project-card">
      <h2>Hack Club journey 🚀</h2>
      <p>Working through Hack Club projects and putting the pieces together one step at a time. Some of this is following instructions; some of it is trying to understand enough to make a change on purpose.</p>
      <p><strong>Status:</strong> just starting.</p>
    </div>
    <div class="card">
      <h2>Next on the list</h2>
      <p>I want to add a real project here once I’ve finished something worth documenting — not just a half-finished folder and an optimistic README.</p>
    </div>
  </main>
  <footer>© 2026 Satvik · projects, updated when there’s something new</footer>
</body>
</html>""",

    "/now": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Now</title>
  <style>{css}</style>
</head>
<body>
  <nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
    <a href="/projects">Projects</a>
    <a href="/now" class="active">Now</a>
  </nav>
  <main>
    <p class="eyebrow">Now / December 2026</p>
    <h1>What I'm doing lately</h1>
    <p class="lead">This is a snapshot, not a permanent list. I’ll change it when something changes.</p>
    <div class="card">
      <h2>Making</h2>
      <p>Mostly this personal site, plus small experiments in Python and the occasional Hack Club project.</p>
    </div>
    <div class="card">
      <h2>Learning</h2>
      <p>How pages are served, how HTML and CSS fit together, and which parts of a project are worth understanding instead of copying.</p>
    </div>
    <div class="card">
      <h2>Trying to remember</h2>
      <p>That a simple page that works is better than an elaborate page I never finish. Also, to save the file before refreshing.</p>
    </div>
  </main>
  <footer>© 2026 Satvik · updated manually</footer>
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
  padding: 0.8rem max(1.25rem, calc((100vw - 680px) / 2));
  display: flex;
  gap: 0.35rem;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  overflow-x: auto;
}
nav a {
  color: white;
  text-decoration: none;
  font-weight: 700;
  padding: 0.35rem 0.7rem;
  border-radius: 8px;
  transition: background 0.2s, transform 0.2s;
  white-space: nowrap;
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
  max-width: 720px;
  margin: 2.5rem auto;
  padding: 2.25rem;
  background: white;
  border-radius: 16px;
  border: 1px solid rgba(31, 41, 55, 0.08);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
  animation: fadeUp 0.5s ease-out;
}
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
.intro {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 0.5rem;
}
.intro h1 {
  margin: 0;
}
.avatar {
  width: 96px;
  height: 96px;
  flex: 0 0 96px;
  border-radius: 50%;
  background: linear-gradient(135deg, #ec3750, #338eda);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-family: Georgia, serif;
  font-size: 3.25rem;
  font-weight: 700;
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.15);
}
h1 {
  color: #ec3750;
  font-size: clamp(2.15rem, 8vw, 2.65rem);
  line-height: 1.05;
  margin-top: 0;
}
h2 {
  color: #338eda;
  margin-top: 0;
}
.eyebrow {
  margin: 0 0 0.25rem;
  color: #6b7280;
  font-size: 0.78rem;
  font-weight: 800;
  letter-spacing: 0.12em;
  text-transform: uppercase;
}
.lead {
  font-size: 1.15rem;
  color: #4b5563;
}
.aside {
  width: fit-content;
  margin: 1.25rem 0 1.5rem;
  padding: 0.35rem 0.65rem;
  background: #fff6cc;
  color: #6b5a12;
  font-family: Georgia, serif;
  font-size: 0.92rem;
  transform: rotate(-0.5deg);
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
.facts {
  margin: 0.75rem 0 1.25rem;
  border-top: 1px solid #e5e7eb;
}
.facts div {
  display: grid;
  grid-template-columns: 110px 1fr;
  gap: 0.75rem;
  padding: 0.55rem 0;
  border-bottom: 1px solid #e5e7eb;
}
.facts dt {
  color: #6b7280;
  font-size: 0.85rem;
}
.facts dd {
  margin: 0;
}
.log {
  margin: 0.25rem 0 0;
  padding-left: 1.25rem;
}
.log li {
  margin: 0.65rem 0;
  padding-left: 0.15rem;
}
.log time {
  display: inline-block;
  min-width: 5.5rem;
  color: #ec3750;
  font-size: 0.78rem;
  font-weight: 800;
  text-transform: uppercase;
}
.plain-list {
  padding-left: 1.2rem;
}
.plain-list li {
  margin: 0.4rem 0;
}
.project-card {
  position: relative;
  border-left-color: #338eda;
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
  margin: 0.15rem 0.15rem 0.15rem 0;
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
footer a {
  color: inherit;
}

@media (max-width: 640px) {
  main {
    width: auto;
    margin: 1.25rem 0.75rem;
    padding: 1.35rem;
  }
  .intro {
    align-items: flex-start;
  }
  .avatar {
    width: 72px;
    height: 72px;
    flex-basis: 72px;
    font-size: 2.5rem;
  }
  .facts div {
    grid-template-columns: 1fr;
    gap: 0.15rem;
  }
  .log time {
    display: block;
  }
  nav {
    padding-left: 0.75rem;
  }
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
