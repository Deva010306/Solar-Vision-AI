"""
Solar Vision AI — Per-Defect Solutions & Diagnostics Database
Each entry maps a class label to a rich diagnostic card.
"""

SOLUTIONS = {
    "Clean": {
        "icon": "check_circle",
        "status": "Operational",
        "severity": "None",
        "severity_color": "#4ade80",
        "headline": "Panel is in excellent condition",
        "cause": "No defects detected. The panel surface is clear and unobstructed.",
        "performance_impact": "0% — Full power output expected",
        "working": True,
        "urgency": "No action required",
        "actions": [
            "Continue scheduled maintenance inspections every 6 months",
            "Monitor output via your inverter dashboard",
            "Document this baseline reading for future comparison",
        ],
        "pro_tip": "Clean panels perform up to 25% better than dusty/soiled ones. Keep up the maintenance schedule!",
    },

    "Bird-drop": {
        "icon": "pest_control",
        "status": "Minor Soiling",
        "severity": "Low",
        "severity_color": "#22c55e",
        "headline": "Bird droppings detected on panel surface",
        "cause": (
            "Bird droppings create 'hot spots' by blocking sunlight on individual cells. "
            "Even small deposits cause disproportionate energy loss due to the series circuit design of panels."
        ),
        "performance_impact": "5–15% power loss (varies with coverage area)",
        "working": True,
        "urgency": "Clean within 1–2 weeks",
        "actions": [
            "Rinse panel gently with lukewarm water using a soft cloth or sponge — avoid abrasive materials",
            "Use a mild non-abrasive soap solution for dried deposits; never use high-pressure jets",
            "Clean early morning or evening when panels are cool to prevent thermal shock",
            "Install physical bird deterrents (spikes, wires, or ultrasonic repellers) near mounting rails",
            "Consider anti-soiling nano-coatings for long-term prevention",
        ],
        "pro_tip": "Bird droppings are acidic and can etch glass over time if left uncleaned for months. Act promptly!",
    },

    "Dusty": {
        "icon": "blur_on",
        "status": "Surface Soiling",
        "severity": "Low",
        "severity_color": "#22c55e",
        "headline": "Dust accumulation reducing light absorption",
        "cause": (
            "Particulate matter (dust, pollen, sand) settles on the glass surface and "
            "forms a diffusion layer that scatters incoming solar radiation, reducing photon absorption."
        ),
        "performance_impact": "3–25% power loss depending on dust density and local air quality",
        "working": True,
        "urgency": "Schedule cleaning within 2–4 weeks",
        "actions": [
            "Clean with deionised or distilled water to avoid mineral deposit streaking",
            "Use a soft microfibre cloth or squeegee — no steel wool or abrasives",
            "Clean during early morning hours to utilise natural dew and avoid thermal stress",
            "For large installations, consider automated robotic cleaners or sprinkler systems",
            "If near industrial areas or high-pollen regions, increase cleaning frequency to monthly",
        ],
        "pro_tip": "A 1mm layer of dust can cut output by 10–15%. Establish a cleaning schedule based on your local environment.",
    },

    "Electrical-damage": {
        "icon": "bolt",
        "status": "Critical — Not Working",
        "severity": "High",
        "severity_color": "#15803d",
        "headline": "Electrical damage detected — panel may be non-functional",
        "cause": (
            "Electrical damage includes PID (Potential Induced Degradation), micro-cracks from lightning/surge, "
            "delamination of cell interconnects, or failed bypass diodes. Visible signs include burn marks, "
            "discolouration, or arcing damage on the cell surface."
        ),
        "performance_impact": "30–100% power loss — panel may be completely offline",
        "working": False,
        "urgency": "⚠️ Immediate action required — safety risk",
        "actions": [
            "DO NOT attempt DIY repairs — electrical damage poses fire and electrocution risk",
            "Isolate the affected panel from the array immediately by switching off the relevant string",
            "Contact a certified solar technician or your installer for on-site inspection",
            "Request an EL (Electroluminescence) imaging test to map the extent of cell damage",
            "Check inverter error logs for fault codes (PID, ground fault, arc fault) for diagnostics",
            "File a warranty claim if panel is under manufacturer warranty (most cover 25 years for output)",
            "If beyond warranty, assess cost of panel replacement vs repair — replacement is usually more cost-effective",
        ],
        "pro_tip": "Install surge protectors and DC arc-fault circuit interrupters (AFCI) to prevent future electrical damage.",
    },

    "Physical-Damage": {
        "icon": "broken_image",
        "status": "Severe — Reduced/Non-functional",
        "severity": "High",
        "severity_color": "#15803d",
        "headline": "Physical damage detected — structural integrity compromised",
        "cause": (
            "Physical damage includes cracked or shattered glass, dented frames, cell delamination from "
            "hailstorms, falling debris, vandalism, or improper installation. Cracks propagate over time "
            "and lead to moisture ingress and rapid performance degradation."
        ),
        "performance_impact": "20–100% power loss — depends on crack severity and location",
        "working": False,
        "urgency": "⚠️ Immediate assessment required",
        "actions": [
            "Visually inspect for shattered glass, exposed wiring, or water ingress — do not touch with bare hands",
            "Isolate the damaged panel from the string circuit immediately for safety",
            "Document damage with photographs for insurance and warranty claims",
            "Contact your installer and insurance provider — hail/storm damage is typically covered",
            "Request a thermal imaging (IR) inspection to identify hidden cell fractures",
            "Do not attempt to seal cracks with adhesive tape — this is temporary and degrades further",
            "Panel replacement is the only long-term fix for physical damage",
        ],
        "pro_tip": "Consider installing hail-resistant tempered glass panels (IEC 61215 hail test rated) for future installations.",
    },

    "Snow-Covered": {
        "icon": "ac_unit",
        "status": "Temporarily Offline",
        "severity": "Medium",
        "severity_color": "#16a34a",
        "headline": "Snow coverage blocking solar absorption",
        "cause": (
            "Snow accumulation on panel surface blocks sunlight entirely. "
            "Unlike dust, snow can self-clear as panels warm up from partial sunlight, "
            "but thick accumulations require manual intervention."
        ),
        "performance_impact": "50–100% power loss while covered (typically temporary)",
        "working": False,
        "urgency": "Clear within 24–48 hours for optimal yield",
        "actions": [
            "Use a soft-bristle snow rake with a non-abrasive rubber edge — start from the bottom and sweep upward",
            "Never use hard tools, ice picks, or metal scrapers — these will scratch the glass",
            "Do not pour hot water on panels — rapid thermal change can crack glass",
            "Allow thin snow layers to self-clear; panels generate heat that melts snow from underneath",
            "Consider installing panels at a steeper tilt angle (>30°) to promote natural snow shedding",
            "Apply hydrophobic anti-icing coatings annually before winter season",
        ],
        "pro_tip": "In snowy climates, tilting panels to 40–45° significantly improves self-clearing and can recover 15–20% of winter yield.",
    },
}
