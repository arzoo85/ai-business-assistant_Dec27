import streamlit as st
from ai_engine import ask_ai

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="GrowthPilot | AI Business Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. CUSTOM UI DESIGN
# ==================================================

st.markdown("""
<style>

/* Main application background */

.stApp {
    background-color: #0B1020;
    color: #F5F7FF;
}

/* Main content area */

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #10182B;
    border-right: 1px solid #25304A;
}

section[data-testid="stSidebar"] * {
    color: #F5F7FF;
}

/* Sidebar branding */

.brand {
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 5px;
}

.brand span {
    color: #9B8AFF;
}

.brand-subtitle {
    color: #A5AEC5;
    font-size: 11px;
    letter-spacing: 1px;
}

/* Section labels */

.section-label {
    color: #8490AB;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 28px;
    margin-bottom: 12px;
}

/* Buttons */

.stButton > button {
    width: 100%;
    min-height: 48px;
    border-radius: 12px;
    border: 1px solid #303C59;
    background-color: #151F35;
    color: white;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #263454;
    border-color: #8B7CFF;
    color: white;
}

/* Primary buttons */

.stButton > button[kind="primary"] {
    background-color: #6C5CE7;
    border: none;
    color: white;
}

/* Chat messages */

div[data-testid="stChatMessage"] {
    background-color: #151F35;
    border: 1px solid #293653;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

/* Chat input container */

div[data-testid="stBottom"] {
    background-color: #0B1020;
}

div[data-testid="stChatInput"] {
    background-color: #151F35;
    border: 1px solid #4B4C85;
    border-radius: 16px;
}

div[data-testid="stChatInput"] textarea {
    color: white;
}

/* Normal text inputs */

.stTextInput input,
.stTextArea textarea {
    background-color: #151F35;
    color: white;
    border: 1px solid #394664;
    border-radius: 10px;
}

/* Horizontal lines */

hr {
    border-color: #293653;
}

/* Footer */

.footer {
    color: #8490AB;
    text-align: center;
    font-size: 11px;
    padding: 25px 0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">Growth<span>Pilot</span> 🚀</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">'
        'YOUR AI BUSINESS GROWTH PARTNER'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    if st.button("＋  New Chat", key="new_chat"):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    if st.button("🗑️  Clear Conversation", key="clear_chat"):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()

    st.markdown(
        '<div class="section-label">CURRENT CONVERSATION</div>',
        unsafe_allow_html=True
    )

    message_count = len(st.session_state.messages)

    if message_count:
        st.caption(f"💬 {message_count} messages in this session")
    else:
        st.caption("No messages yet. Start a conversation!")

    st.divider()

    st.markdown(
        '<div class="section-label">ABOUT GROWTHPILOT</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Your intelligent AI partner for business "
        "strategy, marketing, sales and growth."
    )

    st.divider()

    st.caption("Powered by Python + Streamlit + OpenAI")


# ==================================================
# 5. MAIN HEADER
# ==================================================

st.markdown(
    """
    <div style="
        text-align:center;
        padding:25px 10px 10px 10px;
    ">
        <span style="
            background:#202B48;
            color:#B9B0FF;
            padding:8px 18px;
            border-radius:25px;
            font-size:12px;
            font-weight:700;
        ">
            ✦ YOUR INTELLIGENT BUSINESS PARTNER
        </span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    "<h1 style='text-align:center; color:white; "
    "font-size:38px; font-weight:800;'>"
    "🚀 What can we build today?</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#A5AEC5; "
    "font-size:15px;'>"
    "Your AI assistant for smarter decisions, "
    "better marketing and business growth."
    "</p>",
    unsafe_allow_html=True
)

st.write("")


# ==================================================
# 6. SUGGESTED PROMPTS
# ==================================================

if not st.session_state.messages:

    st.markdown("### ✨ Start with an idea")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "📈  Create a business growth strategy",
            key="growth_prompt"
        ):
            st.session_state.pending_prompt = (
                "Create a practical business growth strategy "
                "for a new company."
            )
            st.rerun()

        if st.button(
            "📱  Generate social media content",
            key="social_prompt"
        ):
            st.session_state.pending_prompt = (
                "Create a 7-day social media content calendar "
                "for my business."
            )
            st.rerun()

    with col2:

        if st.button(
            "🎯  Build a marketing campaign",
            key="marketing_prompt"
        ):
            st.session_state.pending_prompt = (
                "Design a marketing campaign to attract "
                "new customers."
            )
            st.rerun()

        if st.button(
            "💡  Discover business opportunities",
            key="ideas_prompt"
        ):
            st.session_state.pending_prompt = (
                "Suggest five innovative business opportunities."
            )
            st.rerun()


# ==================================================
# 7. DISPLAY CHAT HISTORY
# ==================================================

for message in st.session_state.messages:

    avatar = "🧑" if message["role"] == "user" else "🚀"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])


# ==================================================
# 8. CHAT INPUT
# ==================================================

question = st.chat_input(
    "Ask anything about your business..."
)

# Handle suggested prompts

if st.session_state.pending_prompt:
    question = st.session_state.pending_prompt
    st.session_state.pending_prompt = None


# ==================================================
# 9. PROCESS USER MESSAGE
# ==================================================

if question:

    # Save user message

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user", avatar="🧑"):
        st.markdown(question)

    # Generate AI response

    with st.chat_message("assistant", avatar="🚀"):

        with st.spinner("GrowthPilot is thinking..."):

            try:

                answer = ask_ai(st.session_state.messages)

                if not answer:
                    answer = (
                        "I couldn't generate a response. "
                        "Please try again."
                    )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(
                    "Something went wrong while generating "
                    "your response. Please try again."
                )

                st.caption(f"Technical details: {error}")

                # Remove unanswered user message
                st.session_state.messages.pop()


# ==================================================
# 10. FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        BUILT WITH PYTHON • STREAMLIT • OPENAI
        <br><br>
        AI can make mistakes. Review important business decisions.
    </div>
    """,
    unsafe_allow_html=True
)
