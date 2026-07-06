import logging

logger = logging.getLogger("agropilot.crop_tool")

# Extensive agricultural knowledge base for South Asian (Pakistani) crops
CROP_KNOWLEDGE = {
    "wheat": {
        "diseases": {
            "yellow rust": {
                "symptoms": "Yellow stripes of powdery pustules on leaves, matching the leaf veins.",
                "treatment": "Spray Tebuconazole or Propiconazole (e.g., Tilt at 125 ml/acre) immediately upon first detection. Avoid excessive nitrogen fertilizer."
            },
            "leaf rust": {
                "symptoms": "Oval, orange-brown pustules scattered randomly on leaf surfaces.",
                "treatment": "Spray Difenoconazole or Propiconazole. Plant rust-resistant varieties approved by PARC/NARC."
            },
            "loose smut": {
                "symptoms": "Heads filled with black powdery spores instead of wheat grains.",
                "treatment": "Treat seed before sowing with Vitavax (carboxin) or Tebconazole. Rogue out infected plants carefully in plastic bags to avoid spore spread."
            }
        },
        "fertilizer": "NPK ratio of 120:90:60 kg/hectare. Apply all Phosphorus (DAP) and Potassium (SOP) along with 1/3 of Nitrogen (Urea) at the time of sowing. Split remaining Nitrogen between the first and second irrigations (tillering and jointing phases).",
        "irrigation": "4 to 6 irrigations required. Critical growth stages for watering:\n1. Crown Root Initiation (CRI) / Tillering: 20-25 days after sowing (most critical)\n2. Jointing: 40-45 days after sowing\n3. Booting stage: 70-75 days after sowing\n4. Flowering / Heading: 90-95 days after sowing\n5. Milking stage: 110-115 days after sowing",
        "pests": {
            "aphids": {
                "symptoms": "Small green insects clustering under leaves and on ears, sucking sap. Sticky honeydew on plants.",
                "treatment": "Spray Neem extract (5%) or Imidacloprid (e.g., Confidor at 100 ml/acre) if aphid population exceeds 15 per tiller."
            }
        },
        "harvest": "Harvest when straw turns golden-yellow and brittle. Grains should be hard and dry, breaking with a clean snap under pressure. Keep grain moisture content below 12% for safe storage.",
        "regional_issues": "Late sowing in Punjab and Sindh due to delayed cotton harvesting reduces yields by 1% per day of delay after November 20. Terminal heat stress in March/April causes grain shriveling; apply light irrigation during grain filling to cool the microclimate."
    },
    "rice": {
        "diseases": {
            "bacterial leaf blight": {
                "symptoms": "Wavy, straw-colored stripes starting from leaf tips and margins, drying up the leaves.",
                "treatment": "Drain fields for 2-3 days. Avoid high nitrogen. Spray Copper Oxychloride + Streptomycin mixture."
            },
            "rice blast": {
                "symptoms": "Spindle-shaped, diamond lesions on leaves with grey centers and brown borders.",
                "treatment": "Spray Tricyclazole (e.g., Beam at 120g/acre) or Kasugamycin. Avoid water stress."
            }
        },
        "fertilizer": "NPK ratio of 100:60:40 kg/hectare. Zinc Sulfate (33%) at 10-15 kg/acre is highly critical to apply 10-15 days after transplantation to prevent 'Khaira' disease (zinc deficiency).",
        "irrigation": "Keep standing water of 5-7 cm for the first 30-40 days after transplantation. Utilize the Alternate Wetting and Drying (AWD) method later to save water and reduce methane emissions. Never let the field dry during flowering and grain filling.",
        "pests": {
            "stem borer": {
                "symptoms": "Dead hearts (central leaf dries up in young crop) and Whiteheads (empty white panicles at grain stage).",
                "treatment": "Install pheromone traps (4-5 per acre). Apply Cartap Hydrochloride granules (e.g., Padan at 9 kg/acre) or Fipronil granules at the root zone."
            }
        },
        "harvest": "Harvest when 80-85% of the grains turn straw-colored and moisture content is around 20-22%. Late harvesting leads to grain breakage during milling.",
        "regional_issues": "Water scarcity in Sindh tail-end canals. High soil and water salinity; cultivate salinity-resistant basmati/coarse varieties like Shaheen Basmati or IRRI-9."
    },
    "cotton": {
        "diseases": {
            "cotton leaf curl virus": {
                "symptoms": "Upward or downward curling of leaf margins, thickening of leaf veins, and cup-shaped leaf-like growths (enations) under leaves.",
                "treatment": "No chemical cure. Control Whiteflies (the insect vector) strictly. Rogue out early infected plants. Plant CLCuV-resistant transgenic BT varieties."
            },
            "root rot": {
                "symptoms": "Sudden wilting of plants in patches; roots turn brown, rot, and the bark easily peels off.",
                "treatment": "Avoid waterlogging. Apply Trichoderma bio-fungicide in the soil. Intercrop with moth bean (mung) to keep soil temperatures lower."
            }
        },
        "fertilizer": "NPK ratio of 150:60:50 kg/hectare. Split Nitrogen application: 1/3 at sowing, 1/3 at squaring, and 1/3 at peak flowering. Apply Boron and Zinc micronutrients for boll retention.",
        "irrigation": "First irrigation 30-40 days after sowing. Subsequent irrigations every 15-20 days depending on soil type. Cotton is sensitive to excess water; avoid flooding the crop, especially during boll development.",
        "pests": {
            "whitefly": {
                "symptoms": "Tiny white insects fluttering when disturbed, black sooty mold on leaves due to honeydew excretion. Vector of CLCuV.",
                "treatment": "Spray Acetamiprid, Diafenthiuron (e.g., Polo at 200 ml/acre) or Flonicamid when whitefly count exceeds 5 per leaf."
            },
            "pink bollworm": {
                "symptoms": "Rosette flowers, bored holes in bolls plugged with excreta, stained lint inside bolls.",
                "treatment": "Pheromone traps (5/acre) for monitoring. Spray Lambda-Cyhalothrin or Spetoram when economic threshold is reached. Practice winter cotton-free periods."
            }
        },
        "harvest": "Start picking when 60-70% of the bolls are fully open and dry. Pick in dry weather after morning dew has evaporated to preserve lint quality.",
        "regional_issues": "Excessive summer heat (above 45°C) in Multan and Bahawalpur causes flower/boll shedding. Whitefly outbreaks are severe in dry, hot weather; ensure proper plant spacing."
    },
    "sugarcane": {
        "diseases": {
            "red rot": {
                "symptoms": "Leaves lose color, wither, and dry from tips. Longitudinal splitting of cane shows red internal tissue with white cross bands and a sour alcoholic smell.",
                "treatment": "Use disease-free seed setts. Treat setts with Carbendazim before planting. Burn infected trash. Rotate crops."
            }
        },
        "fertilizer": "NPK ratio of 200:100:100 kg/hectare. Sugarcane is a heavy feeder. Apply Phosphorus and Potassium at planting. Apply Nitrogen in 3 splits, completing all applications before the crop reaches 120 days age.",
        "irrigation": "High water requirement. 20-26 irrigations needed. Water every 10-12 days in hot summer (May-August) and every 20-30 days in winter. Water stress severely restricts cane elongation.",
        "pests": {
            "top borer": {
                "symptoms": "Dead hearts in young shoots, bunchy top appearance at later stages, rows of shot holes in unfolded leaves.",
                "treatment": "Release Trichogramma chilonis parasite cards. Apply Carbofuran granules (e.g., Furadan at 8-10 kg/acre) in the soil at the base of plants."
            }
        },
        "harvest": "Harvest when lower leaves turn yellow and dry. The sugarcane stem turns yellowish-white and sound dull when tapped. Refractometer Brix reading should be above 18-20%.",
        "regional_issues": "Delayed start of crushing season by sugar mills leads to weight loss in canes. Frost in northern Punjab (January) deteriorates sugar content; harvest frost-affected fields first."
    },
    "mango": {
        "diseases": {
            "sudden death syndrome": {
                "symptoms": "Sudden wilting of branches or the entire tree. Ooze from the bark, bark splitting, and wood discoloration.",
                "treatment": "Avoid physical damage to roots. Apply copper fungicides like Copper Oxychloride as a drench. Inject Phosphonic acid."
            },
            "powdery mildew": {
                "symptoms": "White powdery growth on flower panicles, young fruits, and leaves. Flowers wither and shed.",
                "treatment": "Apply preventive Sulfur sprays or systemic fungicides like Triadimefon or Penconazole during flower bud burst and full bloom."
            }
        },
        "fertilizer": "For mature trees (10+ years), apply 1.5 kg Nitrogen, 1 kg Phosphorus, and 1.5 kg Potassium per tree annually. Split into two: half post-harvest (August) and half at pre-flowering (January). Add well-rotted farmyard manure.",
        "irrigation": "Irrigate weekly during fruit development (March to June). Restrict irrigation during late autumn/winter (October to December) to induce flower bud formation.",
        "pests": {
            "mango hopper": {
                "symptoms": "Nymphs and adults suck sap from flower panicles. Panicles turn brown and dry. Sticky honeydew encourages black mold.",
                "treatment": "Spray Imidacloprid or Bifenthrin during panicle development before flowers open."
            },
            "fruit fly": {
                "symptoms": "Punctures on ripening fruit, internal rotting and maggots inside the pulp.",
                "treatment": "Hang Methyl Eugenol pheromone traps (8-10 traps per acre). Collect and bury fallen fruits."
            }
        },
        "harvest": "Harvest when fruit shoulders are fully rounded and skin color shifts from dark green to light green or yellowish-green. A few ripe mangoes falling naturally from the tree is a strong signal.",
        "regional_issues": "Severe summer windstorms (Andhi) in Multan and Hyderabad cause heavy fruit drop. Apply windbreaks around orchards. Erratic winter temperatures affect flower induction."
    },
    "tomato": {
        "diseases": {
            "early blight": {
                "symptoms": "Concentric target-board spots on older leaves, yellowing of surrounding tissue.",
                "treatment": "Spray Difenoconazole, Mancozeb or Chlorothalonil. Remove lower leaves to increase air circulation."
            },
            "blossom end rot": {
                "symptoms": "Leathery black flat spot at the bottom (blossom end) of the tomato fruit.",
                "treatment": "Not a disease, but calcium deficiency due to irregular watering. Maintain uniform soil moisture and spray Calcium Nitrate."
            }
        },
        "fertilizer": "NPK ratio of 150:120:100 kg/hectare. Apply all Phosphorus and half Potassium at transplanting. Side-dress Nitrogen and remaining Potassium when fruits begin to set.",
        "irrigation": "Regular, even watering. Water stress followed by heavy watering causes fruit cracking. Avoid overhead watering to limit leaf moisture and fungal diseases.",
        "pests": {
            "tomato fruit borer": {
                "symptoms": "Holes bored in tomato fruits with the caterpillar often seen half inside the fruit.",
                "treatment": "Spray Emamectin Benzoate (e.g., Proclaim at 60 ml/acre) or Spinosad. Pick and destroy infested fruits."
            }
        },
        "harvest": "Harvest when fruits turn firm pinkish-red. For long-distance shipping, harvest at the breaker stage (when the blossom end just starts turning pink).",
        "regional_issues": "Extreme heat (above 38°C) in late spring causes flower drop and poor fruit color development. Use green shade nets if possible."
    },
    "onion": {
        "diseases": {
            "purple blotch": {
                "symptoms": "Small, water-soaked lesions on leaves and seed stalks that turn purple with white margins, leading to leaf drying.",
                "treatment": "Spray Mancozeb or Copper Oxychloride + Metalaxyl. Avoid high planting density."
            }
        },
        "fertilizer": "NPK ratio of 120:60:80 kg/hectare. Apply Sulfur (20 kg/acre) which is vital for onion pungency and storage life. Nitrogen should be applied within 45 days of transplanting to prevent thick necks.",
        "irrigation": "Onion is shallow-rooted. Water frequently but lightly (every 7-10 days). Stop irrigation 15 days before harvest to allow the bulbs to cure and prevent rotting.",
        "pests": {
            "thrips": {
                "symptoms": "Silvery patches or streaks on leaves, leaves curling and drying up from tips.",
                "treatment": "Spray Spinosad or Acetamiprid if population exceeds 15 thrips per plant. Avoid excessive nitrogen."
            }
        },
        "harvest": "Harvest when 50-70% of the onion tops fall over (neck break). Pull bulbs and let them dry (cure) in the shade for 3-5 days before cutting tops.",
        "regional_issues": "Poor storage facilities in Sindh lead to high post-harvest losses. Waterlogging in heavy clay soils causes bulb rot."
    }
}

def get_crop_advice(crop: str, issue: str = None) -> str:
    """
    Returns structured agricultural advice for a specific crop and optionally a specific issue.
    """
    if not crop:
        return "Please specify a crop name (e.g., wheat, rice, cotton, sugarcane, mango, tomato, onion)."

    crop_clean = crop.strip().lower()
    
    # Simple mapping/synonym matching
    if "wheat" in crop_clean or "gandum" in crop_clean:
        crop_key = "wheat"
    elif "rice" in crop_clean or "chawal" in crop_clean:
        crop_key = "rice"
    elif "cotton" in crop_clean or "kapas" in crop_clean:
        crop_key = "cotton"
    elif "sugarcane" in crop_clean or "ganna" in crop_clean or "kamad" in crop_clean:
        crop_key = "sugarcane"
    elif "mango" in crop_clean or "aam" in crop_clean:
        crop_key = "mango"
    elif "tomato" in crop_clean or "tamatar" in crop_clean:
        crop_key = "tomato"
    elif "onion" in crop_clean or "pyaz" in crop_clean:
        crop_key = "onion"
    else:
        # Check if crop exists directly
        found = None
        for key in CROP_KNOWLEDGE.keys():
            if key in crop_clean:
                found = key
                break
        if found:
            crop_key = found
        else:
            return f"AgroPilot knowledge base currently supports: Wheat, Rice, Cotton, Sugarcane, Mango, Tomato, and Onion. We will query our web search tool for '{crop}' instead."

    info = CROP_KNOWLEDGE[crop_key]
    crop_display = crop_key.capitalize()

    # If an issue or symptom is specified, try to match it with diseases or pests
    if issue:
        issue_clean = issue.strip().lower()
        
        # Check diseases
        for disease_name, disease_info in info["diseases"].items():
            if disease_name in issue_clean or any(word in issue_clean for word in disease_name.split()):
                return (
                    f"🌱 **Crop**: {crop_display}\n"
                    f"⚠️ **Likely Issue**: {disease_name.capitalize()} (Disease)\n"
                    f"🔍 **Symptoms**: {disease_info['symptoms']}\n"
                    f"✅ **Recommended Action**: {disease_info['treatment']}\n"
                    f"⏱️ **Timeline**: Act immediately upon first observation to prevent spreading."
                )

        # Check pests
        for pest_name, pest_info in info["pests"].items():
            if pest_name in issue_clean or any(word in issue_clean for word in pest_name.split()):
                return (
                    f"🌱 **Crop**: {crop_display}\n"
                    f"⚠️ **Likely Issue**: {pest_name.capitalize()} (Pest Infestation)\n"
                    f"🔍 **Symptoms**: {pest_info['symptoms']}\n"
                    f"✅ **Recommended Action**: {pest_info['treatment']}\n"
                    f"⏱️ **Timeline**: Monitor daily. Apply treatment when population exceeds economic threshold levels."
                )

    # General overview if no specific disease/pest matched or specified
    return (
        f"🌱 **Crop**: {crop_display} Overview\n"
        f"🧪 **Recommended Fertilizer**: {info['fertilizer']}\n\n"
        f"💧 **Irrigation Schedule**: {info['irrigation']}\n\n"
        f"🌾 **Harvest Indicators**: {info['harvest']}\n\n"
        f"⚠️ **Common Regional Issues (Sindh/Punjab)**: {info['regional_issues']}\n\n"
        f"🏥 **Known Diseases**: {', '.join(info['diseases'].keys()).title()}\n"
        f"🐛 **Known Pests**: {', '.join(info['pests'].keys()).title()}"
    )
