import streamlit as st
import requests

# =========================================================
# MOBILE-FIRST SYSTEM SETTINGS & GEMINI DARK THEME
# =========================================================
st.set_page_config(
    page_title="STAY IN THE WORD",
    page_icon="🙏",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom responsive CSS optimized for touchscreens and variable display widths
st.markdown(
    """
    <style>
    /* Global layout constraints for phone viewport widths */
    .stApp { 
        background-color: #0f0f11 !important; 
        color: #f3f4f6 !important; 
    }
    
    /* Input box sizing optimized for thumbs */
    input { 
        background-color: #1e1e24 !important; 
        color: #f3f4f6 !important; 
        border: 1px solid #3a3a44 !important; 
        border-radius: 12px !important; 
        padding: 12px !important;
        font-size: 16px !important; /* Prevents iOS auto-zoom behavior on focus */
    }
    .stTextInput label { color: #a0a0ab !important; }
    
    /* Mobilized Touch-Friendly Accordion Cards */
    details.verse-card {
        background-color: #1e1e24;
        padding: 16px;
        border-radius: 12px;
        border-left: 5px solid #7a5af8;
        margin-bottom: 14px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.15);
        cursor: pointer;
        -webkit-tap-highlight-color: transparent; /* Removes blue tap flash on mobile browsers */
    }
    
    /* Larger click/tap target sizes for mobile accessibility */
    summary {
        list-style: none;
        outline: none;
        padding: 4px 0;
    }
    summary::-webkit-details-marker {
        display: none;
    }
    
    .verse-ref {
        color: #4285f4;
        font-weight: bold;
        font-size: 1.1rem;
        margin-bottom: 6px;
        letter-spacing: 0.5px;
    }
    .verse-text {
        color: #f3f4f6;
        font-style: italic;
        line-height: 1.5;
        font-size: 1rem;
        margin-bottom: 6px;
    }
    .click-hint {
        color: #9b51e0;
        font-weight: 500;
        font-size: 0.85rem;
        margin-top: 8px;
    }
    
    /* Scrollable Box for Chapter Reading on Small Screens */
    .chapter-box {
        margin-top: 15px;
        padding-top: 15px;
        border-top: 1px dashed #3a3a44;
        color: #b0b0bc;
        font-size: 0.95rem;
        line-height: 1.6;
        font-style: normal;
        max-height: 250px; /* Reduced box height slightly to fit inside mobile panels */
        overflow-y: auto;
    }
    .chapter-title {
        color: #e9a117;
        font-weight: bold;
        margin-bottom: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Responsive Title Elements
st.markdown(
    """
    <div style='text-align: center; padding-top: 10px; margin-bottom: 20px;'>
        <h1 style='background: linear-gradient(45deg, #4285f4, #9b51e0, #e9a117); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 2.2rem; font-weight: bold; margin: 0;'>
            🙏 STAY IN THE WORD
        </h1>
        <p style='color: #70707a; margin-top: 5px; font-size: 0.95rem; letter-spacing: 1px;'>A Biblical Guide</p>
    </div>
    """, 
    unsafe_allow_html=True
)

# =========================================================
# HELPER FUNCTION: FETCH FULL CHAPTER VIA API (KJV)
# =========================================================
def fetch_chapter_text(api_ref):
    """Fetches full chapter context dynamically using the Bible API layout"""
    try:
        parts = api_ref.rsplit(" ", 1)
        book = parts[0]
        chap_num = parts[1].split(":")[0]
        
        url = f"https://bible-api.com/{book}+{chap_num}?translation=kjv"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            verses_list = data.get("verses", [])
            
            formatted_text = ""
            for v in verses_list:
                formatted_text += f"<b>{v['verse']}</b> {v['text']}<br>"
            return formatted_text if formatted_text else "Chapter text not found."
    except Exception:
        pass
    return "Could not load context right now. Please check your internet connection."

# =========================================================
# REFERENCE DATABASE
# =========================================================
EMOTION_THEMES = {
    "sick, ill or hurting physically": {
        "keywords": ["sick", "ill", "pain", "disease", "healing", "hurt physically", "fever", "ailing"],
        "verses": [
            {"ref": "Psalm 103:3", "text": "Who forgiveth all thine iniquities; who healeth all thy diseases;"},
            {"ref": "Isaiah 53:5", "text": "But he was wounded for our transgressions... and with his stripes we are healed."},
            {"ref": "Jeremiah 17:14", "text": "Heal me, O Lord, and I shall be healed; save me, and I shall be saved..."},
            {"ref": "James 5:14", "text": "Is any sick among you? let him call for the elders of the church; and let them pray over him..."}
        ]
    },
    "scared or tense": {
        "keywords": ["scared", "afraid", "fear", "terrified", "nervous", "tense"],
        "verses": [
            {"ref": "Psalm 56:3", "text": "What time I am afraid, I will trust in thee."},
            {"ref": "2 Timothy 1:7", "text": "For God hath not given us the spirit of fear; but of power, and of love, and of a sound mind."},
            {"ref": "Isaiah 41:10", "text": "Fear thou not; for I am with thee: be not dismayed; for I am thy God..."},
            {"ref": "Psalm 27:1", "text": "The Lord is my light and my salvation; whom shall I fear?..."}
        ]
    },
    "anxious, worried or stressed": {
        "keywords": ["anxious", "worry", "worried", "stressed", "anxiety"],
        "verses": [
            {"ref": "Philippians 4:6", "text": "Be careful for nothing; but in every thing by prayer and supplication with thanksgiving..."},
            {"ref": "1 Peter 5:7", "text": "Casting all your care upon him; for he careth for you."},
            {"ref": "Matthew 6:25", "text": "Therefore I say unto you, Take no thought for your life, what ye shall eat, or what ye shall drink..."},
            {"ref": "John 14:27", "text": "Peace I leave with you, my peace I give unto you: not as the world giveth..."}
        ]
    },
    "sad, hurt or broken": {
        "keywords": ["sad", "depressed", "broken", "heartbroken", "crying", "mourn", "hurt"],
        "verses": [
            {"ref": "Psalm 34:18", "text": "The Lord is nigh unto them that are of a broken heart; and saveth such as be of a contrite spirit."},
            {"ref": "Psalm 147:3", "text": "He healeth the broken in heart, and bindeth up their wounds."},
            {"ref": "Revelation 21:4", "text": "And God shall wipe away all tears from their eyes; and there shall be no more death, neither sorrow..."},
            {"ref": "Matthew 5:4", "text": "Blessed are they that mourn: for they shall be comforted."}
        ]
    },
    "lonely or defeated": {
        "keywords": ["lonely", "alone", "forsaken", "defeated", "abandoned"],
        "verses": [
            {"ref": "Deuteronomy 31:6", "text": "Be strong and of a good courage, fear not... he will not fail thee, nor forsake thee."},
            {"ref": "Romans 8:37", "text": "Nay, in all these things we are more than conquerors through him that loved us."},
            {"ref": "Hebrews 13:5", "text": "...for he hath said, I will never leave thee, nor forsake thee."},
            {"ref": "Joshua 1:9", "text": "Have not I commanded thee? Be strong and of a good courage; be not afraid..."}
        ]
    },
    "angry or annoyed": {
        "keywords": ["angry", "mad", "furious", "bitter", "resentful", "annoyed", "frustrated"],
        "verses": [
            {"ref": "James 1:19", "text": "Wherefore, my beloved brethren, let every man be swift to hear, slow to speak, slow to wrath:"},
            {"ref": "Proverbs 15:1", "text": "A soft answer turneth away wrath: but grievous words stir up anger."},
            {"ref": "Ephesians 4:31", "text": "Let all bitterness, and wrath, and anger, and clamour, and evil speaking, be put away from you..."}
        ]
    },
    "tired or powerless": {
        "keywords": ["tired", "weary", "exhausted", "give up", "weak", "heavy", "powerless"],
        "verses": [
            {"ref": "Matthew 11:28", "text": "Come unto me, all ye that labour and are heavy laden, and I will give you rest."},
            {"ref": "Isaiah 40:29", "text": "He giveth power to the faint; and to them that have no might he increaseth strength."},
            {"ref": "Galatians 6:9", "text": "And let us not be weary in well doing: for in due season we shall reap..."}
        ]
    },
    "ashamed": {
        "keywords": ["ashamed", "guilty", "regret", "shame"],
        "verses": [
            {"ref": "Romans 8:1", "text": "There is therefore now no condemnation to them which are in Christ Jesus..."},
            {"ref": "1 John 1:9", "text": "If we confess our sins, he is faithful and just to forgive us our sins, and to cleanse us..."},
            {"ref": "Psalm 103:12", "text": "As far as the east is from the west, so far hath he removed our transgressions from us."}
        ]
    },
    "doubtful": {
        "keywords": ["doubtful", "doubting", "uncertain", "confused", "lost", "doubt"],
        "verses": [
            {"ref": "Proverbs 3:5", "text": "Trust in the Lord with all thine heart; and lean not unto thine own understanding."},
            {"ref": "James 1:5", "text": "If any of you lack wisdom, let him ask of God, that giveth to all men liberally..."},
            {"ref": "Isaiah 26:3", "text": "Thou wilt keep him in perfect peace, whose mind is stayed on thee: because he trusteth in thee."}
        ]
    },
    "happy, excited or hopeful": {
        "keywords": ["happy", "blessed", "good", "excited", "thankful", "joy", "glad", "hopeful", "hope"],
        "verses": [
            {"ref": "Jeremiah 29:11", "text": "For I know the thoughts that I think toward you... thoughts of peace, and not of evil..."},
            {"ref": "Romans 15:13", "text": "Now the God of hope fill you with all joy and peace in believing..."},
            {"ref": "Psalm 118:24", "text": "This is the day which the Lord hath made; we will rejoice and be glad in it."}
        ]
    }
}

# =========================================================
# SYSTEM PROCESSING LOGIC
# =========================================================
user_input = st.text_input("How are you feeling right now?", placeholder="e.g., tired, sick, worried...").lower().strip()

if user_input:
    matched_verses = []
    detected_emotion = ""

    for emotion, data in EMOTION_THEMES.items():
        if any(keyword in user_input for keyword in data["keywords"]):
            matched_verses = data["verses"]
            detected_emotion = emotion
            break

    if matched_verses:
        st.success(f"🙏 Scripture for when you feel **{detected_emotion}**:")
        
        for verse in matched_verses:
            with st.spinner("Loading chapter text..."):
                full_chapter_text = fetch_chapter_text(verse['ref'])
            
            st.markdown(
                f"""
                <details class="verse-card">
                    <summary>
                        <div class="verse-ref">Ref: {verse['ref']}</div>
                        <div class="verse-text">"{verse['text']}"</div>
                        <div class="click-hint">📱 Tap to read full chapter</div>
                    </summary>
                    <div class="chapter-box">
                        <div class="chapter-title">📖 {verse['ref'].rsplit(':', 1)[0]} (KJV)</div>
                        {full_chapter_text}
                    </div>
                </details>
                """,
                unsafe_allow_html=True
            )
    else:
        st.warning("Try typing another feeling word like 'sick', 'sad', 'stressed', or 'happy'.")
