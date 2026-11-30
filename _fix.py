from pathlib import Path

p = Path(r"d:\FILES AND ALL\Code\confess\index.html")
text = p.read_text(encoding="utf-8")
start = text.find("      Shreya Di,")
end = text.find('      <div class="letter" id="letter"></div>')
if start < 0 or end < 0:
    raise SystemExit(f"markers missing {start} {end}")
raw = text[start:end]
lines = [line.strip() for line in raw.splitlines()]
while lines and lines[0] == "":
    lines.pop(0)
while lines and lines[-1] == "":
    lines.pop()
body = "\n".join(lines)
block = '      <pre class="letter" id="letter">' + body + "</pre>\n"
div = '      <div class="letter" id="letter"></div>\n'
text = text[:start] + block + text[end + len(div) :]

old = """    function startMusic() {
      const pending = song.play();
      if (!pending) return;
      pending.then(() => {
        soundBtn.classList.remove("muted");
        soundBtn.textContent = "♫";
        soundBtn.setAttribute("aria-label", "Pause music");
      }).catch(() => {
        soundBtn.classList.add("muted");
        soundBtn.textContent = "♪";
        soundBtn.setAttribute("aria-label", "Play music");
      });
    }

    startMusic();
    document.addEventListener("pointerdown", () => {
      if (song.paused) startMusic();
    }, { once: true });

    soundBtn.addEventListener("click", () => {
      if (song.paused) {
        startMusic();
      } else {
        song.pause();
        soundBtn.classList.add("muted");
        soundBtn.textContent = "♪";
        soundBtn.setAttribute("aria-label", "Play music");
      }
    });

    document.getElementById("open").addEventListener("click", () => {
      startMusic();
"""
new = """    const tabId = String(Date.now());
    let playingHere = true;
    localStorage.setItem("confess-song", tabId);
    window.addEventListener("storage", (event) => {
      if (event.key === "confess-song" && event.newValue && event.newValue !== tabId) {
        playingHere = false;
        song.pause();
      }
    });

    function showPlaying() {
      soundBtn.classList.remove("muted");
      soundBtn.textContent = "♫";
      soundBtn.setAttribute("aria-label", "Pause music");
    }
    function showPaused() {
      soundBtn.classList.add("muted");
      soundBtn.textContent = "♪";
      soundBtn.setAttribute("aria-label", "Play music");
    }

    function startMusic() {
      if (!playingHere || !song.paused) return;
      const pending = song.play();
      if (!pending) return;
      pending.then(showPlaying).catch(showPaused);
    }

    startMusic();
    document.addEventListener("pointerdown", (event) => {
      if (event.target.closest && event.target.closest("#sound")) return;
      startMusic();
    });

    soundBtn.addEventListener("click", (event) => {
      event.stopPropagation();
      if (song.paused) {
        playingHere = true;
        localStorage.setItem("confess-song", tabId);
        startMusic();
      } else {
        song.pause();
        showPaused();
      }
    });

    document.getElementById("open").addEventListener("click", () => {
"""
if old not in text:
    raise SystemExit("script block not found")
text = text.replace(old, new, 1)
text = text.replace(
    "The song starts when she taps the first box, then keeps looping.",
    "One song starts when the page opens, then keeps looping.",
)
css_old = """      font-family: "Cormorant Garamond", serif;
      font-size: clamp(22px, 3vw, 28px);
      line-height: 1.55;
      white-space: pre-wrap;
    }"""
css_new = """      margin: 0;
      font-family: "Cormorant Garamond", serif;
      font-size: clamp(22px, 3vw, 28px);
      line-height: 1.55;
      white-space: pre-wrap;
      overflow-wrap: anywhere;
    }"""
if css_old not in text:
    raise SystemExit("css block not found")
text = text.replace(css_old, css_new, 1)
if text.count("<audio") != 1 or text.count("<pre") != 1:
    raise SystemExit(f"unexpected counts audio={text.count('<audio')} pre={text.count('<pre')}")
p.write_text(text, encoding="utf-8")
print("ok")
