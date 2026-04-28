import streamlit as st
import random
from datetime import datetime
import math

# 1. SETUP & THEME
st.set_page_config(page_title="Summer Secret", page_icon="🐚", layout="wide")

# --- FIXED PROGRESS LOGIC ---
day_one_date = datetime(2026, 5, 1) 
today = datetime.now()

if today < day_one_date:
    current_day = 0  # It hasn't started yet!
else:
    current_day = (today - day_one_date).days + 1

total_days = 60
# -----------------------------

st.markdown(f"""
    <style>
    .stApp {{ background-color: #F5F5DC !important; }}
    h1, h2, h3, p, span, label, .stMarkdown {{
        color: #5D4037 !important;
        font-family: 'Comic Sans MS', cursive !important;
    }}
    .beach-footer {{
        position: fixed; bottom: 0; left: 0; width: 100%; height: 70px;
        background: #F4D03F !important; border-top: 5px solid #F7DC6F;
        z-index: 2000; text-align: center;
    }}
    .name-on-sand {{
        color: #5D4037 !important; font-weight: bold; font-size: 18px;
        margin-top: 15px; display: inline-block;
    }}
    [data-testid="column"] {{
        background: rgba(255, 255, 255, 0.9) !important;
        padding: 15px !important; border-radius: 25px !important;
        border: 3px solid #FFCC80 !important;
    }}
    </style>
    """, unsafe_allow_html=True)

# 2. FRUIT GARDEN
fruit_list = ["🍋", "🫐", "🍇", "🍓", "🥝", "🍍"]
fruit_html = "".join([f'<div style="position: fixed; top: {random.randint(10, 80)}%; left: {random.randint(2, 95)}%; font-size: 20px; z-index: 1000; pointer-events: none; opacity: 0.6;">{f}</div>' for f in random.choices(fruit_list, k=25)])
st.markdown(fruit_html, unsafe_allow_html=True)

# 3. SIDEBAR: MUSIC & CASTLE
with st.sidebar:
    st.markdown(f"## 📅 {today.strftime('%A')}")
    st.write(f"{today.strftime('%d %B %Y')}")
    st.write("---")
    st.header("📻 Summer Radio")
    st.link_button("▶️ Play Golden Brown", "https://youtube.com")
    
    st.write("---")
    st.write("🏰 **Your Fortress**")
    # Sand only fills if current_day > 0
    fill = (current_day / total_days) * 80 if current_day > 0 else 0
    st.markdown(f'''
        <svg width="150" height="150" viewBox="0 0 100 110">
            <path d="M20 100 L20 60 L40 60 L40 40 L60 40 L60 60 L80 60 L80 100 Z" fill="none" stroke="#FFCC80" stroke-width="2"/>
            <path d="M20 100 L20 {100-fill} L80 {100-fill} L80 100 Z" fill="#F4D03F"/>
            <text x="20" y="30" font-size="8" fill="#FFCC80">{"Waiting for May 1st..." if current_day == 0 else "Sand Dropping..."}</text>
        </svg>
    ''', unsafe_allow_html=True)
    st.caption(f"Day {current_day} of {total_days}")

# 4. MAIN SCREEN: POLAROID STRING
photos = ["☀️", "🍦", "🌊", "🌴", "🍉", "🕶️", "⛱️", "📸", "🎡"]
# Only show photos if the holiday has started
display_count = (current_day // 5) + 1 if current_day > 0 else 0

polaroid_html = '<div style="text-align: center; height: 130px; padding-top: 20px;">'
polaroid_html += '<hr style="border: none; border-top: 2px dashed #D7B19D; width: 80%; margin: 0 auto; position: relative; top: 40px;">'
if display_count > 0:
    for i in range(min(display_count, len(photos))):
        offset = math.pow(i - (display_count/2), 2) * 3 
        polaroid_html += f'<div style="display:inline-block; width:55px; height:65px; background:white; margin:0 10px; padding:5px; border:1px solid #ddd; transform: translateY({offset}px); box-shadow: 2px 2px 5px rgba(0,0,0,0.1); font-size:25px; position: relative; z-index: 10;">{photos[i]}</div>'
else:
    polaroid_html += '<p style="position:relative; top:50px; color:#D7B19D; font-style:italic;">Holidays arriving soon...</p>'
polaroid_html += '</div>'
st.markdown(polaroid_html, unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center;'>☀️ Summer Secret</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; font-size: 20px;'><b>Today is {today.strftime('%A, %B %d')}</b></p>", unsafe_allow_html=True)

if current_day == 0:
    st.markdown(f"<p style='text-align: center; color: #8D6E63;'>The adventure begins in {(day_one_date - today).days + 1} days! 🧊</p>", unsafe_allow_html=True)
else:
    st.markdown(f"<p style='text-align: center; color: #8D6E63;'>Day {current_day} of {total_days} • {60 - current_day} days of sun left!</p>", unsafe_allow_html=True)

# 5. INPUT & TASKS
if "tasks" not in st.session_state: st.session_state.tasks = []
new_task = st.text_input("", placeholder="Type a secret summer goal...", label_visibility="collapsed")
if st.button("Freeze It! ❄️"):
    if new_task:
        st.session_state.tasks.append({"name": new_task, "done": False, "cid": random.randint(0,100), "time": datetime.now()})
        st.rerun()

st.divider()

if st.session_state.tasks:
    cols = st.columns(3)
    for i, task in enumerate(st.session_state.tasks):
        with cols[i % 3]:
            # Always show popsicles on Day 0/1
            color = ["#FF8A80", "#FFD180", "#80D8FF", "#F06292"][task['cid'] % 4]
            opacity = "0.2" if task['done'] else "1.0"
            st.markdown(f'''
                <svg width="80" height="100">
                    <rect x="25" y="10" width="30" height="70" rx="10" fill="{color}" opacity="{opacity}"/>
                    <rect x="37" y="80" width="6" height="15" fill="#D7B19D"/>
                </svg>
            ''', unsafe_allow_html=True)
            task['done'] = st.checkbox(f"**{task['name']}**", value=task['done'], key=f"t_{i}")
            st.caption(f"🕒 {task['time'].strftime('%I:%M %p')}")

# 6. FOOTER
st.markdown(f"""
    <div class="beach-footer">
        <span class="name-on-sand">🐚 🦀 Created by ASHMEET 🦀 🐚</span>
    </div>
    """, unsafe_allow_html=True)
