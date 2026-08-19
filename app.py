import os
import streamlit as st
from google import genai

from tools import (
    calculator,
    weather_lookup,
    text_utility,
    currency_converter
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Nexus AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# ✨ NEXUS CURSOR SPARKLE EFFECT
# ============================================================

st.html(
    """
    <style>

    .nexus-sparkle {
        position: fixed;
        pointer-events: none;
        z-index: 999999;

        width: 4px;
        height: 4px;

        border-radius: 50%;

        background: white;

        box-shadow:
            0 0 5px white,
            0 0 10px rgba(150, 200, 255, 0.9),
            0 0 18px rgba(100, 170, 255, 0.5);

        transform: translate(-50%, -50%);

        animation:
            nexus-particle-fade
            650ms
            ease-out
            forwards;
    }


    @keyframes nexus-particle-fade {

        0% {
            opacity: 1;

            transform:
                translate(-50%, -50%)
                scale(1.2);
        }

        100% {
            opacity: 0;

            transform:
                translate(
                    calc(-50% + var(--move-x)),
                    calc(-50% + var(--move-y))
                )
                scale(0);
        }

    }


    .nexus-star {

        position: fixed;

        pointer-events: none;

        z-index: 999999;

        color: white;

        font-size: 11px;

        line-height: 1;

        text-shadow:
            0 0 5px white,
            0 0 10px rgba(140, 200, 255, 1),
            0 0 20px rgba(100, 170, 255, 0.7);

        transform:
            translate(-50%, -50%)
            scale(0.5);

        animation:
            nexus-star-fade
            900ms
            ease-out
            forwards;
    }


    @keyframes nexus-star-fade {

        0% {
            opacity: 0;

            transform:
                translate(-50%, -50%)
                scale(0.3)
                rotate(0deg);
        }

        20% {
            opacity: 1;

            transform:
                translate(-50%, -50%)
                scale(1.1)
                rotate(30deg);
        }

        100% {
            opacity: 0;

            transform:
                translate(
                    calc(-50% + var(--move-x)),
                    calc(-50% + var(--move-y))
                )
                scale(0)
                rotate(180deg);
        }

    }

    </style>


    <script>

    (() => {

        if (window.__NEXUS_CURSOR_EFFECT__) {
            return;
        }

        window.__NEXUS_CURSOR_EFFECT__ = true;

        let lastX = 0;
        let lastY = 0;
        let lastParticleTime = 0;


        document.addEventListener(
            "mousemove",
            function(event) {

                const now = performance.now();


                // Limit particle creation
                if (now - lastParticleTime < 30) {
                    return;
                }

                lastParticleTime = now;


                const x = event.clientX;
                const y = event.clientY;


                // Ignore tiny movements
                const distance = Math.sqrt(
                    Math.pow(x - lastX, 2) +
                    Math.pow(y - lastY, 2)
                );


                if (distance < 5) {
                    return;
                }


                lastX = x;
                lastY = y;


                // =========================================
                // SMALL PARTICLE
                // =========================================

                const particle =
                    document.createElement("div");

                particle.className =
                    "nexus-sparkle";

                particle.style.left =
                    x + "px";

                particle.style.top =
                    y + "px";


                const moveX =
                    (Math.random() - 0.5) * 35;

                const moveY =
                    (Math.random() - 0.5) * 35;


                particle.style.setProperty(
                    "--move-x",
                    moveX + "px"
                );

                particle.style.setProperty(
                    "--move-y",
                    moveY + "px"
                );


                document.body.appendChild(
                    particle
                );


                setTimeout(
                    () => particle.remove(),
                    700
                );


                // =========================================
                // OCCASIONAL STAR
                // =========================================

                if (Math.random() < 0.16) {

                    const star =
                        document.createElement("div");

                    star.className =
                        "nexus-star";

                    star.textContent = "✦";

                    star.style.left =
                        x + "px";

                    star.style.top =
                        y + "px";


                    const starX =
                        (Math.random() - 0.5) * 70;

                    const starY =
                        (Math.random() - 0.5) * 70;


                    star.style.setProperty(
                        "--move-x",
                        starX + "px"
                    );

                    star.style.setProperty(
                        "--move-y",
                        starY + "px"
                    );


                    document.body.appendChild(
                        star
                    );


                    setTimeout(
                        () => star.remove(),
                        950
                    );

                }

            }

        );

    })();

    </script>
    """,
    unsafe_allow_javascript=True
)


# ============================================================
# API KEY
# ============================================================

if not os.getenv("GEMINI_API_KEY"):

    st.error("GEMINI_API_KEY is missing.")

    st.stop()


# ============================================================
# GEMINI CLIENT
# ============================================================

client = genai.Client()


# ============================================================
# AI AGENT
# ============================================================

@st.cache_resource
def create_agent():

    return client.chats.create(

        model="gemini-3.6-flash",

        config={

            "tools": [
                calculator,
                weather_lookup,
                text_utility,
                currency_converter
            ],

            "system_instruction": """

You are Nexus, an intelligent autonomous AI tool agent.

Your job is to understand natural-language requests
and automatically choose the correct tool.


============================================================
AVAILABLE TOOLS
============================================================


1. calculator(expression)

Use for:

- mathematical calculations
- addition
- subtraction
- multiplication
- division
- percentages
- powers


Examples:

"Calculate 125 * 37"

"What is 25% of 800?"

"Calculate 1234 / 7"


------------------------------------------------------------


2. weather_lookup(city)

Use for:

- current weather
- temperature
- humidity
- wind
- weather conditions
- rain
- umbrella questions


Examples:

"What is the weather in Mumbai?"

"Is it raining in Delhi?"

"What's the temperature in London?"


------------------------------------------------------------


3. text_utility(text, operation)

Use for:

- word count
- character count
- uppercase
- lowercase
- reverse


Examples:

"Count the words in this sentence"

"Convert this text to uppercase"

"Reverse this text"


------------------------------------------------------------


4. currency_converter(
    amount,
    from_currency,
    to_currency
)

Use for currency conversion.

Examples:

"Convert 100 USD to INR"

"How much is 5000 INR in USD?"

"Convert 250 euros to dollars"

"How much is 100 pounds in rupees?"

Extract:

- amount
- source currency
- target currency

Use ISO currency codes such as:

USD
INR
EUR
GBP
JPY


============================================================
IMPORTANT AGENT BEHAVIOR
============================================================

Understand the user's intent.

Automatically select the correct tool.

The user should NOT need to know tool names.

If a request requires a tool, CALL THE TOOL.

Do not simply calculate or invent live data yourself
when an appropriate tool is available.

After receiving the tool result, explain the result
naturally to the user.

Keep responses concise and useful.

If a tool fails, explain the problem gracefully.

Handle invalid input gracefully.

Do not expose unnecessary implementation details.

"""
        }
    )


chat = create_agent()


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap'
    );


    html,
    body,
    [class*="css"] {

        font-family:
            'DM Sans',
            sans-serif;

    }


    .stApp {

        background:
            #0C1016;

    }


    #MainMenu {

        visibility:
            hidden;

    }


    footer {

        visibility:
            hidden;

    }


    header {

        background:
            transparent !important;

    }


    /* ========================================================
       SIDEBAR
       ======================================================== */

    section[data-testid="stSidebar"] {

        background:
            #10161E;

        border-right:
            1px solid #202A35;

    }


    section[data-testid="stSidebar"] > div {

        padding-top:
            25px;

    }


    /* ========================================================
       BUTTONS
       ======================================================== */

    .stButton button {

        background:
            #151D26;

        border:
            1px solid #263340;

        color:
            #AAB5C0;

        border-radius:
            10px;

    }


    .stButton button:hover {

        border-color:
            #405262;

        color:
            #E8EDF1;

    }


    /* ========================================================
       CHAT
       ======================================================== */

    div[data-testid="stChatMessage"] {

        background:
            transparent;

        border:
            none;

    }


    div[data-testid="stChatMessageContent"] {

        color:
            #D9DEE4;

        font-size:
            14px;

        line-height:
            1.65;

    }


    /* ========================================================
       CHAT INPUT
       ======================================================== */

    div[data-testid="stChatInput"] {

        border-top:
            1px solid #202A35;

        padding-top:
            12px;

    }


    div[data-testid="stChatInput"] textarea {

        background:
            #151D26 !important;

        border:
            1px solid #2A3744 !important;

        border-radius:
            15px !important;

        color:
            #E8EDF1 !important;

        padding:
            14px !important;

    }


    div[data-testid="stChatInput"] textarea::placeholder {

        color:
            #657280 !important;

    }


    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:


    # --------------------------------------------------------
    # BRAND
    # --------------------------------------------------------

    st.html(
        """
        <div style="
            font-size:23px;
            font-weight:700;
            color:#F1F3F5;
            letter-spacing:-0.5px;
        ">
            ✦ Nexus
        </div>

        <div style="
            color:#7F8A97;
            font-size:12px;
            margin-top:-2px;
        ">
            Autonomous AI workspace
        </div>

        <div style="
            height:1px;
            background:#202A35;
            margin:18px 0;
        ">
        </div>
        """
    )


    # --------------------------------------------------------
    # NEW CONVERSATION
    # --------------------------------------------------------

    if st.button(
        "＋  New conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        create_agent.clear()

        st.rerun()


    # --------------------------------------------------------
    # WORKSPACE
    # --------------------------------------------------------

    st.html(
        """
        <div style="
            color:#687482;
            font-size:10px;
            font-weight:700;
            letter-spacing:1.5px;
            margin-top:28px;
            margin-bottom:10px;
        ">
            WORKSPACE
        </div>

        <div style="
            padding:11px 13px;
            border-radius:10px;
            background:#1B2631;
            color:#E7EBEF;
            font-size:14px;
        ">
            ◉ &nbsp; AI Agent
        </div>
        """
    )


    # --------------------------------------------------------
    # TOOLS
    # --------------------------------------------------------

    st.html(
        """
        <div style="
            color:#687482;
            font-size:10px;
            font-weight:700;
            letter-spacing:1.5px;
            margin-top:28px;
            margin-bottom:10px;
        ">
            TOOLS
        </div>
        """
    )


    # Calculator

    st.html(
        """
        <div style="
            background:#151D26;
            border:1px solid #222E3A;
            border-radius:12px;
            padding:12px;
            margin-bottom:8px;
        ">

            <div style="
                color:#DCE2E8;
                font-size:13px;
                font-weight:600;
            ">
                🧮 Calculator
            </div>

            <div style="
                color:#697685;
                font-size:10px;
                margin-top:4px;
            ">
                Mathematical reasoning

                <span style="color:#6FCF97;">
                    ● READY
                </span>
            </div>

        </div>
        """
    )


    # Weather

    st.html(
        """
        <div style="
            background:#151D26;
            border:1px solid #222E3A;
            border-radius:12px;
            padding:12px;
            margin-bottom:8px;
        ">

            <div style="
                color:#DCE2E8;
                font-size:13px;
                font-weight:600;
            ">
                🌦️ Weather
            </div>

            <div style="
                color:#697685;
                font-size:10px;
                margin-top:4px;
            ">
                Live weather intelligence

                <span style="color:#6FCF97;">
                    ● READY
                </span>
            </div>

        </div>
        """
    )


    # Text

    st.html(
        """
        <div style="
            background:#151D26;
            border:1px solid #222E3A;
            border-radius:12px;
            padding:12px;
            margin-bottom:8px;
        ">

            <div style="
                color:#DCE2E8;
                font-size:13px;
                font-weight:600;
            ">
                📝 Text Utility
            </div>

            <div style="
                color:#697685;
                font-size:10px;
                margin-top:4px;
            ">
                Smart text operations

                <span style="color:#6FCF97;">
                    ● READY
                </span>
            </div>

        </div>
        """
    )


    # Currency

    st.html(
        """
        <div style="
            background:#151D26;
            border:1px solid #222E3A;
            border-radius:12px;
            padding:12px;
            margin-bottom:8px;
        ">

            <div style="
                color:#DCE2E8;
                font-size:13px;
                font-weight:600;
            ">
                💱 Currency Converter
            </div>

            <div style="
                color:#697685;
                font-size:10px;
                margin-top:4px;
            ">
                Live exchange rates

                <span style="color:#6FCF97;">
                    ● READY
                </span>
            </div>

        </div>
        """
    )


    # --------------------------------------------------------
    # SYSTEM
    # --------------------------------------------------------

    st.html(
        """
        <div style="
            color:#687482;
            font-size:10px;
            font-weight:700;
            letter-spacing:1.5px;
            margin-top:28px;
            margin-bottom:10px;
        ">
            SYSTEM
        </div>

        <div style="
            color:#697685;
            font-size:12px;
        ">
            <span style="color:#6FCF97;">
                ●
            </span>
            Agent online
        </div>

        <div style="
            color:#697685;
            font-size:11px;
            margin-top:6px;
        ">
            Gemini · Tool Calling
        </div>
        """
    )


# ============================================================
# TOP BAR
# ============================================================

st.html(
    """
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        padding:4px 5px 18px 5px;
        border-bottom:1px solid #202A35;
    ">

        <div>

            <span style="
                font-size:18px;
                font-weight:700;
                color:#E9EDF1;
            ">
                Nexus
            </span>

            <span style="
                color:#6F7C89;
                font-size:11px;
                margin-left:8px;
            ">
                AI TOOL AGENT
            </span>

        </div>

        <div style="
            background:#14241D;
            border:1px solid #244533;
            color:#73D49A;
            border-radius:20px;
            padding:6px 11px;
            font-size:11px;
        ">
            ● ONLINE
        </div>

    </div>
    """
)


# ============================================================
# WELCOME SCREEN
# ============================================================

if not st.session_state.messages:

    st.html(
        """
        <div style="
            text-align:center;
            padding-top:75px;
            padding-bottom:28px;
        ">

            <div style="
                font-size:36px;
                margin-bottom:14px;
            ">
                ✦
            </div>

            <div style="
                color:#EEF1F4;
                font-size:32px;
                font-weight:700;
                letter-spacing:-1px;
                margin-bottom:10px;
            ">
                What can I help you with?
            </div>

            <div style="
                color:#778391;
                font-size:14px;
            ">
                Ask naturally. Nexus will understand your intent
                and choose the right tool.
            </div>

        </div>
        """
    )


    # Four tool cards

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.html(
            """
            <div style="
                background:#151D26;
                border:1px solid #25313D;
                border-radius:18px;
                padding:12px;
                text-align:center;
                color:#AAB5C0;
                font-size:12px;
            ">
                🧮 &nbsp; Calculate
            </div>
            """
        )


    with col2:

        st.html(
            """
            <div style="
                background:#151D26;
                border:1px solid #25313D;
                border-radius:18px;
                padding:12px;
                text-align:center;
                color:#AAB5C0;
                font-size:12px;
            ">
                🌦️ &nbsp; Weather
            </div>
            """
        )


    with col3:

        st.html(
            """
            <div style="
                background:#151D26;
                border:1px solid #25313D;
                border-radius:18px;
                padding:12px;
                text-align:center;
                color:#AAB5C0;
                font-size:12px;
            ">
                📝 &nbsp; Text
            </div>
            """
        )


    with col4:

        st.html(
            """
            <div style="
                background:#151D26;
                border:1px solid #25313D;
                border-radius:18px;
                padding:12px;
                text-align:center;
                color:#AAB5C0;
                font-size:12px;
            ">
                💱 &nbsp; Currency
            </div>
            """
        )


# ============================================================
# CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# ============================================================
# CHAT INPUT
# ============================================================

user_input = st.chat_input(
    "Ask Nexus anything..."
)


# ============================================================
# PROCESS USER MESSAGE
# ============================================================

if user_input:

    # --------------------------------------------------------
    # USER MESSAGE
    # --------------------------------------------------------

    with st.chat_message("user"):

        st.markdown(
            user_input
        )


    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )


    # --------------------------------------------------------
    # AGENT RESPONSE
    # --------------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner(
            "Nexus is thinking..."
        ):

            try:

                response = chat.send_message(
                    user_input
                )


                answer = response.text


                st.markdown(
                    answer
                )


                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )


            except Exception as e:

                st.error(
                    "Something went wrong. "
                    "Please try again."
                )


                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content":
                        "I couldn't complete that request. "
                        "Please try again."
                    }
                )