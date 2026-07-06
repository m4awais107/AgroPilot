import logging
from tools.crop_tool import CROP_KNOWLEDGE

logger = logging.getLogger("agropilot.search_tool")

# General farming knowledge for queries not matched by the crop database
GENERAL_FARMING_TIPS = {
    "irrigation": (
        "💧 **General Irrigation Best Practices for Pakistan (Sindh & Punjab)**\n\n"
        "- Water crops in the early morning (5–8 AM) or late evening (6–8 PM) to reduce evaporation losses.\n"
        "- Avoid irrigation during peak afternoon heat (above 38°C) — water shock can damage roots.\n"
        "- Monitor soil moisture by inserting a finger 5 cm into the soil; irrigate when it feels dry.\n"
        "- Use furrow or drip irrigation instead of flood irrigation to save 30–40% water.\n"
        "- During the Kharif season (June–October), rainfall may supplement irrigation; check forecasts before scheduling.\n"
        "- During the Rabi season (October–March), irrigate every 15–20 days depending on crop and temperature."
    ),
    "fertilizer": (
        "🧪 **General Fertilizer Guidelines for Pakistani Crops**\n\n"
        "- Always conduct a soil test before applying fertilizers. Contact your local NARC or Agriculture Extension office.\n"
        "- The three main nutrients are Nitrogen (N), Phosphorus (P), and Potassium (K) — applied as Urea, DAP, and SOP respectively.\n"
        "- Apply Phosphorus (DAP) entirely at the time of sowing — it does not move in the soil.\n"
        "- Split Nitrogen into 2–3 applications to minimize losses and improve crop uptake.\n"
        "- Zinc Sulfate deficiency is very common in Sindh and Punjab soils — apply 10 kg/acre if leaves show yellowing between veins.\n"
        "- Organic matter (farmyard manure, compost) improves soil structure and reduces chemical fertilizer requirements by 20–30%."
    ),
    "pest": (
        "🐛 **General Integrated Pest Management (IPM) for Pakistani Farmers**\n\n"
        "- Monitor your crops weekly by inspecting 10–20 plants per acre for pest presence.\n"
        "- Only apply pesticides when pest populations exceed the Economic Threshold Level (ETL).\n"
        "- Prefer selective pesticides over broad-spectrum ones to protect beneficial insects like bees.\n"
        "- Rotate between different chemical classes to prevent resistance development in pests.\n"
        "- Pheromone traps are effective for monitoring moths and bollworms at low cost.\n"
        "- Biological control agents like Trichogramma wasps and Bacillus thuringiensis (Bt) are safe and effective."
    ),
    "soil": (
        "🌱 **Soil Health Tips for Sindh & Punjab Farmers**\n\n"
        "- Saline and sodic soils are major problems in Sindh tail-end canal areas. Apply Gypsum (CaSO4) at 1–2 tons/acre to reclaim sodic soils.\n"
        "- Rotate crops annually to break pest cycles and improve soil nitrogen naturally (include a legume like moong or gram).\n"
        "- Avoid burning crop residue — it destroys beneficial soil microbes. Incorporate it into the soil instead.\n"
        "- Subsoil tillage every 3–4 years with a chisel plough breaks hardpan layers that restrict root growth.\n"
        "- Cover crops like berseem and mustard planted in winter protect and enrich the soil."
    ),
    "harvest": (
        "🌾 **General Harvest & Post-Harvest Best Practices**\n\n"
        "- Harvest at the correct moisture content to prevent storage losses. Use a moisture meter if possible.\n"
        "- Clean and dry storage facilities before storing new grain. Fumigate with Aluminium Phosphide tablets if needed.\n"
        "- Sun-dry harvested crops to below 12% moisture before bagging for long-term storage.\n"
        "- Keep stored grain bags on wooden pallets off the floor to prevent moisture absorption.\n"
        "- Use hermetic storage bags (PICS bags) for small-scale storage — they dramatically reduce grain weevil damage.\n"
        "- Market timing: sell when prices are high (usually 3–4 months after harvest), not at harvest when supply peaks."
    ),
    "weather": (
        "☀️ **Understanding Weather Patterns for Pakistani Farming**\n\n"
        "- Pakistan has two main farming seasons: **Kharif** (sown April–June, harvested Sept–Nov) and **Rabi** (sown Oct–Dec, harvested March–May).\n"
        "- The **monsoon** (July–September) brings most annual rainfall to Punjab and northern Sindh. Plan Kharif crops accordingly.\n"
        "- **Loo winds** (hot westerly winds in May–June) cause rapid moisture loss — increase irrigation frequency during this period.\n"
        "- **Frost** in December–January can damage standing crops in northern Punjab. Irrigate lightly before expected frost nights as a protective measure.\n"
        "- High humidity (>80%) combined with warm temperatures (25–30°C) create ideal conditions for fungal diseases. Increase scouting during such periods."
    ),
    "default": (
        "🌾 **AgroPilot Farming Knowledge Base**\n\n"
        "I have detailed information on the following key topics for Pakistani farmers:\n\n"
        "🌱 **Crops**: Wheat, Rice, Cotton, Sugarcane, Mango, Tomato, Onion\n"
        "   → Ask about diseases, pests, fertilizers, irrigation, and harvest timing\n\n"
        "☀️ **Weather**: Mention a city name (e.g. Hyderabad, Multan, Sukkur, Lahore) for live weather\n\n"
        "💧 **Irrigation**: Ask about irrigation schedules for any specific crop or season\n\n"
        "🧪 **Fertilizers**: Ask about NPK ratios, micronutrients, or application timing\n\n"
        "🐛 **Pest Control**: Ask about a specific pest or disease symptom you are observing\n\n"
        "Could you please provide more details about your specific crop, location, or problem so I can give you precise advice?"
    )
}


def search_farming_info(query: str) -> str:
    """
    Returns farming guidance from the built-in AgroPilot knowledge base.
    No external API calls are made — this works fully offline.
    Matches the query to relevant crop knowledge or general farming topics.
    """
    if not query:
        return GENERAL_FARMING_TIPS["default"]

    query_lower = query.lower().strip()
    logger.info(f"search_farming_info called with query: '{query_lower[:80]}'")

    # 1. Try to match against crop knowledge base directly
    crop_matches = {
        "wheat": "wheat", "gandum": "wheat",
        "rice": "rice", "paddy": "rice", "chawal": "rice",
        "cotton": "cotton", "kapas": "cotton",
        "sugarcane": "sugarcane", "ganna": "sugarcane", "kamad": "sugarcane",
        "mango": "mango", "aam": "mango",
        "tomato": "tomato", "tamatar": "tomato",
        "onion": "onion", "pyaz": "onion",
    }

    matched_crop = None
    for keyword, crop_key in crop_matches.items():
        if keyword in query_lower:
            matched_crop = crop_key
            break

    if matched_crop and matched_crop in CROP_KNOWLEDGE:
        info = CROP_KNOWLEDGE[matched_crop]
        crop_display = matched_crop.capitalize()

        # Try to narrow down to a specific sub-topic within the crop
        if any(w in query_lower for w in ["disease", "spot", "blight", "rust", "rot", "wilt", "curl", "yellow", "brown", "symptom"]):
            diseases = info.get("diseases", {})
            if diseases:
                disease_list = "\n\n".join([
                    f"🔴 **{name.capitalize()}**\n"
                    f"   Symptoms: {d['symptoms']}\n"
                    f"   Treatment: {d['treatment']}"
                    for name, d in diseases.items()
                ])
                return (
                    f"🌱 **{crop_display} — Common Diseases**\n\n"
                    f"{disease_list}\n\n"
                    f"⚠️ Consult your local Agriculture Extension Officer for field diagnosis."
                )

        if any(w in query_lower for w in ["pest", "insect", "bug", "worm", "borer", "aphid", "whitefly", "thrip"]):
            pests = info.get("pests", {})
            if pests:
                pest_list = "\n\n".join([
                    f"🐛 **{name.capitalize()}**\n"
                    f"   Symptoms: {p['symptoms']}\n"
                    f"   Treatment: {p['treatment']}"
                    for name, p in pests.items()
                ])
                return (
                    f"🌱 **{crop_display} — Common Pests**\n\n"
                    f"{pest_list}"
                )

        if any(w in query_lower for w in ["fertilizer", "npk", "urea", "dap", "nutrient", "feed"]):
            return (
                f"🌱 **{crop_display} — Fertilizer Recommendation**\n\n"
                f"🧪 {info['fertilizer']}\n\n"
                f"⚠️ Always apply based on a soil test result where possible."
            )

        if any(w in query_lower for w in ["irrigat", "water", "kab", "when"]):
            return (
                f"🌱 **{crop_display} — Irrigation Schedule**\n\n"
                f"💧 {info['irrigation']}"
            )

        if any(w in query_lower for w in ["harvest", "ready", "kab kato", "maturity", "pick"]):
            return (
                f"🌱 **{crop_display} — Harvest Timing**\n\n"
                f"🌾 {info['harvest']}\n\n"
                f"📍 **Regional Note (Sindh/Punjab):** {info['regional_issues']}"
            )

        # Default: return full crop overview
        diseases_names = ", ".join(info.get("diseases", {}).keys()).title() or "None recorded"
        pests_names = ", ".join(info.get("pests", {}).keys()).title() or "None recorded"
        return (
            f"🌱 **{crop_display} — General Overview**\n\n"
            f"🧪 **Fertilizer:** {info['fertilizer']}\n\n"
            f"💧 **Irrigation:** {info['irrigation']}\n\n"
            f"🌾 **Harvest Indicators:** {info['harvest']}\n\n"
            f"📍 **Regional Issues (Sindh/Punjab):** {info['regional_issues']}\n\n"
            f"🏥 **Known Diseases:** {diseases_names}\n"
            f"🐛 **Known Pests:** {pests_names}"
        )

    # 2. Match general farming topics
    topic_keywords = {
        "irrigation": ["irrigat", "water", "watering", "pani", "seench"],
        "fertilizer": ["fertilizer", "fertiliser", "urea", "dap", "npk", "nutrient", "khad"],
        "pest": ["pest", "insect", "bug", "worm", "spray", "pesticide", "kira"],
        "soil": ["soil", "mitti", "land", "field", "zameen", "salinity", "saline", "sodic"],
        "harvest": ["harvest", "katai", "ready", "store", "storage", "sell", "market"],
        "weather": ["weather", "rain", "temperature", "forecast", "mausam", "barish", "garmi"],
    }

    for topic, keywords in topic_keywords.items():
        if any(kw in query_lower for kw in keywords):
            logger.info(f"Matched general farming topic: '{topic}'")
            return GENERAL_FARMING_TIPS[topic]

    # 3. Default fallback
    logger.info("No specific match found, returning default farming guidance.")
    return GENERAL_FARMING_TIPS["default"]
