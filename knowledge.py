"""Static tips, education topics, and visit-doctor notes. No diagnosis."""

DISCLAIMER = (
    "Sushruta Bot is a learning helper, not a doctor. "
    "It only shares general care tips and warning signs. "
    "If you think it is an emergency, call local emergency services now."
)

# Topic buttons shown in chat
CHAT_TOPICS = [
    {"id": "fever", "label": "Fever"},
    {"id": "cough", "label": "Cough / cold"},
    {"id": "tummy", "label": "Tummy pain"},
    {"id": "cut", "label": "Cut or scrape"},
    {"id": "headache", "label": "Headache"},
    {"id": "tired", "label": "Tired / sleep"},
]

# Keyword lists for free-text matching
KEYWORD_MAP = {
    "fever": ["fever", "temperature", "hot", "burning up", "chills"],
    "cough": ["cough", "cold", "sneeze", "runny nose", "sore throat", "sniffle"],
    "tummy": ["tummy", "stomach", "belly", "vomit", "vomiting", "diarrhea", "diarrhoea", "nausea", "puke"],
    "cut": ["cut", "scrape", "bleed", "bleeding", "wound", "scratch", "fall"],
    "headache": ["headache", "head hurt", "head pain", "migraine"],
    "tired": ["tired", "sleepy", "sleep", "fatigue", "weak"],
}

# General care + red flags only
REPLIES = {
    "fever": {
        "tips": [
            "Rest and drink water or ORS in small sips.",
            "Wear light clothes. Keep the room airy.",
            "A parent can check temperature with a thermometer.",
            "Do not give any medicine unless a doctor or pharmacist has advised it for this child.",
        ],
        "red_flags": [
            "Baby under 3 months with fever",
            "Fever lasting more than 3 days",
            "Very sleepy, hard to wake, stiff neck, or rash",
            "Trouble breathing or seizures",
        ],
    },
    "cough": {
        "tips": [
            "Sip warm water. Rest the voice.",
            "Keep the child away from smoke and dust.",
            "Wash hands often so germs spread less.",
            "Honey is sometimes used for cough in children over 1 year — ask a parent/doctor first.",
        ],
        "red_flags": [
            "Fast or noisy breathing, or lips looking blue",
            "Cannot drink or is getting very tired",
            "Cough with high fever for many days",
            "Wheeze in a child with known breathing problems that is getting worse",
        ],
    },
    "tummy": {
        "tips": [
            "Offer small sips of water or ORS.",
            "Bland food later if the child wants to eat (rice, banana, toast).",
            "Wash hands after toilet visits.",
            "A warm (not hot) cloth on the tummy may feel soothing.",
        ],
        "red_flags": [
            "Blood in vomit or stool",
            "Severe pain, swollen belly, or pain after an injury",
            "Cannot keep fluids down, dry mouth, no tears, very little urine",
            "Green vomit or pain that wakes the child at night and does not ease",
        ],
    },
    "cut": {
        "tips": [
            "Wash hands, then rinse the cut with clean water.",
            "Press with a clean cloth if it is bleeding.",
            "Cover with a clean bandage.",
            "Watch for redness, swelling, or pus over the next days.",
        ],
        "red_flags": [
            "Bleeding that does not stop after 10 minutes of firm pressure",
            "Deep cut, gaping wound, or something stuck in it",
            "Bite from an animal, or wound from a dirty rusty object",
            "Child feels dizzy, or the injury is to the head/eye",
        ],
    },
    "headache": {
        "tips": [
            "Rest in a quiet, dim room.",
            "Drink water. Skipping meals can make the head feel worse.",
            "A parent can place a cool cloth on the forehead.",
            "Limit screens for a while.",
        ],
        "red_flags": [
            "Sudden very severe headache",
            "Headache with fever, stiff neck, rash, or confusion",
            "Headache after a bang to the head, vomiting, or unequal pupils",
            "Headache that keeps coming back or is getting worse",
        ],
    },
    "tired": {
        "tips": [
            "Most children this age need about 9–12 hours of sleep.",
            "Same bedtime and wake time help the body clock.",
            "No screens in the last hour before bed if possible.",
            "Outdoor play in daylight often helps sleep at night.",
        ],
        "red_flags": [
            "Sudden extreme sleepiness or hard to wake",
            "Tiredness with fever, breathing trouble, or not eating/drinking",
            "Fainting, or looking very pale with no energy",
            "Tiredness lasting many weeks — a parent should ask a doctor",
        ],
    },
}

LEARN_TOPICS = [
    {
        "id": "hygiene",
        "title": "Clean hands, fewer germs",
        "points": [
            "Wash with soap for about 20 seconds: before food and after toilet.",
            "Cover coughs with the elbow, not the hands.",
            "Keep nails short and avoid putting dirty fingers in the mouth.",
        ],
    },
    {
        "id": "nutrition",
        "title": "Food that helps you grow",
        "points": [
            "Eat a mix: grains, dal/beans, veggies, fruit, and some milk or curd if you can.",
            "Drink water through the day. Limit sugary drinks.",
            "If the child has a food allergy, that food must stay off the plate.",
        ],
    },
    {
        "id": "first_aid",
        "title": "Simple first aid",
        "points": [
            "Cuts: rinse, press, cover. Tell a grown-up.",
            "Nose bleed: sit up, pinch the soft part of the nose for 10 minutes.",
            "Never put toothpaste, mud, or random cream on a burn — cool water and a grown-up.",
        ],
    },
    {
        "id": "sleep_play",
        "title": "Sleep and play",
        "points": [
            "Play and move every day. Sitting all day is tiring in a different way.",
            "A calm bedtime routine (story, dim lights) works better than late screens.",
            "Tell a parent if sleep suddenly changes a lot.",
        ],
    },
]

# Extra notes a parent can copy into the child's visit_notes field
SAMPLE_VISIT_NOTES = [
    "Fever more than 3 days — see a doctor.",
    "Breathing looks hard or fast — urgent care.",
    "Known allergy: keep the trigger away and carry any prescribed plan.",
]
