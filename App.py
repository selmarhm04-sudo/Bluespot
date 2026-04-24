import streamlit as st
import random

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MedSea AI · BlueSpot",
    page_icon="🌊",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
h1, h2, h3 {
    font-family: 'Playfair Display', serif;
}

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #0a3d62 0%, #1a6fa5 50%, #0e9aa7 100%);
    border-radius: 16px;
    padding: 2.5rem 2rem 2rem;
    margin-bottom: 2rem;
    text-align: center;
    color: white;
}
.hero h1 {
    font-size: 2.4rem;
    margin: 0;
    letter-spacing: -0.5px;
    color: white;
}
.hero p {
    margin: 0.5rem 0 0;
    opacity: 0.85;
    font-size: 1.05rem;
    font-weight: 300;
}

/* Section cards */
.section-card {
    background: #f8fbff;
    border: 1px solid #d0e8f7;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}

/* Day card */
.day-card {
    background: white;
    border-left: 4px solid #1a6fa5;
    border-radius: 8px;
    padding: 1rem 1.25rem;
    margin: 0.75rem 0;
    box-shadow: 0 2px 8px rgba(10,61,98,0.08);
}
.day-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    color: #0a3d62;
    margin-bottom: 0.4rem;
    font-weight: 700;
}
.activity-line {
    font-size: 0.9rem;
    color: #2c3e50;
    margin: 0.2rem 0;
    padding-left: 0.5rem;
}

/* Chat bubbles */
.chat-user {
    background: #1a6fa5;
    color: white;
    border-radius: 18px 18px 4px 18px;
    padding: 0.6rem 1rem;
    margin: 0.5rem 0 0.5rem auto;
    max-width: 80%;
    font-size: 0.92rem;
    width: fit-content;
    text-align: right;
}
.chat-bot {
    background: #eaf4fb;
    color: #0a3d62;
    border-radius: 18px 18px 18px 4px;
    padding: 0.6rem 1rem;
    margin: 0.5rem auto 0.5rem 0;
    max-width: 80%;
    font-size: 0.92rem;
    border: 1px solid #c5dff0;
    width: fit-content;
}
.chat-label {
    font-size: 0.75rem;
    color: #7f8c8d;
    margin: 0 0.3rem;
}

/* Budget pill */
.pill {
    display: inline-block;
    background: #e8f4fc;
    color: #1a6fa5;
    border-radius: 20px;
    padding: 0.25rem 0.75rem;
    font-size: 0.82rem;
    font-weight: 500;
    margin: 0.2rem;
    border: 1px solid #c5dff0;
}
</style>
""", unsafe_allow_html=True)

# ── Data: Marseille activities by interest & budget ───────────────────────────
ACTIVITIES = {
    "nature": {
        "low":    ["Hike the Calanques (Sormiou trail) – free", "Plage des Catalans – free beach", "Parc du Pharo (gardens & sea view) – free"],
        "medium": ["Calanques boat tour from Vieux-Port (~25€)", "Île Ratonneau kayak trip (~45€)", "Massif des Calanques guided hike (~30€)"],
        "high":   ["Private sailing trip to Calanques (~200€)", "Scuba diving at Calanques (~90€)", "Helicopter tour of the coastline (~250€)"],
    },
    "culture": {
        "low":    ["Le Panier neighbourhood walk – free", "MuCEM terrasse (exterior) – free", "Basilique Notre-Dame-de-la-Garde – free"],
        "medium": ["MuCEM full entry (~11€)", "Musée d'Histoire de Marseille (~6€)", "Château d'If boat + entry (~15€)"],
        "high":   ["FRAC Provence contemporary art (~8€)", "Guided Vieux-Port history tour (~50€)", "Villa Méditerranée evening event (~40€)"],
    },
    "food": {
        "low":    ["Marché du Prado (local market) – free to browse", "Navette biscuit tasting at a local bakery (~3€)", "Socca street food at Cours Julien (~5€)"],
        "medium": ["Bouillabaisse lunch at a traditional brasserie (~25€)", "Fish market breakfast at Vieux-Port (~15€)", "Pastis tasting & tapas at a wine bar (~20€)"],
        "high":   ["Bouillabaisse dinner at Chez Fonfon (~60€)", "Chef's table Provençal tasting menu (~120€)", "Private cooking class with a local chef (~150€)"],
    },
    "nightlife": {
        "low":    ["Sunset at Vallon des Auffes – free", "Evening stroll on Corniche Kennedy – free", "Local bar in Cours Julien from ~5€"],
        "medium": ["Rooftop bar at InterContinental (~12€ cocktail)", "Jazz evening at Le Moulin (~15€)", "Wine bar tasting night (~25€)"],
        "high":   ["VIP table at L'Intermédiaire (~80€)", "Private bar crawl with guide (~100€)", "Yacht sunset party (~200€)"],
    },
    "shopping": {
        "low":    ["Brocante flea market at Cours Julien – free to browse", "Savon de Marseille soap shops in Le Panier (~8€)", "Sunday market at Noailles (~5€)"],
        "medium": ["Galeries Lafayette Marseille (fashion)", "Rue de la République boutiques", "Artisan market at Vieux-Port (~30€ budget)"],
        "high":   ["Designer boutiques near Vieux-Port", "Luxury olive oil & Provence goods gift sets (~80€)", "Personal shopping experience (~150€)"],
    },
}

MORNING_OPTIONS = ["Espresso & croissant at a Vieux-Port café", "Fresh orange juice at the Noailles market", "Breakfast with a sea view at a boulangerie"]
EVENING_OPTIONS = ["Watch the sunset from Corniche Kennedy", "Evening pastis at a terrace bar in Le Panier", "Night walk along the illuminated Vieux-Port"]

TIPS = {
    "low":    "💡 Tip: The Métro day pass (4.50€) saves money vs. single tickets. Many of Marseille's best experiences are free!",
    "medium": "💡 Tip: Book boat tours to Calanques a day in advance in summer. The Vieux-Port fish market opens at 8 AM.",
    "high":   "💡 Tip: Ask your hotel concierge to arrange private experiences. Many luxury restaurants in Marseille require reservations.",
}

# ── Chatbot knowledge base ────────────────────────────────────────────────────
CHAT_KNOWLEDGE = [
    (["bouillabaisse", "fish soup", "local dish", "traditional food"], "Bouillabaisse is Marseille's iconic fish stew. Authentic versions include at least 4 types of local fish, saffron, and are served with rouille sauce on toast. Try Chez Fonfon or Miramar for the real deal!"),
    (["calanques", "calanque", "hike", "hiking", "nature"], "The Calanques are stunning limestone fjords just south of Marseille. You can hike (free!), take a boat tour (~25€), or kayak. Sormiou and Morgiou are the most popular. In summer, access by car is restricted — take a bus or taxi."),
    (["château d'if", "chateau dif", "island", "monte cristo"], "Château d'If is the island fortress made famous by Alexandre Dumas's Count of Monte Cristo. Ferries leave from Vieux-Port (approx. €15 return including entry). Allow 2-3 hours."),
    (["vieux-port", "old port", "port"], "The Vieux-Port (Old Port) is the heart of Marseille. Watch the fishermen sell their catch each morning, take a ferry to the Château d'If, or just enjoy a pastis at a terrace café. The MuCEM museum is right next to it."),
    (["mucem", "museum", "culture", "art"], "MuCEM (Museum of European and Mediterranean Civilisations) is a must-visit. It sits right on the waterfront and has incredible architecture. Entry is ~11€; the rooftop terrace has amazing views even if you only see the exterior."),
    (["transport", "metro", "bus", "tram", "getting around"], "Marseille has a metro, tram, and bus network run by RTM. A day pass costs ~4.50€ and is great value. The Vieux-Port is very walkable. For the Calanques, take bus line 23 from Castellane metro station."),
    (["weather", "climate", "best time", "when to visit"], "Marseille is sunny almost year-round! Summer (June–August) is hot and crowded. Spring (April–May) and autumn (September–October) are ideal — warm, less crowded, and cheaper. The mistral wind can make it feel cooler than expected."),
    (["safety", "safe", "dangerous"], "Marseille is generally safe for tourists, especially in the main tourist areas like Vieux-Port, Le Panier, and the Corniche. Like any big city, keep an eye on your belongings in crowded areas."),
    (["budget", "cheap", "expensive", "cost", "money"], "Marseille is actually one of France's most affordable big cities! Many attractions (beaches, hiking, viewpoints) are free. A meal at a local restaurant costs 12–20€. Bouillabaisse at a top restaurant runs 50–80€ per person."),
    (["savon", "soap", "marseille soap", "souvenirs"], "Savon de Marseille (Marseille soap) is the iconic souvenir. Look for cubes of authentic soap in Le Panier neighbourhood or at Maison du Savon de Marseille. Authentic soap is 72% olive oil and has a stamp on it."),
    (["notre dame", "basilica", "bonne mère"], "Notre-Dame-de-la-Garde (the 'Bonne Mère') sits on the highest hill in Marseille. Entry is free, and the panoramic view of the whole city and coast is breathtaking. Wear comfortable shoes for the walk up!"),
    (["le panier", "panier", "neighbourhood", "old town"], "Le Panier is Marseille's oldest neighbourhood, with winding streets, colourful buildings, artisan shops, and street art. It's free to explore and absolutely charming. Don't miss Place des Moulins for a quiet viewpoint."),
    (["pastis", "drink", "aperitif", "anise"], "Pastis is Marseille's iconic anise-flavoured aperitif. Order it at any bar — it arrives as a small shot which you dilute with cold water. Ricard and Pastis 51 are the classic brands, both made in the Marseille region."),
    (["beach", "plage", "swim", "swimming"], "Marseille has 20+ beaches! The most popular are Plage des Catalans (closest to centre, very lively), Pointe Rouge (further south, calmer), and the coves inside the Calanques (no facilities but stunning). Most are free."),
    (["hotel", "stay", "accommodation", "where to sleep"], "For accommodation: Le Panier and Vieux-Port areas are central and atmospheric. Budget options include hostels near Cours Julien (~30€/night). Mid-range hotels near the Corniche (~80–120€). The InterContinental Dieu by the Vieux-Port is a luxury landmark."),
]

def chatbot_response(user_input: str) -> str:
    text = user_input.lower()
    for keywords, answer in CHAT_KNOWLEDGE:
        if any(kw in text for kw in keywords):
            return answer
    # Generic fallback responses
    fallbacks = [
        "Great question about Marseille! I'd recommend starting your exploration at the Vieux-Port — it's the beating heart of the city and everything radiates from there. 🌊",
        "Marseille is full of surprises! The city blends gritty urban energy with breathtaking Mediterranean nature. Is there a specific neighbourhood or activity you'd like to know more about?",
        "For that, I'd suggest asking a local at one of the Vieux-Port cafés — Marseillais are incredibly proud of their city and love giving recommendations! Meanwhile, feel free to ask me about beaches, food, transport, museums, or the Calanques.",
        "Marseille has so much to offer! Could you be more specific? I can help with questions about food, beaches, the Calanques, museums, transport, safety, or budget tips. 🐟",
    ]
    return random.choice(fallbacks)

# ── Itinerary generator ───────────────────────────────────────────────────────
def generate_itinerary(duration: int, budget: str, interests: list) -> list:
    days = []
    if not interests:
        interests = ["nature", "culture"]
    budget_key = budget.lower()

    for day_num in range(1, duration + 1):
        morning = random.choice(MORNING_OPTIONS)
        evening = random.choice(EVENING_OPTIONS)
        
        # Pick 2–3 activities from different interest categories
        day_activities = []
        shuffled = interests.copy()
        random.shuffle(shuffled)
        for interest in shuffled[:3]:
            pool = ACTIVITIES.get(interest, {}).get(budget_key, [])
            if pool:
                pick = random.choice(pool)
                if pick not in day_activities:
                    day_activities.append(pick)

        days.append({
            "day": day_num,
            "morning": morning,
            "activities": day_activities,
            "evening": evening,
        })
    return days

# ── Session state init ────────────────────────────────────────────────────────
if "itinerary" not in st.session_state:
    st.session_state.itinerary = None
if "prefs" not in st.session_state:
    st.session_state.prefs = {}
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role": "bot", "text": "Bonjour! 👋 I'm BlueSpot, your Marseille AI guide. Ask me anything about the city — beaches, food, transport, hidden gems…"}
    ]

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>🌊 MedSea AI · BlueSpot</h1>
  <p>Your personalised Marseille travel companion</p>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — Preferences form
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("## 🗺️ Plan Your Marseille Trip")

with st.form("prefs_form"):
    col1, col2 = st.columns(2)

    with col1:
        duration = st.selectbox(
            "Trip duration",
            options=[1, 2, 3, 4, 5, 6, 7],
            index=2,
            format_func=lambda x: f"{x} day{'s' if x > 1 else ''}"
        )
        budget = st.radio(
            "Budget level",
            options=["Low", "Medium", "High"],
            index=1,
            help="Low = free/cheap, Medium = mid-range, High = splurge!",
            horizontal=True,
        )

    with col2:
        interests = st.multiselect(
            "Your interests",
            options=["Nature", "Culture", "Food", "Nightlife", "Shopping"],
            default=["Nature", "Culture", "Food"],
            help="Select one or more interests to personalise your itinerary."
        )
        traveller_type = st.selectbox(
            "Travelling as…",
            ["Solo", "Couple", "Family with kids", "Group of friends"]
        )

    submitted = st.form_submit_button("✨ Generate My Itinerary", use_container_width=True)

if submitted:
    if not interests:
        st.warning("Please select at least one interest to generate an itinerary.")
    else:
        interests_lower = [i.lower() for i in interests]
        st.session_state.itinerary = generate_itinerary(duration, budget, interests_lower)
        st.session_state.prefs = {
            "duration": duration,
            "budget": budget,
            "interests": interests,
            "traveller_type": traveller_type,
        }
        st.success(f"Your {duration}-day Marseille itinerary is ready! Scroll down 👇")

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — Itinerary display
# ══════════════════════════════════════════════════════════════════════════════
if st.session_state.itinerary:
    prefs = st.session_state.prefs
    st.markdown("---")
    st.markdown(f"## 🌅 Your Personalised Marseille Itinerary")

    # Summary pills
    pills_html = (
        f'<span class="pill">📅 {prefs["duration"]} day{"s" if prefs["duration"]>1 else ""}</span>'
        f'<span class="pill">💶 {prefs["budget"]} budget</span>'
        f'<span class="pill">👥 {prefs["traveller_type"]}</span>'
    )
    for i in prefs["interests"]:
        pills_html += f'<span class="pill">#{i}</span>'
    st.markdown(pills_html, unsafe_allow_html=True)
    st.markdown("")

    # Day cards
    for day in st.session_state.itinerary:
        activities_html = "".join(
            f'<div class="activity-line">🔹 {act}</div>' for act in day["activities"]
        )
        st.markdown(f"""
        <div class="day-card">
          <div class="day-title">Day {day["day"]}</div>
          <div class="activity-line">☀️ <strong>Morning:</strong> {day["morning"]}</div>
          {activities_html}
          <div class="activity-line">🌙 <strong>Evening:</strong> {day["evening"]}</div>
        </div>
        """, unsafe_allow_html=True)

    # Budget tip
    budget_key = prefs["budget"].lower()
    st.info(TIPS.get(budget_key, ""))

    # Regenerate button
    if st.button("🔄 Regenerate itinerary with same preferences"):
        interests_lower = [i.lower() for i in prefs["interests"]]
        st.session_state.itinerary = generate_itinerary(prefs["duration"], prefs["budget"], interests_lower)
        st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — Chatbot
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown("## 💬 Ask BlueSpot Anything")
st.caption("Ask me about the Calanques, bouillabaisse, transport, beaches, safety, budget tips, and more.")

# Render chat history
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f'<div style="display:flex;justify-content:flex-end;"><div class="chat-user">{msg["text"]}</div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div style="display:flex;justify-content:flex-start;"><div class="chat-bot">🌊 <strong>BlueSpot</strong><br>{msg["text"]}</div></div>', unsafe_allow_html=True)

# Input row
with st.form("chat_form", clear_on_submit=True):
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        user_msg = st.text_input(
            "Your question",
            placeholder="e.g. What is bouillabaisse? How do I get to the Calanques?",
            label_visibility="collapsed"
        )
    with col_btn:
        chat_submitted = st.form_submit_button("Send", use_container_width=True)

if chat_submitted and user_msg.strip():
    st.session_state.chat_history.append({"role": "user", "text": user_msg.strip()})
    bot_reply = chatbot_response(user_msg.strip())
    st.session_state.chat_history.append({"role": "bot", "text": bot_reply})
    st.rerun()

# Quick question chips
st.markdown("**Quick questions:**")
quick_qs = ["What is bouillabaisse?", "How do I get to the Calanques?", "Is Marseille safe?", "What is pastis?", "Best free activities?"]
cols = st.columns(len(quick_qs))
for i, q in enumerate(quick_qs):
    with cols[i]:
        if st.button(q, key=f"quick_{i}", use_container_width=True):
            st.session_state.chat_history.append({"role": "user", "text": q})
            st.session_state.chat_history.append({"role": "bot", "text": chatbot_response(q)})
            st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#95a5a6;font-size:0.82rem;'>MedSea AI · BlueSpot &nbsp;|&nbsp; Your Marseille travel companion &nbsp;🌊&nbsp; Built with Streamlit</div>",
    unsafe_allow_html=True
)
