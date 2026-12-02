
import streamlit as st

st.set_page_config(
    page_title="Hey Beautiful 💗",
    page_icon="💘",
    layout="centered"
)

# SESSION STATE
if "opened" not in st.session_state:
    st.session_state.opened = False

if "letter" not in st.session_state:
    st.session_state.letter = False

# DESIGN
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at top left, #70264f, transparent 45%),
        radial-gradient(circle at bottom right, #44245f, transparent 45%),
        linear-gradient(135deg, #160d20, #25132d);
    color: white;
}

header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 750px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p {
    color: #fff0f6 !important;
}

.hero, .message {
    text-align: center;
    padding: 28px 22px;
    border: 1px solid rgba(255,182,213,0.25);
    border-radius: 25px;
    background: rgba(255,255,255,0.07);
    box-shadow: 0 10px 40px rgba(0,0,0,0.2);
    margin-bottom: 22px;
}

.hero h1 {
    font-size: 43px;
    color: #ffb6d5 !important;
}

.message h2 {
    color: #ffb6d5 !important;
}

.message p {
    line-height: 1.9;
    font-size: 16px;
}

.flower {
    text-align: center;
    font-size: 30px;
    letter-spacing: 8px;
    padding-bottom: 15px;
}

.stButton button {
    background: linear-gradient(90deg, #e85d9e, #b56bd8);
    color: white;
    border: none;
    border-radius: 30px;
    padding: 13px 25px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s;
}

.stButton button:hover {
    background: linear-gradient(90deg, #f27ab3, #c58ae8);
    color: white;
    border: none;
    transform: scale(1.03);
}

.footer {
    text-align: center;
    color: #d9b8cd;
    margin-top: 35px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# DECORATION
st.markdown(
    "<div class='flower'>🌷 ✨ 🦋 ✨ 🌸</div>",
    unsafe_allow_html=True
)

# INTRO
st.markdown("""
<div class="hero">
    <p>A VERY IMPORTANT ANNOUNCEMENT 🚨</p>
    <h1>Hey, Beautiful! 💗</h1>
    <p>Happy Beautiful Girl's Day 🌸</p>
    <p>
        Warning: This website contains dangerous levels
        of cuteness and flirting
        .so dont take it seriously just for fun . 😎
    </p>
</div>
""", unsafe_allow_html=True)

# OPENING SCREEN
if not st.session_state.opened:

    st.markdown("""
    <div class="message">
        <h2>Before you enter... 😂</h2>
        <p>
            Keep your smile ready.<br>
            Blushing is completely normal here. 🤭
        </p>
        <p>
            "Your VIP pass is ready,"
           click the button below to open your surprise 💌
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open your surprise 💌"):
        st.session_state.opened = True
        st.rerun()

# MAIN WEBSITE
if st.session_state.opened:

    st.balloons()

    # BEAUTY REPORT
    st.markdown("""
    <div class="message">
        <h2>Official Beauty Report 📋</h2>
        <p>Smile: 1000/10 😍</p>
        <p>Style: gorgeous ✨</p>
        <p>Cutest human: Confirmed 💗</p>
        <p>Sweetness level: Unbelievable ✨</p>
        <h2>Final result: Absolutely unforgettable! 🌷</h2>
    </div>
    """, unsafe_allow_html=True)

    # FUNNY SECTION
    st.markdown("""
    <div class="message">
        <h2>One Serious Complaint 😂</h2>
        
        
            "I would like to file a complaint...
                because of your cuteness! 🤭"
        
    """, unsafe_allow_html=True)

    # NEW FLIRTY LINES
    st.markdown("""
    <div class="message">
        <h2>🫣 The Flirting Zone 🫣</h2>

        
            Can I tell you something?
            You have no idea how many times I've opened
            my phone hoping to see your message. 📱🤭
        

        
            If I said you looked beautiful today,
            would you believe me?
            Because tomorrow I'll probably say it again. 😌
        

        
            I don't usually lose arguments,
            but I think your smile could win one
            without even trying. 🤦‍♂️💕
        

        
    """, unsafe_allow_html=True)

    # SWEET MESSAGE
    st.markdown("""
    <div class="message">
        <h2>Something From My Heart ❤️</h2>
        <p>
            Beyond all the jokes and flirting,
            I genuinely hope life gives you
            countless reasons to smile.
        </p>
        <p>
            Never doubt your worth.
            You're special just by being yourself.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # SECRET CONFESSION
    if not st.session_state.letter:

        if st.button("Okay... one last secret 🤫"):
            st.session_state.letter = True
            st.rerun()

    if st.session_state.letter:

        st.markdown("""
        <div class="message">
            <h2>   A Tiny Confession 🤫❤️</h2>

            
                Okay, here's the thing...
               
                Your messages make me smile,
                your presence makes my day better,
                and sometimes I catch myself thinking about you
            
                Maybe I'm flirting a little too much...
                but honestly, srry for it...
            
                No pressure. Just a little honesty
                hidden inside this silly website. 🌷
         
        """, unsafe_allow_html=True)

# FOOTER
st.markdown("""
<div class="footer">
    Made with a little madness, lots of smiles
    and someone special in mind. 💗
</div>
""", unsafe_allow_html=True)
