import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from zoneinfo import ZoneInfo
import random

st.set_page_config(page_title="For Chichi ♡", page_icon="💗", layout="centered")

IST = ZoneInfo("Asia/Kolkata")
UNLOCK_TIME = datetime(2026, 12, 8, 0, 0, 0, tzinfo=IST)
TEST_MODE = False  # True = skip countdown for testing. Set back to False before sharing!

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Quicksand', sans-serif; }
.stApp { background: linear-gradient(135deg, #ffe5ef, #eee4ff); }
.main .block-container { max-width: 700px; padding-top: 3rem; }
h1, h2, h3, p, label { color: #754d70 !important; }
.stButton button {
    background: #e9b6d1; color: #653d60; border: 1px solid #d99fc1;
    border-radius: 18px; font-weight: 700; padding: 0.6rem 1.5rem;
}
.stButton button:hover { background: #dba4c5; color: white; }
.big { font-size: 40px; text-align: center; line-height: 1.3; }
</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------
defaults = {
    "unlocked": False,
    "screen": 0,
    "candles": [True] * 14,
    "balloons": [True] * 8,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ---------- COUNTDOWN LOCK ----------
now = datetime.now(IST)
if now < UNLOCK_TIME and not TEST_MODE:
    st.markdown("<h1 style='text-align:center;'>Not yet, Chichi 👀🔒</h1>", unsafe_allow_html=True)
    st.markdown(
        "<h3 style='text-align:center;'>Your surprise opens on 8 December 2026 at 12:00 AM 💗</h3>",
        unsafe_allow_html=True,
    )
    target_ms = int(UNLOCK_TIME.timestamp() * 1000)
    components.html(f"""
    <div style="font-family:'Quicksand',sans-serif;text-align:center;color:#754d70;">
      <div id="t" style="font-size:34px;font-weight:700;margin-top:10px;"></div>
      <div style="margin-top:8px;font-size:16px;">days : hours : minutes : seconds</div>
    </div>
    <script>
      const target = {target_ms};
      function tick() {{
        const d = target - Date.now();
        if (d <= 0) {{
          document.getElementById('t').innerText = "It's time! 🎉";
          setTimeout(() => window.parent.location.reload(), 1500);
          return;
        }}
        const days = Math.floor(d / 86400000);
        const h = Math.floor(d % 86400000 / 3600000);
        const m = Math.floor(d % 3600000 / 60000);
        const s = Math.floor(d % 60000 / 1000);
        const p = n => String(n).padStart(2, '0');
        document.getElementById('t').innerText = days + " : " + p(h) + " : " + p(m) + " : " + p(s);
      }}
      tick(); setInterval(tick, 1000);
    </script>
    """, height=130)
    st.write("Come back when the clock hits zero 🎀")
    if st.button("Check again ↻"):
        st.rerun()
    st.stop()

# ---------- PASSWORD ----------
if not st.session_state.unlocked:
    st.markdown("<h1 style='text-align:center;'>A little surprise 💗</h1>", unsafe_allow_html=True)
    st.write("Before entering, prove you're the birthday princess.")
    st.caption("Hint: Your favourite Avenger character 🦸‍♂️")
    password = st.text_input("Enter the secret password", type="password")
    if st.button("Unlock ♡"):
        if password.strip().lower() == "ironman":
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("Wrong password! Try again 😭")
    st.stop()

# ---------- INTRO ----------
if st.session_state.screen == 0:
    st.markdown("<h1 style='text-align:center;'>HAPPY 14TH, CHICHI!! 🎀</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>For Mokshita ♡</h3>", unsafe_allow_html=True)
    st.write("Also known as Chichi.")
    st.write("8 years of friendship, countless memories and unlimited nonsense.")
    st.write("I made a tiny game for your very special day.")
    st.write("Ready, darling?")
    if st.button("LESSGOOO 💗"):
        st.session_state.screen = 1
        st.rerun()

# ---------- QUESTION 1 ----------
elif st.session_state.screen == 1:
    st.title("Level 1 🎀")
    st.subheader("Our friendship in one sentence:")
    answer = st.radio("Choose your answer:", [
        "A public safety concern", "A perfectly normal friendship", "A peaceful experience"], key="q1")
    if st.button("Submit"):
        if answer == "A public safety concern":
            st.success("CORRECT. Unfortunately. 😭")
            st.session_state.screen = 2
            st.rerun()
        else:
            st.error("Girl, do you even know us?")

# ---------- QUESTION 2 ----------
elif st.session_state.screen == 2:
    st.title("Level 2 💌")
    st.subheader("Describe one of our conversations:")
    answer = st.radio("Choose wisely:", [
        "A 4-hour story with 17 side plots", "A short and sensible conversation",
        "A formal business meeting"], key="q2")
    if st.button("Submit"):
        if answer == "A 4-hour story with 17 side plots":
            st.success("YOU KNOW US TOO WELL.")
            st.session_state.screen = 3
            st.rerun()
        else:
            st.error("Try again, Chichi 😭")

# ---------- QUESTION 3 ----------
elif st.session_state.screen == 3:
    st.title("Level 3 💗")
    st.subheader("What's our most used word?")
    answer = st.radio("Think carefully...", ["Literally", "Okay", "Bruh"], key="q3")
    if st.button("Lock in 🔒"):
        if answer == "Bruh":
            st.success("BRUHHH. CORRECT. 😭")
            st.session_state.screen = 4
            st.rerun()
        else:
            st.error("BRUH. HOW DID YOU GET THAT WRONG?")

# ---------- GAME 1: BLOW THE CANDLES ----------
elif st.session_state.screen == 4:
    st.title("Level 4 🎂")
    st.subheader("Blow out all 14 candles!")
    candles = st.session_state.candles
    left = sum(candles)
    row1 = "".join("🕯️" if c else "💨" for c in candles[:7])
    row2 = "".join("🕯️" if c else "💨" for c in candles[7:])
    st.markdown(f"<div class='big'>{row1}<br>{row2}</div>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center;'>Candles left: <b>{left}</b></p>", unsafe_allow_html=True)
    if left > 0:
        if st.button("Blow 💨"):
            lit = [i for i, c in enumerate(candles) if c]
            for i in random.sample(lit, min(random.randint(1, 3), len(lit))):
                candles[i] = False
            st.rerun()
    else:
        st.success("All candles out! Make a wish 🌟")
        st.balloons()
        if st.button("Next game 🎈"):
            st.session_state.screen = 5
            st.rerun()

# ---------- GAME 2: POP THE BALLOONS ----------
elif st.session_state.screen == 5:
    st.title("Level 5 🎈")
    st.subheader("Pop all the balloons!")
    notes = ["You're amazing", "Best friend ever", "Chaotic queen", "So loved",
             "Main character", "My person", "Pure sunshine", "Stuck with me 😌"]
    balloons = st.session_state.balloons
    cols = st.columns(4)
    for i, alive in enumerate(balloons):
        with cols[i % 4]:
            if alive:
                if st.button("🎈", key=f"b{i}"):
                    balloons[i] = False
                    st.session_state.last_note = notes[i]
                    st.rerun()
            else:
                st.markdown("<div class='big'>💥</div>", unsafe_allow_html=True)
    if "last_note" in st.session_state:
        st.info(f"💌 {st.session_state.last_note}")
    if not any(balloons):
        st.success("All balloons popped! 🎉")
        if st.button("Next game 💳"):
            st.session_state.screen = 6
            st.rerun()

# ---------- GAME 3: SCRATCH CARDS ----------
elif st.session_state.screen == 6:
    st.title("Level 6 💳")
    st.subheader("Scratch the cards with your finger!")
    messages = ["You're special 💗", "You're loved 🎀", "You're my favourite human ✨"]
    cards = ""
    for i, m in enumerate(messages):
        cards += f"""
        <div class="card"><div class="msg">{m}</div>
        <canvas id="c{i}" width="260" height="110"></canvas></div>"""
    components.html(f"""
    <style>
      body {{ font-family:'Quicksand',sans-serif; margin:0; }}
      .wrap {{ display:flex; flex-wrap:wrap; gap:14px; justify-content:center; }}
      .card {{ position:relative; width:260px; height:110px; border-radius:16px; overflow:hidden;
               background:#fff4fa; border:2px solid #d99fc1; }}
      .msg {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center;
              font-size:20px; font-weight:700; color:#754d70; text-align:center; padding:6px; }}
      canvas {{ position:absolute; top:0; left:0; touch-action:none; }}
    </style>
    <div class="wrap">{cards}</div>
    <script>
      document.querySelectorAll('canvas').forEach(cv => {{
        const ctx = cv.getContext('2d');
        const g = ctx.createLinearGradient(0,0,260,110);
        g.addColorStop(0,'#e9b6d1'); g.addColorStop(1,'#c9b3ee');
        ctx.fillStyle = g; ctx.fillRect(0,0,260,110);
        ctx.fillStyle = '#fff'; ctx.font = '700 18px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('Scratch me ✨', 130, 62);
        let down = false;
        const scratch = e => {{
          if (!down) return;
          const r = cv.getBoundingClientRect();
          const t = e.touches ? e.touches[0] : e;
          ctx.globalCompositeOperation = 'destination-out';
          ctx.beginPath(); ctx.arc(t.clientX - r.left, t.clientY - r.top, 16, 0, 7); ctx.fill();
        }};
        cv.addEventListener('mousedown', () => down = true);
        cv.addEventListener('mouseup', () => down = false);
        cv.addEventListener('mouseleave', () => down = false);
        cv.addEventListener('mousemove', scratch);
        cv.addEventListener('touchstart', e => {{ down = true; scratch(e); e.preventDefault(); }});
        cv.addEventListener('touchmove', e => {{ scratch(e); e.preventDefault(); }});
        cv.addEventListener('touchend', () => down = false);
      }});
    </script>
    """, height=420)
    if st.button("Open final message 💗"):
        st.session_state.screen = 7
        st.rerun()

# ---------- FINAL MESSAGE ----------
elif st.session_state.screen == 7:
    st.balloons()
    st.markdown("<h1 style='text-align:center;'>HAPPY BIRTHDAY, CHICHI!! 💗</h1>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'>You're my unofficial wife gurlll. 💗</h2>", unsafe_allow_html=True)
    st.write("""
    Eight years, and now almost 9, of memories, laughter, random conversations
    and moments I'll always be grateful for.

    Thank you for being such an important part of my life.
    I hope your 14th year brings you endless happiness,
    new adventures and everything you've been wishing for.

    Never stop being your chaotic, wonderful self.

    Love you loads, Chichi.
    And I know that'll never change.
    You're def stuck with me, always and forever.🎀✌🏻😋
    """)
    st.divider()
    st.markdown("<h3 style='text-align:center;'>Made with love, just for you ♡</h3>", unsafe_allow_html=True)
    if st.button("Play again ↻"):
        st.session_state.screen = 0
        st.session_state.candles = [True] * 14
        st.session_state.balloons = [True] * 8
        st.session_state.pop("last_note", None)
        st.rerun()
