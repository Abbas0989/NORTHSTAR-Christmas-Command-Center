import json
import random
from pathlib import Path
import streamlit as st
from datetime import datetime, date

# ==========================================
# NORTHSTAR - CHRISTMAS COMMAND CENTER
# ==========================================

# PAGE CONFIGURATION
st.set_page_config(
    page_title="NORTHSTAR | Christmas Command Center",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CHRISTMAS COUNTDOWN
# ==========================================

today = date.today()
christmas = date(today.year, 12, 25)

if today > christmas:
    christmas = date(today.year + 1, 12, 25)

now = datetime.now()
target = datetime.combine(christmas, datetime.min.time())
time_remaining = target - now

days = time_remaining.days
hours = time_remaining.seconds // 3600
minutes = (time_remaining.seconds % 3600) // 60
seconds = time_remaining.seconds % 60


# ==========================================
# PREMIUM CHRISTMAS DESIGN
# ==========================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(
            circle at top right,
            #254737 0%,
            transparent 35%
        ),
        linear-gradient(
            135deg,
            #0b1511,
            #14251c,
            #0b1511
        );

    color: #f5f0df;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #14291f,
        #0b1711
    );

    border-right: 1px solid #b99b5133;
}

/* SIDEBAR TEXT */

[data-testid="stSidebar"] h1 {
    color: #e8ca79;
    letter-spacing: 3px;
}

/* MAIN TITLE */

.main-title {
    font-size: 55px;
    font-weight: 900;
    color: #e8ca79;
    letter-spacing: 5px;

    text-shadow:
        0px 0px 25px #e8ca7933;
}

/* SUBTITLE */

.subtitle {
    color: #a9c0af;
    font-size: 18px;
    letter-spacing: 2px;
}

/* HEADINGS */

h1, h2, h3 {
    color: #f1d993 !important;
}

/* COUNTDOWN CARD */

.countdown-card {
    background: linear-gradient(
        135deg,
        #193e2c,
        #24583d,
        #173526
    );

    padding: 40px 25px;
    border-radius: 22px;

    border: 1px solid #d6b75e;

    box-shadow:
        0 10px 35px #00000055,
        inset 0 0 30px #ffffff08;

    text-align: center;
}

/* COUNTDOWN NUMBERS */

.countdown-number {
    font-size: 55px;
    font-weight: 900;
    color: #f2d78c;

    text-shadow:
        0 0 20px #e8ca7955;
}

/* COUNTDOWN LABELS */

.countdown-label {
    font-size: 13px;
    color: #d0dfd1;
    text-transform: uppercase;
    letter-spacing: 3px;
}

/* STATISTICS CARDS */

.stat-card {
    background: linear-gradient(
        145deg,
        #203c2d,
        #14291f
    );

    padding: 28px 18px;
    border-radius: 18px;

    border: 1px solid #42644d;

    box-shadow:
        0 8px 25px #00000044;

    text-align: center;

    transition: all 0.3s ease;
}

.stat-card:hover {
    transform: translateY(-5px);
    border-color: #e8ca79;

    box-shadow:
        0 12px 30px #00000066;
}

/* STATISTICS NUMBERS */

.stat-number {
    font-size: 34px;
    color: #e8ca79;
    font-weight: 900;
}

/* STATISTICS LABELS */

.stat-label {
    color: #b5c9b8;
    font-size: 14px;
    letter-spacing: 1px;
}

/* DIVIDERS */

hr {
    border-color: #d6b75e44 !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        135deg,
        #a52d35,
        #742027
    );

    color: white;
    border: 1px solid #d6b75e;

    border-radius: 10px;
    transition: 0.3s ease;
}

.stButton > button:hover {
    background: #bd3942;
    border-color: #f2d78c;
}

/* INFO BOXES */

[data-testid="stAlert"] {
    background-color: #203c2d;
    border: 1px solid #b99b5166;
    border-radius: 12px;
}

/* FOOTER */

footer {
    visibility: hidden;
}
/* COUNTDOWN GRID */

.countdown-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 18px;
    margin-top: 30px;
}

.time-unit {
    background: linear-gradient(
        145deg,
        #28563d,
        #173626
    );

    border: 1px solid #d6b75e88;
    border-radius: 18px;
    padding: 25px 10px;

    box-shadow: 0 8px 25px #00000044;

    transition: transform 0.3s ease;
    text-align: center;
}

.time-unit:hover {
    transform: translateY(-5px);
    border-color: #f2d78c;
}

.time-value {
    font-size: 48px;
    font-weight: 900;
    color: #f2d78c;
    text-shadow: 0 0 15px #e8ca7955;
}

.time-label {
    font-size: 12px;
    color: #c5d5c8;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 8px;
}

/* CHRISTMAS PROGRESS */

.progress-track {
    height: 12px;
    background: #0b1911;
    border-radius: 20px;
    overflow: hidden;
    border: 1px solid #d6b75e55;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(
        90deg,
        #a52d35,
        #e8ca79
    );
    border-radius: 20px;
    transition: width 0.8s ease;
}

@media (max-width: 650px) {
    .countdown-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .time-value {
        font-size: 36px;
    }
}
/* =================================
   NORTHSTAR - ANIMATED SNOWFALL
================================= */

@keyframes snowfall {
    0% {
        transform: translateY(-100px);
    }

    100% {
        transform: translateY(100vh);
    }
}

@keyframes snowfall-drift {
    0% {
        transform: translate(0, -100px);
    }

    50% {
        transform: translate(35px, 50vh);
    }

    100% {
        transform: translate(-20px, 100vh);
    }
}

/* SMALL DISTANT SNOW */

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;

    pointer-events: none;
    z-index: 999;

    background-image:
        radial-gradient(2px 2px at 20px 30px, white 50%, transparent),
        radial-gradient(2px 2px at 100px 150px, white 50%, transparent),
        radial-gradient(2px 2px at 180px 80px, white 50%, transparent),
        radial-gradient(2px 2px at 250px 200px, white 50%, transparent),
        radial-gradient(2px 2px at 300px 40px, white 50%, transparent);

    background-size: 350px 250px;

    opacity: 0.45;

    animation: snowfall 12s linear infinite;
}

/* LARGER FOREGROUND SNOW */

.stApp::after {
    content: "";
    position: fixed;
    inset: 0;

    pointer-events: none;
    z-index: 999;

    background-image:
        radial-gradient(4px 4px at 50px 50px, white 50%, transparent),
        radial-gradient(3px 3px at 150px 120px, white 50%, transparent),
        radial-gradient(4px 4px at 250px 180px, white 50%, transparent);

    background-size: 300px 250px;

    opacity: 0.35;

    animation: snowfall-drift 18s linear infinite;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
def navigate_to(page_name):
    st.session_state.navigation = page_name
st.sidebar.markdown("# 🎄 NORTHSTAR")
st.sidebar.caption("CHRISTMAS COMMAND CENTER")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "🎁 Santa's Workshop",
        "🎅 Secret Santa",
        "🚚 Deliveries",
        "📝 Wishlist",
        "🎄 Christmas Trivia"
    ],
    key="navigation"
)

st.sidebar.divider()

st.sidebar.markdown("### 🎅 Santa's Status")
st.sidebar.success("Workshop Operational")

st.sidebar.caption("NORTHSTAR v1.0.0")
# ==========================================
# GIFT STORAGE
# ==========================================

# ==========================================
# GIFT STORAGE
# ==========================================

GIFT_FILE = Path("gifts.json")

if "gifts" not in st.session_state:

    if GIFT_FILE.exists():
        try:
            st.session_state.gifts = json.loads(
                GIFT_FILE.read_text(encoding="utf-8")
            )
        except (json.JSONDecodeError, OSError):            st.session_state.gifts = []

    else:
        st.session_state.gifts = []
        # ==========================================
# NORTHSTAR DATA READER
# ==========================================

def read_json_file(filename, default):

    file_path = Path(filename)

    if file_path.exists():

        try:
            return json.loads(
                file_path.read_text(encoding="utf-8")
            )

        except (json.JSONDecodeError, OSError):
            return default

    return default
# ==========================================
# LIVE CHRISTMAS COUNTDOWN
# ==========================================

@st.fragment(run_every="1s")
def live_countdown():

    today = date.today()
    christmas = date(today.year, 12, 25)

    if today > christmas:
        christmas = date(today.year + 1, 12, 25)

    now = datetime.now()
    target = datetime.combine(
        christmas,
        datetime.min.time()
    )

    time_remaining = target - now

    days = time_remaining.days
    hours = time_remaining.seconds // 3600
    minutes = (time_remaining.seconds % 3600) // 60
    seconds = time_remaining.seconds % 60

    # CHRISTMAS PROGRESS

    season_start = datetime(
        christmas.year, 12, 1
    )

    total_duration = (
        target - season_start
    ).total_seconds()

    elapsed = (
        now - season_start
    ).total_seconds()

    progress = max(
        0,
        min(100, (elapsed / total_duration) * 100)
    )

    # COUNTDOWN DISPLAY

    if time_remaining.total_seconds() > 0:

        st.html(f"""
        <div class="countdown-card">

            <div style="
                font-size: 24px;
                color: #f2d78c;
                font-weight: bold;
            ">
                🎄 Christmas {christmas.year}
            </div>

            <div style="
                color: #c5d5c8;
                margin-top: 8px;
            ">
                The magic is getting closer...
            </div>

            <div class="countdown-grid">

                <div class="time-unit">
                    <div class="time-value">{days:02}</div>
                    <div class="time-label">Days</div>
                </div>

                <div class="time-unit">
                    <div class="time-value">{hours:02}</div>
                    <div class="time-label">Hours</div>
                </div>

                <div class="time-unit">
                    <div class="time-value">{minutes:02}</div>
                    <div class="time-label">Minutes</div>
                </div>

                <div class="time-unit">
                    <div class="time-value">{seconds:02}</div>
                    <div class="time-label">Seconds</div>
                </div>

            </div>

            <div style="
                margin-top: 35px;
                text-align: left;
            ">

                <div style="
                    display: flex;
                    justify-content: space-between;
                    margin-bottom: 10px;
                    color: #f2d78c;
                    font-size: 14px;
                ">
                    <span>🎅 Christmas Progress</span>
                    <span>{progress:.1f}%</span>
                </div>

                <div class="progress-track">
                    <div class="progress-fill"
                         style="width: {progress}%;">
                    </div>
                </div>

            </div>

        </div>
        """)

    else:
        st.balloons()
        st.success("Merry Christmas! 🎄")
# ==========================================
# NORTHSTAR LIVE DIGITAL CLOCK
# ==========================================

@st.fragment(run_every="1s")
def live_clock():

    now = datetime.now()

    current_time = now.strftime("%I:%M:%S")
    period = now.strftime("%p")
    current_date = now.strftime("%A, %d %B %Y")

    st.html(f"""
    <div style="
        background: linear-gradient(
            135deg, #193e2c, #24583d
        );
        border: 1px solid #d6b75e;
        border-radius: 16px;
        padding: 22px;
        margin: 15px 0;
        text-align: center;
        box-shadow: 0 8px 25px #00000044;
    ">

        <div style="
            color: #c5d5c8;
            font-size: 13px;
            letter-spacing: 4px;
        ">
            NORTHSTAR LOCAL TIME
        </div>

        <div style="
            color: #f2d78c;
            font-size: 48px;
            font-weight: 900;
            margin: 10px;
        ">
            {current_time}
            <span style="font-size: 20px;">
                {period}
            </span>
        </div>

        <div style="
            color: #d0dfd1;
            font-size: 15px;
        ">
            📅 {current_date}
        </div>

    </div>
    """)        

# ==========================================
# SANTA'S WORKSHOP
# ==========================================

if page == "🎁 Santa's Workshop":

    st.title("🎁 Santa's Workshop")
    st.write("Manage your Christmas gifts in one place!")

    st.divider()

    st.markdown("### 🎁 Add a New Gift")

    
    with st.form("gift_form"):

        recipient = st.text_input("Recipient Name")

        gift_name = st.text_input("Gift Name")

        gift_price = st.number_input(
            "Gift Price (₹)",
            min_value=0.0,
            step=50.0
        )

        notes = st.text_area("Additional Notes")

        submitted = st.form_submit_button("Add Gift 🎁")

        if submitted:

            if recipient and gift_name:

                gift = {
                    "recipient": recipient,
                    "name": gift_name,
                    "price": gift_price,
                    "notes": notes,
                    "purchased": False
                }

                st.session_state.gifts.append(gift)
                GIFT_FILE.write_text(
    json.dumps(st.session_state.gifts, indent=4),
    encoding="utf-8"
)
                st.success(
                    f"Gift for {recipient} added successfully! 🎁"
                )

            else:

                st.warning(
                    "Please enter both recipient and gift name."
                )

    st.divider()

    st.markdown("## 🎁 Your Gift Registry")

    if st.session_state.gifts:

        for index, gift in enumerate(st.session_state.gifts):

            with st.expander(
                f"🎁 {gift['name']} — For {gift['recipient']}"
            ):

                st.write(f"**Recipient:** {gift['recipient']}")
                st.write(f"**Gift:** {gift['name']}")
                st.write(f"**Price:** ₹{gift['price']:.2f}")
                st.write(f"**Notes:** {gift['notes']}")

               
                gift["purchased"] = st.checkbox(
                    "Mark as Purchased",
                    value=gift["purchased"],
                    key=f"purchased_{index}"
                )
                GIFT_FILE.write_text(
                    json.dumps(st.session_state.gifts, indent=4),
                    encoding="utf-8"
                )

                if gift["purchased"]:
                    st.success("Purchased ✅")
                else:
                    st.warning("Pending ⏳")
                if st.button("🗑️ Delete Gift", key=f"delete_{index}"):

                    st.session_state.gifts.pop(index)

                    GIFT_FILE.write_text(
                        json.dumps(st.session_state.gifts, indent=4),
                        encoding="utf-8"
                    )

                    st.rerun()

    else:

        st.info("No gifts added yet. Start adding Christmas gifts!")
        GIFT_FILE.write_text(
        json.dumps(st.session_state.gifts, indent=4),
        encoding="utf-8"
    )


    # ==========================================
    # CHRISTMAS SPENDING OVERVIEW
    # ==========================================

    st.divider()

    
    st.markdown("## 💰 Christmas Spending Overview")

    total_gifts = len(st.session_state.gifts)

    total_cost = sum(
        gift["price"] for gift in st.session_state.gifts
    )

    average_cost = (
        total_cost / total_gifts if total_gifts > 0 else 0
    )

    # BUDGET TRACKER

    budget = st.number_input(
        "🎯 Set Your Christmas Budget (₹)",
        min_value=0.0,
        value=5000.0,
        step=500.0
    )

    remaining_budget = budget - total_cost

    st.metric("💵 Remaining Budget", f"₹{remaining_budget:.2f}")

    if remaining_budget < 0:
        st.error("⚠️ You've exceeded your Christmas budget!")
    else:
        st.success("You're within your Christmas budget! 🎄")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🎁 Total Gifts", total_gifts)

    with col2:
       st.metric("💰 Total Gift Cost", f"₹{total_cost:.2f}")

    with col3:
        st.metric("📊 Average Gift Cost", f"₹{average_cost:.2f}")


# ==========================================
# DYNAMIC CHRISTMAS GREETING
# ==========================================

@st.fragment(run_every="60s")
def live_greeting():

    hour = datetime.now().hour

    if 5 <= hour < 12:
        greeting = "Good Morning ☀️"

    elif 12 <= hour < 17:
        greeting = "Good Afternoon 🌤️"

    elif 17 <= hour < 21:
        greeting = "Good Evening 🌆"

    else:
        greeting = "Good Night 🌙"

    st.markdown(
        f"### {greeting}, Christmas Commander! 🎅"
    )


# ==========================================
# MAIN DASHBOARD
# ==========================================

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">NORTHSTAR</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your Christmas Command Center</div>',
        unsafe_allow_html=True
    )

    st.write("")

    live_greeting()

    st.write(
        f"Today is **{now.strftime('%A, %d %B %Y')}**."
    )

    live_clock()

    st.divider()

    # COUNTDOWN SECTION

    st.markdown("## 🎄 Christmas Countdown")

    live_countdown()

    st.write("")
    st.divider()

    # STATISTICS

    st.markdown("## 📊 Christmas Overview")
        # LOAD NORTHSTAR STATISTICS

    total_gifts = len(read_json_file("gifts.json", []))

    total_assignments = len(read_json_file("assignments.json", {}))

    all_deliveries = read_json_file("deliveries.json", [])

    completed_deliveries = sum(
        1 for delivery in all_deliveries
        if delivery["status"] == "Delivered"
    )
    total_wishes = len(read_json_file("wishlist.json", []))

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">🎁 {total_gifts}</div>
            <div class="stat-label">Gifts Prepared</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">🎅 {total_assignments}</div>
            <div class="stat-label">Santa Assignments</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">🚚 {completed_deliveries}</div>
            <div class="stat-label">Deliveries Completed</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">📝 {total_wishes}</div>
            <div class="stat-label">Christmas Wishes</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()
    # ==========================================
    # CHRISTMAS ACTIVITY SUMMARY
    # ==========================================

    st.markdown("## 📋 Christmas Activity Summary")

    pending_deliveries = len(all_deliveries) - completed_deliveries

    summary_col1, summary_col2, summary_col3 = st.columns(3)

    with summary_col1:
        st.info(f"🎁 You have {total_gifts} gifts registered.")

    with summary_col2:
        st.info(f"📝 You have {total_wishes} Christmas wishes.")

    with summary_col3:
        st.info(f"🚚 You have {pending_deliveries} pending deliveries.")
            # ==========================================
    # CHRISTMAS BUDGET OVERVIEW
    # ==========================================

    st.markdown("## 💰 Christmas Budget Overview")

    dashboard_budget = 5000.0

    gift_data = read_json_file("gifts.json", [])

    dashboard_spending = sum(
        gift["price"] for gift in gift_data
    )

    budget_progress = min(
        dashboard_spending / dashboard_budget,
        1.0
    ) if dashboard_budget > 0 else 0

    st.progress(budget_progress)

    budget_col1, budget_col2 = st.columns(2)

    with budget_col1:
        st.metric("💵 Budget", f"₹{dashboard_budget:,.2f}")

    with budget_col2:
        st.metric("🎁 Amount Spent", f"₹{dashboard_spending:,.2f}")

    if dashboard_spending > dashboard_budget:
        st.warning("You've exceeded your Christmas budget!")
    else:
        st.success(
            f"₹{dashboard_budget - dashboard_spending:,.2f} remaining!"
        )
            # ==========================================
    # QUICK ACCESS
    # ==========================================

    st.markdown("## ⚡ Quick Access")

    quick_col1, quick_col2, quick_col3 = st.columns(3)

    with quick_col1:
        st.button(
            "🎁 Santa's Workshop",
            use_container_width=True,
            on_click=navigate_to,
            args=("🎁 Santa's Workshop",)
        )

    with quick_col2:
        st.button(
            "🎅 Secret Santa",
            use_container_width=True,
            on_click=navigate_to,
            args=("🎅 Secret Santa",)
        )

    with quick_col3:
        st.button(
            "🚚 Deliveries",
            use_container_width=True,
            on_click=navigate_to,
            args=("🚚 Deliveries",)
        )
        quick_col4, quick_col5 = st.columns(2)

    with quick_col4:
        st.button(
            "📝 Christmas Wishlist",
            use_container_width=True,
            on_click=navigate_to,
            args=("📝 Wishlist",)
        )

    with quick_col5:
        st.button(
            "🎄 Christmas Trivia",
            use_container_width=True,
            on_click=navigate_to,
            args=("🎄 Christmas Trivia",)
        )

    if "quick_page" in st.session_state:
        st.info(
            f"Use the sidebar to open {st.session_state.quick_page}."
        )
    # CHRISTMAS MESSAGE

    st.markdown("## ✨ Christmas Message")

    st.info(
        "The magic of Christmas isn't just in the presents, "
        "but in the happiness we create. "
        "Welcome to NORTHSTAR!"
    )


# ==========================================
# OTHER PAGE PLACEHOLDERS
# ==========================================
# ==========================================
# SECRET SANTA
# ==========================================

elif page == "🎅 Secret Santa":

    st.title("🎅 Secret Santa")
    st.markdown(
        "### Let the Christmas surprises begin! 🎄"
    )

    st.info(
        "Add participants and let NORTHSTAR randomly "
        "assign everyone their Secret Santa!"
    )
    # PARTICIPANT REGISTRATION

    PARTICIPANT_FILE = Path("participants.json")
    ASSIGNMENT_FILE = Path("assignments.json")

    if "assignments" not in st.session_state:

        if ASSIGNMENT_FILE.exists():
            try:
                st.session_state.assignments = json.loads(
                    ASSIGNMENT_FILE.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):                st.session_state.assignments = {}

        else:
            st.session_state.assignments = {}
    if "participants" not in st.session_state:

        if PARTICIPANT_FILE.exists():
            try:
                st.session_state.participants = json.loads(
                    PARTICIPANT_FILE.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):                st.session_state.participants = []

        else:
            st.session_state.participants = []

    st.divider()

    st.markdown("## 🎁 Add Participants")

    with st.form("participant_form"):

        participant_name = st.text_input(
            "Participant Name",
            placeholder="Enter a name..."
        )

        add_participant = st.form_submit_button(
            "Add Participant ➕"
        )

        if add_participant:

            if participant_name.strip():

                if participant_name.strip() not in st.session_state.participants:

                    st.session_state.participants.append(
                        participant_name.strip()
                    )

                    PARTICIPANT_FILE.write_text(
                        json.dumps(st.session_state.participants, indent=4),
                        encoding="utf-8"
                    )

                    st.success("Participant added! 🎄")

                else:
                    st.warning("This participant already exists!")

            else:
                st.warning("Please enter a name.")

        # PARTICIPANT LIST

    st.divider()

    st.markdown("## 👥 Registered Participants")

    if st.session_state.participants:

        for index, name in enumerate(st.session_state.participants):

            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"🎅 {index + 1}. {name}")

            with col2:
                if st.button("🗑️ Remove", key=f"remove_{index}"):

                    st.session_state.participants.pop(index)

                    PARTICIPANT_FILE.write_text(
                        json.dumps(st.session_state.participants, indent=4),
                        encoding="utf-8"
                    )

                    st.rerun()

        st.success(
            f"Total Participants: {len(st.session_state.participants)}"
        )

    else:
        st.info("No participants added yet!")
            # SECRET SANTA DRAW

       # SECRET SANTA DRAW

    st.divider()

    st.markdown("## 🎄 Generate Secret Santa Assignments")

    if st.session_state.assignments:

        st.success("Your Secret Santa draw is finalized! 🔒")

        st.info(
            "Assignments are locked. Everyone can now reveal their recipient."
        )

        if st.button("🔄 Reset Secret Santa Draw"):

            st.session_state.assignments = {}

            ASSIGNMENT_FILE.write_text(
                json.dumps({}, indent=4),
                encoding="utf-8"
            )

            if "revealed_recipient" in st.session_state:
                del st.session_state.revealed_recipient

            st.rerun()

    elif len(st.session_state.participants) < 2:

        st.warning(
            "You need at least 2 participants to start the draw!"
        )

    else:

        if st.button("🎅 Draw Secret Santa!", key="draw_santa"):

            recipients = st.session_state.participants.copy()

            random.shuffle(recipients)

            attempts = 0

            while any(
                giver == receiver
                for giver, receiver in zip(
                    st.session_state.participants,
                    recipients
                )
            ):

                random.shuffle(recipients)

                attempts += 1

                if attempts > 1000:
                    st.error("Could not generate assignments. Try again.")
                    st.stop()

            st.session_state.assignments = dict(
                zip(st.session_state.participants, recipients)
            )

            ASSIGNMENT_FILE.write_text(
                json.dumps(st.session_state.assignments, indent=4),
                encoding="utf-8"
            )

            st.success("Secret Santa assignments generated! 🎁")

            st.rerun()
                # PRIVATE SECRET SANTA REVEAL

    st.divider()

    st.markdown("## 🎁 Discover Your Recipient")

    if st.session_state.assignments:

        with st.form("reveal_form"):

            selected_person = st.selectbox(
                "Select your name",
                st.session_state.participants
            )

            reveal = st.form_submit_button(
                "Reveal My Secret Santa 🎅"
            )

            if reveal:
                st.session_state.revealed_recipient = (
                    st.session_state.assignments[selected_person]
                )

        if "revealed_recipient" in st.session_state:

            st.success(
                "Your Secret Santa recipient is:"
            )

            st.markdown(
                f"## 🎁 {st.session_state.revealed_recipient}"
            )

            if st.button("🙈 Hide Result"):
                del st.session_state.revealed_recipient
                st.rerun()

    else:
        st.info("Generate the Secret Santa draw first!")
# ==========================================
# DELIVERIES
# ==========================================

elif page == "🚚 Deliveries":

    st.title("🚚 Christmas Deliveries")
    st.markdown("### Track every present on its journey! 🎁")

    DELIVERY_FILE = Path("deliveries.json")

    if "deliveries" not in st.session_state:

        if DELIVERY_FILE.exists():
            try:
                st.session_state.deliveries = json.loads(
                    DELIVERY_FILE.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):                st.session_state.deliveries = []
        else:
            st.session_state.deliveries = []

    st.info("Welcome to Santa's delivery tracking center! 🎅")
    st.divider()

    st.markdown("## 📦 Add a New Delivery")

    with st.form("delivery_form"):

        recipient = st.text_input("Recipient Name")

        gift_name = st.text_input("Gift / Package Name")

        tracking_id = st.text_input("Tracking ID (Optional)")

        status = st.selectbox(
            "Delivery Status",
            ["Preparing", "Shipped", "Out for Delivery", "Delivered"]
        )

        submitted = st.form_submit_button("Add Delivery 🚚")

        if submitted:

            if recipient.strip() and gift_name.strip():

                delivery = {
                    "recipient": recipient.strip(),
                    "gift": gift_name.strip(),
                    "tracking_id": tracking_id.strip(),
                    "status": status
                }

                st.session_state.deliveries.append(delivery)

                DELIVERY_FILE.write_text(
                    json.dumps(st.session_state.deliveries, indent=4),
                    encoding="utf-8"
                )

                st.success("Delivery added successfully! 🎁")

            else:
                st.warning("Please enter the recipient and gift name.")
                st.divider()
    st.divider()

    st.markdown("## 📊 Delivery Overview")

    total_deliveries = len(st.session_state.deliveries)

    delivered_count = sum(
        1 for delivery in st.session_state.deliveries
        if delivery["status"] == "Delivered"
    )

    pending_count = total_deliveries - delivered_count

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📦 Total Deliveries", total_deliveries)

    with col2:
        st.metric("✅ Delivered", delivered_count)

    with col3:
        st.metric("⏳ Not Yet Delivered", pending_count)
    st.markdown("## 📋 Delivery Register")

    if st.session_state.deliveries:

        for index, delivery in enumerate(st.session_state.deliveries):

            with st.expander(
                f"📦 {delivery['gift']} — {delivery['recipient']}"
            ):

                st.write(f"**Recipient:** {delivery['recipient']}")
                st.write(f"**Gift:** {delivery['gift']}")
                st.write(f"**Tracking ID:** {delivery['tracking_id'] or 'Not provided'}")
                st.write(f"**Status:** {delivery['status']}")
                if st.button("🗑️ Delete Delivery", key=f"delete_delivery_{index}"):

                    st.session_state.deliveries.pop(index)

                    DELIVERY_FILE.write_text(
                        json.dumps(st.session_state.deliveries, indent=4),
                        encoding="utf-8"
                    )

                    st.rerun()
                new_status = st.selectbox(
                    "Update Delivery Status",
                    ["Preparing", "Shipped", "Out for Delivery", "Delivered"],
                    index=[
                        "Preparing",
                        "Shipped",
                        "Out for Delivery",
                        "Delivered"
                    ].index(delivery["status"]),
                    key=f"delivery_status_{index}"
                )

                if st.button("Update Status", key=f"update_delivery_{index}"):

                    st.session_state.deliveries[index]["status"] = new_status

                    DELIVERY_FILE.write_text(
                        json.dumps(st.session_state.deliveries, indent=4),
                        encoding="utf-8"
                    )

                    st.success("Delivery status updated! 🚚")
                    st.rerun()

    else:

        st.info("No deliveries registered yet! 🎄")

# ==========================================
# WISHLIST
# ==========================================

elif page == "📝 Wishlist":

    st.title("📝 Christmas Wishlist")
    st.markdown("### Make your Christmas wishes! ✨")

    WISHLIST_FILE = Path("wishlist.json")

    if "wishlist" not in st.session_state:

        if WISHLIST_FILE.exists():
            try:
                st.session_state.wishlist = json.loads(
                    WISHLIST_FILE.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):                st.session_state.wishlist = []
        else:
            st.session_state.wishlist = []
            st.divider()

    st.markdown("## 🎁 Add a Christmas Wish")

    with st.form("wishlist_form"):

        wish_name = st.text_input("What do you wish for?")

        estimated_price = st.number_input(
            "Estimated Price (₹)",
            min_value=0.0,
            step=50.0
        )

        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High"]
        )

        wish_notes = st.text_area("Additional Details")

        submitted = st.form_submit_button("Add to Wishlist ✨")

        if submitted:

            if wish_name.strip():

                wish = {
                    "name": wish_name.strip(),
                    "price": estimated_price,
                    "priority": priority,
                    "notes": wish_notes
                }

                st.session_state.wishlist.append(wish)

                WISHLIST_FILE.write_text(
                    json.dumps(st.session_state.wishlist, indent=4),
                    encoding="utf-8"
                )

                st.success("Your Christmas wish has been added! 🎄")

            else:
                st.warning("Please enter a wish.")
                st.divider()
    st.divider()

    st.markdown("## 📊 Wishlist Overview")

    total_wishes = len(st.session_state.wishlist)

    total_estimated_cost = sum(
        wish["price"] for wish in st.session_state.wishlist
    )

    high_priority = sum(
        1 for wish in st.session_state.wishlist
        if wish["priority"] == "High"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🎁 Total Wishes", total_wishes)

    with col2:
        st.metric("💰 Estimated Cost", f"₹{total_estimated_cost:.2f}")

    with col3:
        st.metric("⭐ High Priority", high_priority)
    st.markdown("## 📜 Your Christmas Wishlist")

    if st.session_state.wishlist:

        for index, wish in enumerate(st.session_state.wishlist):

            with st.expander(f"🎁 {wish['name']}"):

                st.write(f"**Estimated Price:** ₹{wish['price']:.2f}")
                st.write(f"**Priority:** {wish['priority']}")
                st.write(f"**Notes:** {wish['notes'] or 'None'}")
                if st.button("🗑️ Remove Wish", key=f"delete_wish_{index}"):

                    st.session_state.wishlist.pop(index)

                    WISHLIST_FILE.write_text(
                        json.dumps(st.session_state.wishlist, indent=4),
                        encoding="utf-8"
                    )

                    st.rerun()

    else:

        st.info("Your wishlist is empty. Add your first wish! ✨")


# ==========================================
# CHRISTMAS TRIVIA
# ==========================================

elif page == "🎄 Christmas Trivia":

    st.title("🎄 Christmas Trivia")
    st.markdown("### How well do you know Christmas? 🎅")

    st.info(
        "Test your Christmas knowledge and see how many questions you can answer correctly!"
    )

    questions = [
        {
            "question": "On which date is Christmas celebrated?",
            "options": ["December 24", "December 25", "December 26", "January 1"],
            "answer": "December 25"
        },
        {
            "question": "What color is Rudolph's nose?",
            "options": ["Blue", "Green", "Red", "Yellow"],
            "answer": "Red"
        },
        {
            "question": "Where does Santa Claus live?",
            "options": ["North Pole", "South Pole", "Greenland", "Canada"],
            "answer": "North Pole"
        },
        {
            "question": "What do people traditionally put on top of a Christmas tree?",
            "options": ["Bell", "Star", "Gift", "Candle"],
            "answer": "Star"
        },
        {
            "question": "Which reindeer is famous for having a red nose?",
            "options": ["Dasher", "Comet", "Rudolph", "Blitzen"],
            "answer": "Rudolph"
        }
    ]
    st.divider()

    st.markdown("## 🧠 Test Your Knowledge!")

    if "trivia_score" not in st.session_state:
        st.session_state.trivia_score = None

    with st.form("trivia_form"):

        answers = []

        for index, question in enumerate(questions):

            st.markdown(f"### Question {index + 1}")
            st.write(question["question"])

            selected_answer = st.radio(
                "Choose your answer:",
                question["options"],
                key=f"trivia_q_{index}"
            )

            answers.append(selected_answer)

        submitted = st.form_submit_button("Submit Answers 🎄")

        if submitted:

            score = sum(
                1 for index, question in enumerate(questions)
                if answers[index] == question["answer"]
            )

            st.session_state.trivia_score = score
            st.session_state.trivia_answers = answers

    if st.session_state.trivia_score is not None:

        st.success(
            f"You scored {st.session_state.trivia_score} "
            f"out of {len(questions)}! 🎉"
        )
        st.markdown("## 📝 Answer Review")

        for index, question in enumerate(questions):

              chosen = st.session_state.trivia_answers[index]

              if chosen == question["answer"]:
                  st.success(
                      f"Q{index + 1}: Correct! {chosen} ✅"
                  )
              else:
                  st.error(
                      f"Q{index + 1}: You chose {chosen}. "
                      f"Correct answer: {question['answer']} ❌"
                  )
        if st.button("🔄 Play Again"):

              st.session_state.trivia_score = None
              st.session_state.trivia_answers = []

              for index in range(len(questions)):
                  st.session_state.pop(f"trivia_q_{index}", None)

              st.rerun()                
# ==========================================
# FOOTER
# ==========================================
st.divider()

st.caption(
    "NORTHSTAR Christmas Command Center | "
    "Made with Python ❤️"
)