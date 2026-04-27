import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Things I Thought Were Just Me",
    page_icon="🧠",
    layout="wide"
)

AUDIO_FOLDER = Path(__file__).parent

episodes = [
    {
        "id": 1,
        "title": "Why Do I Feel Fine… Until I Don't?",
        "theme": "Fear, anxiety, and why emotions come back",
        "description": "A reflective episode about how old emotional patterns can return even when life looks fine on the surface.",
        "duration": "Episode 1",
        "audio_file": AUDIO_FOLDER / "episode1.m4a",
    },
    {
        "id": 2,
        "title": "Why Do I Overthink Everything at Night?",
        "theme": "Sleep, PFC vs amygdala, emotional regulation",
        "description": "An episode about why nighttime makes thoughts louder and emotions feel harder to manage.",
        "duration": "Episode 2",
        "audio_file": AUDIO_FOLDER / "episode2.m4a",
    },
    {
        "id": 3,
        "title": "Why Do I Keep Wanting Things That Don't Actually Make Me Happy?",
        "theme": "Reward, dopamine, motivation, and wanting vs. liking",
        "description": "A reflective episode about why we chase things that seem exciting but do not always leave us fulfilled.",
        "duration": "Episode 3",
        "audio_file": AUDIO_FOLDER / "episode3.m4a",
    },
    {
        "id": 4,
        "title": "Why Do I React Before I Even Think?",
        "theme": "Amygdala, impulse, emotion, and the brain's fast reactions",
        "description": "An episode about why emotional reactions can happen before logic has time to catch up.",
        "duration": "Episode 4",
        "audio_file": AUDIO_FOLDER / "episode4.m4a",
    },
    {
        "id": 5,
        "title": "Why Do Certain Places or People Change How I Feel Instantly?",
        "theme": "Memory, context, emotional triggers, and association",
        "description": "A reflective episode about how people, places, and memories can shift our emotions almost immediately.",
        "duration": "Episode 5",
        "audio_file": AUDIO_FOLDER / "episode5.m4a",
    },
    {
        "id": 6,
        "title": "Why Do I Feel So Drained Even When I Didn't Do Much?",
        "theme": "Stress, emotional labor, energy, and mental fatigue",
        "description": "An episode about how emotional and cognitive stress can leave the body feeling exhausted.",
        "duration": "Episode 6",
        "audio_file": AUDIO_FOLDER / "episode6.m4a",
    },
    {
        "id": 7,
        "title": "Why Do I Sometimes Feel Numb Instead of Stressed?",
        "theme": "Shutdown, overwhelm, dissociation, and emotional protection",
        "description": "A reflective episode about why the brain may respond to stress by going quiet instead of reacting loudly.",
        "duration": "Episode 7",
        "audio_file": AUDIO_FOLDER / "episode7.m4a",
    },
    {
        "id": 8,
        "title": "Why Do I Overthink Things That Probably Don't Even Matter?",
        "theme": "Rumination, anxiety, uncertainty, and mental loops",
        "description": "An episode about why small worries can grow huge in our heads, even when we know they may not matter.",
        "duration": "Episode 8",
        "audio_file": AUDIO_FOLDER / "episode8.m4a",
    },
]

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffe6f2, #e6f3ff);
    }

    .title {
        text-align: center;
        font-size: 48px;
        font-weight: 800;
        color: #38405f;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 20px;
        color: #5f6f89;
        margin-bottom: 15px;
    }

    .episode-card {
        background-color: rgba(255, 255, 255, 0.75);
        border: 2px solid #f7b7d2;
        border-radius: 25px;
        padding: 25px;
        margin-bottom: 15px;
        box-shadow: 0px 6px 18px rgba(0,0,0,0.08);
    }

    .episode-title {
        font-size: 26px;
        font-weight: 700;
        color: #35405f;
    }

    .theme {
        font-size: 17px;
        font-weight: 600;
        color: #6b7fa6;
        margin-top: 8px;
    }

    .description {
        font-size: 16px;
        color: #444;
        margin-top: 12px;
    }

    .tag {
        display: inline-block;
        background-color: #d9ecff;
        color: #35405f;
        padding: 6px 12px;
        border-radius: 20px;
        margin-top: 12px;
        margin-right: 8px;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("<div class='title'>🧠 Things I Thought Were Just Me</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>A soft, reflective podcast about psychology, emotions, and real life.</div>",
    unsafe_allow_html=True
)
st.markdown(
    "<div style='text-align:center; font-size:16px; color:#a0a0a0; margin-bottom:30px;'>by Savvy Dress</div>",
    unsafe_allow_html=True
)

search = st.text_input("Search episodes", placeholder="Search by title, theme, or description...")

filtered_episodes = [
    ep for ep in episodes
    if search.lower() in ep["title"].lower()
    or search.lower() in ep["theme"].lower()
    or search.lower() in ep["description"].lower()
]

for ep in filtered_episodes:
    st.markdown(
        f"""
        <div class="episode-card">
            <div class="episode-title">🎧 EPISODE {ep["id"]} — "{ep["title"]}"</div>
            <div class="theme">{ep["theme"]}</div>
            <div class="description">{ep["description"]}</div>
            <span class="tag">{ep["duration"]}</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    if ep["audio_file"].exists():
        st.audio(str(ep["audio_file"]))
    else:
        st.warning(f"Audio file not found: {ep['audio_file']}")