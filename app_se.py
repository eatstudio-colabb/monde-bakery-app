import streamlit as st

st.set_page_config(
    page_title="Baking Calculator" if st.session_state.get("language", "English") == "English" else "Bakkalkylator",
    layout="wide",
)

# --- ANPASSAD CSS ---
st.markdown("""
    <style>
    @import url("https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500&display=swap");

    .martino-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
        container-type: inline-size;
    }

    .martino-header h1 {
        margin: 0;
        padding: 0;
        color: #C5A46D;
        font-family: "Playfair Display", Georgia, serif;
        font-weight: 500;
        font-size: clamp(1.5rem, 6cqi, 2.75rem);
        line-height: 1.15;
        overflow-wrap: anywhere;
    }

    .martino-header img {
        flex: 0 0 auto;
     width: clamp(4.5rem, 23cqi, 9.5rem);
        height: auto;
    }
    
    /* Recepttext (tunnare stil) */
    .stMarkdown p, .stMarkdown li, [data-testid="stExpanderDetails"] p {
        font-weight: 300 !important;
    }
    
    /* Sidomeny styling */
    div[data-testid="stSidebar"] div[data-testid="stExpander"] {
        border: 2px solid #0066CC;
        border-radius: 10px;
        background-color: #0066CC;
    }
    
    div[data-testid="stSidebar"] .st-emotion-cache-p4mowd {
        color: white !important;
        font-weight: 600 !important;
        text-transform: uppercase;
    }
    
    div[data-testid="stSidebar"] [data-testid="stExpanderDetails"] {
        background-color: white;
        color: black;
        border-radius: 0 0 8px 8px;
        padding: 15px;
    }
    </style>
    """, unsafe_allow_html=True)


# --- RECEPTDATABAS ---
recipes = {
    "Svenska Kanelbullar": {
        "ingredients": {
            "Deg: Vetemjöl": 0.3350, "Deg: Mjölk": 0.2577, "Deg: Surdeg": 0.1289,
            "Deg: Kallt smör (sist)": 0.0805, "Deg: Socker": 0.0548, "Deg: Kardemumma": 0.0064,
            "Deg: Salt": 0.0045, "Fyllning: Smör": 0.0967, "Fyllning: Socker": 0.0290, "Fyllning: Kanel": 0.0064
        },
        "hydration": 50, "default_weight": 129, "bake_temp": "175–200°C", "bake_time": "15–20 min", "finish": "Äggstrykning & Pärlsocker",
        "instructions": """
        1. **Förberedelse & Autolys:** Blanda kall mjölk, nystött kardemumma, socker and vetemjöl. Kör maskinen på låg hastighet i ca 3 minuter. Låt vila i 30–60 minuter.
        2. **Blandning:** Tillsätt aktiv surdeg. Knåda i 8–10 minuter tills degen släpper från kanterna.
        3. **Fettemulsion:** Tillsätt salt och mata in **kallt tärnat smör** lite i taget under knådning (ca 5–8 min). Kör till godkänt fönstertest.
        4. **Bulk:** Vila 3–4 timmar. Gör en "stretch and fold" efter 60 minuter.
        5. **Formning:** Kavla, bred på fyllning, gör knutar. Kalljäs i kyl 12–14h.
        6. **Bakning:** Pensla med ägg och pärlsocker. Baka till innertemp 92–94°C.
        """,
        "pro_tips": "Att tillsätta smöret kallt och sist ger en betydligt luftigare bulle."
    },
    "Focaccia med Surdeg": {
        "ingredients": {
            "Vetemjöl Special": 0.4655, "Vatten": 0.3292, "Surdegsgrund": 0.1587, 
            "Salt": 0.0132, "Torrjäst": 0.0001
        },
        "hydration": 75, "default_weight": 800, "bake_temp": "245°C", "bake_time": "25-30 min", "finish": "Olivolja, flingsalt och färsk rosmarin före gräddning",
        "instructions": """
        1. **Mix:** Blanda mjöl, vatten, surdeg och jäst. Låt vila i 20 minuter.
        2. **Knådning:** Tillsätt saltet och knåda tills degen är elastisk.
        3. **Bulk:** Utför 4 set "Coil Folds" var 30:e minut.
        4. **Plåt:** Lägg degen på plåten och sträck försiktigt ut den.
        5. **Kalljäsning:** 12–18 timmar i kyl.
        6. **Slutjäsning:** Ta ut plåten cirka 2 timmar före gräddning och låt degen jäsa klart på plåten.
        7. **Topping:** Ringla olivolja över den färdigjästa degen. Tryck sedan ner fingertopparna så att oljan samlas i groparna. Strö över flingsalt och färsk rosmarin.
        8. **Gräddning:** Grädda i 245 °C i 25–30 minuter, tills focaccian är gyllene.
        """,
        "pro_tips": "Tryck hålen ordentligt så att oljan kapslas in, det ger de karaktäristiska saftiga groparna."
    },
    "Surdegsbröd med Valnötter": {
        "ingredients": {
            "Vetemjöl Special": 0.3971, "Rågmjöl": 0.0394, "Surdegsgrund": 0.1765, 
            "Vatten": 0.3088, "Salt": 0.0132, "Valnötter": 0.0650, "Torrjäst": 0.0001
        },
        "hydration": 70, "default_weight": 800, "bake_temp": "245°C", "bake_time": "30-35 min", "finish": "15s Ånga",
        "instructions": """
        1. **Rostning:** Rosta valnötter i 180°C i 8 min. Låt svalna.
        2. **Autolys:** Mjöl och vatten i 60 min.
        3. **Mix:** Tillsätt surdeg, jäst och salt. Knåda 8–10 min.
        4. **Vikning:** Vid första "Stretch & Fold", vik in valnötterna.
        5. **Formning:** Totalt 3 vikningar. Forma spänstigt och lägg i jäskorg.
        6. **Kalljäsning:** 12–14 timmar i kyl.
        7. **Bakning:** Snitta och baka med mycket ånga de första 10 minuterna.
        """,
        "pro_tips": "Rostade valnötter ger hela inkråmet en nötig doft."
    },
    "Monde Multi Grain": {
        "ingredients": {
            "Vetemjöl Special": 0.2947, "Fullkornsvete": 0.0810, "Rågmjöl": 0.0357,
            "Vatten": 0.3051, "Surdegsgrund": 0.1620, "Salt": 0.0162, "Fröblandning": 0.1052
        },
        "hydration": 72, "default_weight": 1000, "bake_temp": "245°C", "bake_time": "45 min", "finish": "Ånga",
        "instructions": """
        1. **Skållning:** Blötlägg frön i kokande vatten i 1h. Sila noga.
        2. **Deg:** Blanda mjöl/vatten. Autolys 45 min.
        3. **Mix:** Tillsätt surdeg och salt. Knåda 10 min. Vik in fröna på låg fart.
        4. **Bulk:** 4 timmar med vikningar var 45:e min.
        5. **Kalljäsning:** Forma och kyl i 12–16 timmar.
        6. **Bakning:** Baka direkt från kyl med mycket ånga. Innertemp 98°C.
        """,
        "pro_tips": "Skållningen ser till att fröna inte stjäl fukt från degen."
    },
    "Artisan Fullkornsvete": {
        "ingredients": {
            "Fullkornsvete": 0.3500, "Vetemjöl Special": 0.1000, "Vatten": 0.3500, 
            "Surdegsgrund": 0.1800, "Salt": 0.0120, "Honung/Malt": 0.0080
        },
        "hydration": 80, "default_weight": 850, "bake_temp": "240°C", "bake_time": "40 min", "finish": "Mjölad yta",
        "instructions": """
        1. **Autolys:** Mjöl, vatten och honung i 2–3 timmar (viktigt för kliet).
        2. **Blandning:** Tillsätt surdeg och salt. Knåda 12 min.
        3. **Struktur:** Vik var 30:e minut (totalt 4 gånger).
        4. **Formning:** Forma batard med hög spänning.
        5. **Kalljäsning:** 15 timmar i kyl.
        6. **Bakning:** Snitta djupt. Baka tills skorpan är djupt mörkbrun.
        """,
        "pro_tips": "Honung hjälper jästen och ger fullkornet en fin färg."
    },
    "Artisan French Levain": {
        "ingredients": {
            "Vetemjöl Special": 0.4500, "Vatten": 0.3150, "Surdegsgrund": 0.1350, 
            "Salt": 0.0090, "Torrjäst": 0.0001
        },
        "hydration": 70, "default_weight": 850, "bake_temp": "250°C", "bake_time": "35-40 min", "finish": "Ånga",
        "instructions": """
        1. **Autolys:** Mjöl, vatten och surdeg i 60 min.
        2. **Mix:** Knåda in salt och jäst till silkeslen deg.
        3. **Bulk:** 3 timmar med 3 set vikningar.
        4. **Bench rest:** Forma bollar, vila på bänk 20 min.
        5. **Shape:** Forma till batarder. Kalljäs 12 timmar.
        6. **Baka:** Snitta 45°. Baka med kraftig ånga.
        """,
        "pro_tips": "Bench rest gör formningen mycket enklare."
    },
    "Surdegs-Ciabatta": {
        "ingredients": {
            "Vetemjöl Special": 0.5389, "Surdegsgrund": 0.1796, "Vatten": 0.2695, "Salt": 0.0120, "Torrjäst": 0.0001
        },
        "hydration": 82, "default_weight": 300, "bake_temp": "245°C", "bake_time": "25 min", "finish": "Mjölad yta",
        "instructions": """
        1. **Knådning:** Knåda länge (15 min) tills degen släpper från bunken trots hög vätska.
        2. **Struktur:** Vik degen (Coil Fold) var 30:e min 4 gånger i en oljad låda.
        3. **Alternativ Jäsning:** Det går också utmärkt att kalljäsa degen 12–14 timmar i bulk och därefter placera ut degen på ett mjölat bord för hantering.
        4. **Dela:** Stjälp upp på mjölat bord. Skär försiktigt ut rektanglar.
        5. **Jäs:** Vila 45 min under duk.
        6. **Baka:** Skjut in i het ugn. Ingen snittning.
        """,
        "pro_tips": "Tryck aldrig ut luften ur en ciabatta-deg."
    },
    "Baguette med Poolish": {
        "ingredients": {
            "Vetemjöl": 0.4834, "Vatten": 0.2417, "Poolish": 0.2660, "Salt": 0.0088, "Torrjäst": 0.0001
        },
        "hydration": 68, "default_weight": 350, "bake_temp": "245°C", "bake_time": "22 min", "finish": "Kraftig Ånga",
        "instructions": """
        1. **Poolish:** Blanda hälften av mjöl/vatten/jäst 12 timmar innan.
        2. **Mix:** Knåda ihop allt i 10 min. Vila 90 min.
        3. **Shape:** Dela 350g bitar. Rulla cylindrar. Vila 15 min. Rulla ut till baguetter.
        4. **Couché:** Jäs i linneduk 60–90 min.
        5. **Baka:** Snitta 5 omlott-snitt. Baka med max ånga.
        """,
        "pro_tips": "Snitten ska ligga nästan parallellt med baguetten."
    }
}

# --- KONTROLLERADE RECEPTBERÄKNINGAR ---
# Fördegarna i dessa recept antas innehålla lika vikt mjöl och vatten.
# Salt är bagarprocent av ALLT mjöl, inte procent av degvikten.
FLOUR_KEYS = {"Vetemjöl", "Vetemjöl Special", "Rågmjöl", "Fullkornsvete", "Deg: Vetemjöl"}
PREFERMENT_KEYS = {"Surdeg", "Surdegsgrund", "Poolish", "Deg: Surdeg"}
BREAD_NAMES = set(recipes) - {"Svenska Kanelbullar"}


def flour_and_water(ingredients):
    preferment = sum(v for k, v in ingredients.items() if k in PREFERMENT_KEYS)
    flour = sum(v for k, v in ingredients.items() if k in FLOUR_KEYS) + preferment / 2
    water = ingredients.get("Vatten", 0) + preferment / 2
    return flour, water


def prepare_recipe(name, source):
    result = dict(source)
    ingredients = dict(source["ingredients"])
    flour, water = flour_and_water(ingredients)
    if name in BREAD_NAMES:
        ingredients["Salt"] = flour * 0.02
    # Normalisera ALLA ingredienser efter saltjusteringen så batchvikten stämmer.
    total = sum(ingredients.values())
    if total <= 0 or any(v < 0 for v in ingredients.values()):
        raise ValueError("Ingrediensvikterna måste vara positiva.")
    result["ingredients"] = {k: v / total for k, v in ingredients.items()}
    # Mjölk/smör kräver en annan vattenberäkning; visa ingen falsk procentsats.
    result["hydration"] = 100 * water / flour if name in BREAD_NAMES else None
    return result


def batch_weights(recipe, total_kg):
    if total_kg <= 0:
        raise ValueError("Batchvikten måste vara större än noll.")
    return {k: total_kg * v for k, v in recipe["ingredients"].items()}


# The recipe keys and ingredient weights are shared by both languages.
ENGLISH_RECIPES = {
    "Svenska Kanelbullar": {
        "name": "Swedish Cinnamon Buns",
        "instructions": """
        1. **Mix and rest.** Combine the cold milk, freshly ground cardamom, sugar and flour. Mix on low speed for about 3 minutes, then rest for 30–60 minutes.
        2. **Knead.** Add the active sourdough starter. Knead for 8–10 minutes, until the dough pulls away from the sides of the bowl.
        3. **Add the butter.** Add the salt, then work in the cold, diced butter a little at a time over 5–8 minutes. Knead until the dough passes the windowpane test.
        4. **Bulk fermentation.** Leave the dough to rise for 3–4 hours. Give it one set of stretch-and-folds after 60 minutes.
        5. **Shape.** Roll out the dough, spread with the filling and shape into knots. Refrigerate for 12–14 hours.
        6. **Bake.** Brush with beaten egg and sprinkle with pearl sugar. Bake until the centre reaches 92–94 °C.
        """,
        "pro_tips": "Add the butter cold, after the dough has developed strength. This gives the buns a lighter crumb.",
        "finish": "Egg wash and pearl sugar",
    },
    "Focaccia med Surdeg": {
        "name": "Sourdough Focaccia",
        "instructions": """
        1. **Mix.** Combine the flour, water, sourdough starter and yeast. Let the dough rest for 20 minutes.
        2. **Knead.** Add the salt and knead until the dough is elastic.
        3. **Fold.** Give the dough four sets of coil folds, 30 minutes apart.
        4. **Transfer to the tray.** Place the dough on the baking tray and gently stretch it out.
        5. **Cold proof.** Refrigerate on the tray for 12–18 hours.
        6. **Final proof.** Take the tray out of the fridge about 2 hours before baking. Let the dough finish rising on the tray.
        7. **Top.** Once the dough has fully risen, drizzle it with olive oil. Press your fingertips into the dough so the oil pools in the dimples. Sprinkle with flaky sea salt and fresh rosemary.
        8. **Bake.** Bake at 245 °C for 25–30 minutes, until golden.
        """,
        "pro_tips": "Press deep dimples into the fully risen dough so each one catches a little olive oil.",
        "finish": "Olive oil, flaky sea salt and fresh rosemary before baking",
    },
    "Surdegsbröd med Valnötter": {
        "name": "Walnut Sourdough",
        "instructions": """
        1. **Toast the walnuts.** Toast at 180 °C for 8 minutes and leave to cool.
        2. **Autolyse.** Mix the flour and water and rest for 60 minutes.
        3. **Mix.** Add the starter, yeast and salt. Knead for 8–10 minutes.
        4. **Add the nuts.** Work the walnuts into the dough during the first stretch-and-fold.
        5. **Shape.** Complete three sets of folds in total. Shape the dough with good surface tension and place it in a proofing basket.
        6. **Cold proof.** Refrigerate for 12–14 hours.
        7. **Bake.** Score the loaf and bake with plenty of steam for the first 10 minutes.
        """,
        "pro_tips": "Toasting the walnuts brings out their aroma throughout the crumb.",
        "finish": "15 seconds of steam",
    },
    "Monde Multi Grain": {
        "name": "Monde Multigrain",
        "instructions": """
        1. **Soak the seeds.** Pour boiling water over the seeds, soak for 1 hour, then drain thoroughly.
        2. **Autolyse.** Mix the flour and water and rest for 45 minutes.
        3. **Mix.** Add the starter and salt and knead for 10 minutes. Work in the seeds on low speed.
        4. **Bulk fermentation.** Let the dough rise for 4 hours, folding every 45 minutes.
        5. **Cold proof.** Shape and refrigerate for 12–16 hours.
        6. **Bake.** Bake straight from the fridge with plenty of steam, until the centre reaches 98 °C.
        """,
        "pro_tips": "Soaking the seeds keeps them from drawing moisture out of the dough.",
        "finish": "Steam",
    },
    "Artisan Fullkornsvete": {
        "name": "Artisan Whole Wheat Bread",
        "instructions": """
        1. **Rest the dough.** Mix the flour, water and honey. Leave for 2–3 hours to give the bran time to soften.
        2. **Knead.** Add the starter and salt and knead for 12 minutes.
        3. **Fold.** Give the dough four sets of folds, 30 minutes apart.
        4. **Shape.** Shape into an oval loaf, keeping the surface taut.
        5. **Cold proof.** Refrigerate for 15 hours.
        6. **Bake.** Score deeply and bake until the crust is a deep, dark brown.
        """,
        "pro_tips": "Honey helps feed the yeast and gives the whole wheat crust a rich colour.",
        "finish": "A dusting of flour",
    },
    "Artisan French Levain": {
        "name": "Artisan French Levain",
        "instructions": """
        1. **Rest the dough.** Mix the flour, water and starter and leave for 60 minutes.
        2. **Knead.** Add the salt and yeast and knead until the dough feels silky.
        3. **Bulk fermentation.** Leave to rise for 3 hours, with three sets of folds.
        4. **Bench rest.** Preshape into rounds and rest on the work surface for 20 minutes.
        5. **Shape.** Shape into oval loaves and refrigerate for 12 hours.
        6. **Bake.** Score at a 45° angle and bake with plenty of steam.
        """,
        "pro_tips": "The bench rest lets the dough relax so it is easier to shape.",
        "finish": "Steam",
    },
    "Surdegs-Ciabatta": {
        "name": "Sourdough Ciabatta",
        "instructions": """
        1. **Knead.** Knead for about 15 minutes, until the wet dough starts to pull away from the bowl.
        2. **Fold.** Transfer to an oiled container and give the dough four sets of coil folds, 30 minutes apart.
        3. **Overnight option.** You can also refrigerate the dough in bulk for 12–14 hours before turning it out onto a floured surface.
        4. **Divide.** Turn out onto a floured work surface and gently cut into rectangles.
        5. **Proof.** Cover with a cloth and leave for 45 minutes.
        6. **Bake.** Slide the ciabatta into a hot oven without scoring.
        """,
        "pro_tips": "Handle ciabatta gently to preserve the air bubbles in the dough.",
        "finish": "A dusting of flour",
    },
    "Baguette med Poolish": {
        "name": "Poolish Baguettes",
        "instructions": """
        1. **Prepare the poolish.** Make the poolish 12 hours ahead with equal weights of flour and water and a little yeast.
        2. **Mix.** Knead the poolish with the remaining dough ingredients for 10 minutes. Leave to rise for 90 minutes.
        3. **Shape.** Divide into 350 g pieces for the standard baguettes. Preshape into short cylinders, rest for 15 minutes, then roll into baguettes.
        4. **Proof.** Leave the baguettes to rise in a floured linen couche for 60–90 minutes.
        5. **Bake.** Make five overlapping cuts along each baguette and bake with plenty of steam.
        """,
        "pro_tips": "Keep the cuts almost parallel to the length of the baguette.",
        "finish": "Plenty of steam",
    },
}

ENGLISH_INGREDIENTS = {
    "Deg: Vetemjöl": "Dough · Wheat flour",
    "Deg: Mjölk": "Dough · Milk",
    "Deg: Surdeg": "Dough · Sourdough starter",
    "Deg: Kallt smör (sist)": "Dough · Cold butter (add last)",
    "Deg: Socker": "Dough · Sugar",
    "Deg: Kardemumma": "Dough · Cardamom",
    "Deg: Salt": "Dough · Salt",
    "Fyllning: Smör": "Filling · Butter",
    "Fyllning: Socker": "Filling · Sugar",
    "Fyllning: Kanel": "Filling · Cinnamon",
    "Vetemjöl Special": "Strong bread flour",
    "Vetemjöl": "Wheat flour",
    "Rågmjöl": "Rye flour",
    "Fullkornsvete": "Whole wheat flour",
    "Vatten": "Water",
    "Surdegsgrund": "Sourdough starter",
    "Salt": "Salt",
    "Torrjäst": "Dry yeast",
    "Valnötter": "Walnuts",
    "Fröblandning": "Mixed seeds",
    "Honung/Malt": "Honey or malt",
    "Poolish": "Poolish",
}

STARTER_GUIDE_EN = """
### 1. Feeding your starter
For a routine feed, use equal weights of starter, flour and water.
* 50 g sourdough starter
* 50 g wheat flour, preferably organic or stoneground
* 50 g lukewarm water (about 25–28 °C)

### 2. How to tell when it is ready
Look for a starter that has at least doubled in volume, with bubbles across the surface and a mild, tangy, slightly fruity aroma. A spoonful of an airy starter may float in a glass of water.

### 3. Storing your starter
* **At room temperature.** Feed every 24 hours if you bake daily.
* **In the fridge.** Feed, then leave at room temperature for 1–2 hours until it starts bubbling. Refrigerate and feed again in about a week.

### 4. Getting ready to bake
Take the starter out of the fridge 12 hours before you need it. Feed enough for the recipe plus a little to keep. It is often at its best 4–8 hours after feeding.
"""

STARTER_GUIDE_SV = """
### 1. Matning (Uppfriskning)
Använd förhållandet **1:1:1** för dagligt bruk:
* 50g Surdegsgrund
* 50g Vetemjöl (gärna ekologiskt/stenmalt)
* 50g Ljummet vatten (ca 25-28°C)

### 2. Tecken på beredskap
* **Volym:** Den ska minst dubblas i storlek.
* **Utseende:** Full av bubblor, även små på ytan.
* **Doft:** Mild, syrlig och lite fruktig (ej som vinäger).
* **Flyt-test:** En sked surdeg ska flyta i ett glas vatten.

### 3. Förvaring
* **I bänk:** Mata var 24:e timme om du bakar dagligen.
* **I kyl:** Om du bakar sällan. Mata den, låt stå framme 1-2h tills den börjar bubbla, ställ sedan i kyl. Håller ca 1 vecka innan den behöver matas igen.

### 4. Inför bakning
Ta ut grunden från kylen 12h innan. Mata upp den i den mängd receptet kräver + lite extra för att spara. Den är oftast som bäst 4–8 timmar efter matning.
"""


# The language changes the display only. All calculations use the original recipe.
language = st.sidebar.selectbox("Language / Språk", ("English", "Svenska"), key="language")
english = language == "English"


def label(en, sv):
    return en if english else sv


def display_number(value, decimals):
    number = f"{value:.{decimals}f}"
    return number if english else number.replace(".", ",")


def recipe_name(key):
    return ENGLISH_RECIPES[key]["name"] if english else key


st.sidebar.header(label("Production planner", "Produktionskalkylator"))
selected_name = st.sidebar.selectbox(
    label("Choose a recipe", "Välj recept"), list(recipes), format_func=recipe_name, key="recipe"
)
recipe = prepare_recipe(selected_name, recipes[selected_name])
recipe_text = ENGLISH_RECIPES[selected_name] if english else recipe

units = st.sidebar.number_input(label("Number of pieces", "Antal enheter"), min_value=1, value=24, key="units")
target_weight = st.sidebar.number_input(
    label("Weight per piece before baking (g)", "Vikt per styck före gräddning (g)"),
    min_value=1, value=recipe["default_weight"], key=f"weight_{selected_name}",
)

st.sidebar.divider()
st.sidebar.header(label("Costs and sales (SEK)", "Ekonomi (SEK)"))
flour_price_sek = st.sidebar.number_input(
    label("Flour price (SEK/kg)", "Pris mjöl (kr/kg)"), min_value=0.0, value=12.50, key="flour_price"
)
selling_price_sek = st.sidebar.number_input(
    label("Selling price per piece (SEK)", "Försäljningspris (kr/st)"), min_value=0.0, value=45.0, key="selling_price"
)
with st.sidebar.expander(label("📖 Sourdough starter guide", "📖 Surdegsguide & skötsel")):
    st.markdown(label(STARTER_GUIDE_EN, STARTER_GUIDE_SV))

total_dough_kg = units * target_weight / 1000
weights = batch_weights(recipe, total_dough_kg)
total_flour_kg, total_water_kg = flour_and_water(weights)
flour_cost_sek = total_flour_kg * flour_price_sek
revenue_sek = units * selling_price_sek

title = label("Baking Calculator", "Bakkalkylator")
st.html(f"""
    <div class="martino-header">
        <h1 id="bakkalkylator">{title}</h1>
        <img src="https://chefmartino.se/wp-content/uploads/2020/02/1-LOGGO_CHEFFE_stamp-visp-copy-300x283.png"
             alt="Chef Martino" width="300" height="283">
    </div>
""")
st.header(recipe_name(selected_name))
col_left, col_right = st.columns([3, 2])

with col_left:
    sheet, method, tips = st.tabs(label(
        ["Production sheet", "Method", "Baker’s tips"],
        ["Produktionsblad", "Process", "Bagar-tips"],
    ))
    with sheet:
        st.subheader(label("Ingredients and weights", "Ingredienser & Vikt"))
        st.write(label(
            f"Batch: {units} × {target_weight} g before baking",
            f"Batch: {units} st × {target_weight} g före gräddning",
        ))
        if recipe["hydration"] is not None:
            hydration = display_number(recipe["hydration"], 1)
            salt = display_number(100 * weights["Salt"] / total_flour_kg, 1)
            st.write(label(
                f"**Hydration: {hydration}% | Salt: {salt}% of total flour weight**",
                f"**Hydrering: {hydration} % | Salt: {salt} % av total mjölvikt**",
            ))
            st.caption(label(
                "Flour and water in the starter or poolish are included. The preferment is assumed to contain equal weights of flour and water, with no added salt.",
                "Mjöl och vatten i surdeg/poolish ingår. Fördegen antas vara 50/50 mjöl och vatten och utan salt.",
            ))
        else:
            st.caption(label(
                "The weight includes the filling. Egg wash and pearl sugar are extra. Hydration is omitted for this milk and butter dough.",
                "Vikten inkluderar fyllning, men inte äggstrykning och pärlsocker. Ingen hydrering anges för mjölk- och smördegen.",
            ))
        if selected_name == "Monde Multi Grain":
            st.caption(label(
                "Drained seeds retain some of their soaking water. This can increase the actual dough weight.",
                "Vatten som fröna tar upp vid blötläggning ingår inte. Verklig degvikt efter blötläggning kan därför bli högre.",
            ))
        st.caption(label(
            "The right-hand column shows baker’s percentages. All the flour, including the flour in the preferment, counts as 100%. Each row shows what to weigh out. Toppings and extra oil are separate.",
            "Bagarprocent i högra kolumnen: allt mjöl, även mjölet i fördegen, är tillsammans 100 %. Varje rad visar den mängd du väger upp. Topping och extra olja ingår inte.",
        ))
        st.markdown("---")
        for ingredient, weight_kg in weights.items():
            unit = "kg" if weight_kg >= 1 else "g"
            amount = weight_kg if unit == "kg" else weight_kg * 1000
            name_col, weight_col, percent_col = st.columns([3, 2, 1])
            name_col.write(ENGLISH_INGREDIENTS[ingredient] if english else ingredient)
            weight_col.write(f"**{display_number(amount, 2)} {unit}**")
            baker_percent = 100 * weight_kg / total_flour_kg
            decimals = 2 if 0 < baker_percent < 0.1 else 1
            percent_col.write(display_number(baker_percent, decimals) + label("%", " %"))
        st.markdown("---")
        st.metric(label("Total batch weight", "Total batchvikt"), f"{display_number(sum(weights.values()), 3)} kg")
        st.caption(label(
            "Individual ingredient weights are rounded for display.",
            "Små avvikelser kan uppstå när de enskilda visade vikterna avrundas.",
        ))
    with method:
        st.subheader(label("Step-by-step method", "Steg-för-steg Instruktioner"))
        st.write(recipe_text["instructions"])
    with tips:
        st.subheader(label("Baker’s tips", "Professionella Tips"))
        st.write(recipe_text["pro_tips"])

with col_right:
    st.subheader(label("Costs and sales", "Ekonomi"))
    currency = label("SEK", "kr")
    st.metric(label("Flour cost (SEK)", "Mjölkostnad (SEK)"), f"{display_number(flour_cost_sek, 2)} {currency}")
    st.divider()
    st.caption(label(
        "Flour cost includes the flour in the preferment. Other ingredients, labour and overheads are excluded, so no profit estimate is shown.",
        "Endast mjölet, inklusive mjöl i fördegen, är prissatt. Övriga råvaror, arbete och omkostnader saknas; vinst beräknas därför inte.",
    ))
    st.write(f"**{label('Total revenue', 'Total intäkt')}:** {display_number(revenue_sek, 2)} {currency}")
    st.divider()
    st.info(f"{label('Oven', 'Ugn')}: {recipe['bake_temp']} | {label('Baking time', 'Tid')}: {recipe['bake_time']}")
    st.info(f"{label('Finish', 'Finish')}: {recipe_text['finish']}")

st.caption(label("Chef Martino Baking Calculator | 2026", "Brödometer | 2026"))
