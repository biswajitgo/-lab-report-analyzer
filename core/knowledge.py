LAB_KB = {
    "HEMOGLOBIN": {
        "low_meaning": "Low hemoglobin can indicate anemia (low oxygen-carrying capacity).",
        "high_meaning": "High hemoglobin can be seen with dehydration, smoking, living at high altitude, or some medical conditions.",
        "low_causes": [
            "Iron deficiency (common)",
            "Vitamin B12 / folate deficiency",
            "Blood loss (heavy periods, GI bleed)",
            "Chronic illness or inflammation"
        ],
        "high_causes": [
            "Dehydration (less plasma volume)",
            "Smoking",
            "High altitude",
            "Some lung/heart conditions (needs clinical correlation)"
        ],
        "diet_veg": [
            "Iron-rich: palak/spinach, amaranth (chaulai), lentils/dals, rajma, kala chana, soy, sesame (til), pumpkin seeds",
            "Add Vitamin C with meals: amla, lemon, guava, orange, tomato (helps iron absorption)",
            "Avoid tea/coffee 1–2 hours around iron-rich meals (reduces absorption)"
        ],
        "diet_nonveg": [
            "Eggs, fish, chicken (moderate iron), red meat/liver (high iron; if you consume)",
            "Add Vitamin C foods with meals to improve absorption",
            "Avoid tea/coffee immediately with meals"
        ],
        "lifestyle": [
            "If fatigue/dizziness/shortness of breath occurs, consult a clinician",
            "Doctor may suggest ferritin/iron studies, B12/folate depending on pattern"
        ],
        "when_to_seek_help": [
            "Very low Hb, chest pain, fainting, severe breathlessness → urgent medical care"
        ]
    },

    "VITAMIN D": {
        "low_meaning": "Low Vitamin D is common and may affect bone/muscle health and immunity.",
        "high_meaning": "High Vitamin D is usually due to excess supplementation and can be harmful.",
        "low_causes": [
            "Low sunlight exposure (indoor lifestyle)",
            "Low dietary intake (few natural sources)",
            "Malabsorption issues (less common)"
        ],
        "high_causes": [
            "Excess Vitamin D supplements (overuse)"
        ],
        "diet_veg": [
            "Fortified milk/curd (if available), fortified foods",
            "Mushrooms exposed to sunlight (some vitamin D)"
        ],
        "diet_nonveg": [
            "Egg yolk, fatty fish (sardine/salmon), fish liver oil (if used)",
            "Fortified milk/foods"
        ],
        "lifestyle": [
            "Regular sunlight exposure can help (timing depends on skin tone and region)",
            "Supplementation should be doctor-guided (avoid self-prescribing high doses)"
        ],
        "when_to_seek_help": [
            "If very low with bone pain/weakness, discuss with a clinician"
        ]
    },

    "VITAMIN B12": {
        "low_meaning": "Low B12 can cause anemia and nerve-related symptoms (tingling, numbness).",
        "high_meaning": "High B12 is often due to supplements; interpretation depends on context.",
        "low_causes": [
            "Low intake (common in vegetarian diets)",
            "Absorption issues (gastritis, certain medicines, gut conditions)"
        ],
        "high_causes": [
            "Recent supplementation/injections"
        ],
        "diet_veg": [
            "Milk, curd, paneer, cheese (if you consume dairy)",
            "Fortified cereals/foods (check label for B12)"
        ],
        "diet_nonveg": [
            "Eggs, fish, chicken, meat (good B12 sources)",
            "Dairy also helps"
        ],
        "lifestyle": [
            "If you have tingling/numbness, memory issues, severe fatigue → consult clinician",
            "Doctor may check CBC/MCV + folate depending on case"
        ],
        "when_to_seek_help": [
            "Neurological symptoms (tingling/numbness, balance issues) → medical consultation"
        ]
    },

    "TSH": {
        "low_meaning": "Low TSH can be seen in hyperthyroid patterns (needs thyroid panel correlation).",
        "high_meaning": "High TSH can be seen in hypothyroid patterns (needs clinical correlation).",
        "low_causes": ["Possible hyperthyroid pattern", "Thyroid medication dose may be high (if taking)"],
        "high_causes": ["Possible hypothyroid pattern", "Thyroid autoimmune conditions (common cause)"],
        "diet_veg": [
            "General balanced diet; thyroid issues are not usually fixed by one food",
            "If hypothyroid suspected, discuss with clinician—treatment is typically medical"
        ],
        "diet_nonveg": [
            "General balanced diet; discuss with clinician for proper management"
        ],
        "lifestyle": [
            "Follow up with Free T4/Free T3 if advised",
            "Do not start/stop thyroid medication without medical advice"
        ],
        "when_to_seek_help": [
            "Palpitations, severe weight change, tremors, extreme fatigue → consult clinician"
        ]
    },

    "FASTING GLUCOSE": {
        "low_meaning": "Low fasting glucose can cause symptoms like sweating, shakiness (hypoglycemia).",
        "high_meaning": "High fasting glucose can suggest prediabetes/diabetes risk depending on levels and repeat testing.",
        "low_causes": ["Long fasting, excess diabetes medication (if diabetic), other causes"],
        "high_causes": ["Insulin resistance, stress, illness, diet pattern; needs confirmation"],
        "diet_veg": [
            "Prefer high-fiber meals: dals, legumes, vegetables, whole grains (portion control)",
            "Reduce sugary drinks, sweets, refined flour snacks"
        ],
        "diet_nonveg": [
            "Add lean protein (eggs/fish/chicken) + vegetables; reduce sugary/refined carbs"
        ],
        "lifestyle": [
            "Regular exercise + weight management helps insulin sensitivity",
            "Consider HbA1c for longer-term picture (doctor-guided)"
        ],
        "when_to_seek_help": [
            "Very high readings with symptoms (excess thirst/urination, confusion) → medical care"
        ]
    },

    "LDL CHOLESTEROL": {
        "low_meaning": "Low LDL is usually not a concern unless context suggests otherwise.",
        "high_meaning": "High LDL is a cardiovascular risk factor; targets depend on risk profile.",
        "low_causes": ["Often not clinically significant"],
        "high_causes": ["Diet high in saturated/trans fats, genetics, low activity, thyroid issues"],
        "diet_veg": [
            "Increase soluble fiber: oats/dalia, barley, beans, fruits/veg",
            "Use oils in moderation; reduce fried foods, bakery items, vanaspati",
            "Nuts (small portions): almonds/walnuts"
        ],
        "diet_nonveg": [
            "Prefer fish/lean meats; limit red/processed meats",
            "Reduce fried foods, high-fat dairy, bakery items"
        ],
        "lifestyle": [
            "Regular exercise; weight management",
            "If LDL high + other risks, discuss with clinician"
        ],
        "when_to_seek_help": [
            "If you have chest pain/breathlessness → urgent medical evaluation"
        ]
    },
    "TOTAL CHOLESTEROL": {
    "low_meaning": "Low total cholesterol is usually not a concern unless context suggests otherwise.",
    "high_meaning": "High total cholesterol can increase cardiovascular risk depending on LDL/HDL and risk factors.",
    "low_causes": [],
    "high_causes": ["Diet, genetics, low activity, thyroid issues (sometimes)"],
    "diet_veg": [
        "Increase fiber: oats/dalia, barley, fruits/veg, beans/legumes",
        "Reduce fried snacks, bakery items, vanaspati, excess ghee/butter",
        "Prefer home-cooked meals; control portions"
    ],
    "diet_nonveg": [
        "Prefer fish/lean meats; limit red/processed meats",
        "Reduce fried foods and high-fat dairy; add vegetables + fiber"
    ],
    "lifestyle": ["Exercise most days; weight management"],
    "when_to_seek_help": []
},

"HDL CHOLESTEROL": {
    "low_meaning": "Low HDL can increase heart risk; lifestyle changes often help.",
    "high_meaning": "High HDL is usually protective (depends on context).",
    "low_causes": ["Low activity, high refined carbs, smoking, genetics"],
    "high_causes": [],
    "diet_veg": [
        "Add healthy fats in moderation: peanuts, almonds, walnuts, seeds",
        "Use oils in moderation; avoid trans fats (bakery/fried/packaged)",
        "Reduce refined carbs/sugary foods"
    ],
    "diet_nonveg": [
        "Add fish (if you eat), nuts/seeds; avoid trans fats and excess fried food"
    ],
    "lifestyle": ["Regular brisk walking/strength training helps raise HDL"],
    "when_to_seek_help": []
},

"TRIGLYCERIDES": {
    "low_meaning": "Low triglycerides are usually not a concern.",
    "high_meaning": "High triglycerides are often linked to excess sugar/refined carbs, alcohol, and inactivity.",
    "low_causes": [],
    "high_causes": ["High sugar/refined carbs, alcohol, overweight, diabetes risk"],
    "diet_veg": [
        "Cut sugary drinks, मिठाई, bakery, refined flour snacks",
        "Choose high-fiber carbs (whole grains) with portion control",
        "Add protein: dals/legumes; add vegetables"
    ],
    "diet_nonveg": [
        "Reduce sugar/refined carbs; add lean protein (egg/fish/chicken) + vegetables",
        "Limit alcohol (if applicable)"
    ],
    "lifestyle": ["Exercise + weight loss usually reduces TG"],
    "when_to_seek_help": []
},
}