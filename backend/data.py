"""
Verified agricultural reference data for BioGrow – Smart Biofertilizer Calculator.

Sources:
- Tamil Nadu Agricultural University (TNAU) Agritech Portal / Crop Production Guide
- ICAR / National Centre of Organic and Natural Farming (NCOF) PGS-India Carrier-Based Standards
"""

UNIT_TO_HECTARES = {
    "Hectares": 1.0,
    "Acres": 0.40468564224,
    "Cents": 0.0040468564224,
}

CROPS = [
    {
        "id": "Rice",
        "name": "Rice",
        "scientific_name": "Oryza sativa",
        "category": "Cereals",
        "image": "images/rice.jpg",
        "description": "Staple cereal crop grown in flooded or irrigated lowland fields. Responds strongly to biological nitrogen fixation and phosphorus solubilization.",
        "suitable_biofertilizers": ["Azospirillum", "PSB"],
        "season": "Kharif (Jun–Nov) & Rabi",
        "soil": "Clayey loam to alluvial soil (pH 5.5–7.0)",
        "water": "High (standing water / regular irrigation)",
        "duration": "110–140 days",
    },
    {
        "id": "Wheat",
        "name": "Wheat",
        "scientific_name": "Triticum aestivum",
        "category": "Cereals",
        "image": "images/wheat.jpg",
        "description": "Major cool-season cereal crop. Nitrogen-fixing and phosphate-solubilizing bacteria enhance tillering, grain filling, and soil health.",
        "suitable_biofertilizers": ["Azotobacter", "Azospirillum", "PSB"],
        "season": "Rabi (Nov–Apr)",
        "soil": "Well-drained loam to clay loam (pH 6.0–7.5)",
        "water": "Moderate (4–6 critical irrigations)",
        "duration": "120–145 days",
    },
    {
        "id": "Maize",
        "name": "Maize",
        "scientific_name": "Zea mays",
        "category": "Cereals",
        "image": "images/maize.jpg",
        "description": "Versatile cereal and fodder crop with high nutrient demand. Biofertilizers support early root establishment and cob development.",
        "suitable_biofertilizers": ["Azospirillum", "Azotobacter", "PSB"],
        "season": "Kharif, Rabi & Spring",
        "soil": "Fertile, well-drained loamy soil (pH 5.8–7.2)",
        "water": "Moderate; sensitive to waterlogging",
        "duration": "95–115 days",
    },
    {
        "id": "Tomato",
        "name": "Tomato",
        "scientific_name": "Solanum lycopersicum",
        "category": "Fruits & Vegetables",
        "image": "images/tomato.jpg",
        "description": "High-value warm-season vegetable crop. Biofertilizers improve root vigor, flowering, fruit set, and phosphorus uptake.",
        "suitable_biofertilizers": ["Azospirillum", "Azotobacter", "PSB"],
        "season": "Rabi, Kharif & Summer",
        "soil": "Well-drained sandy loam (pH 6.0–7.0)",
        "water": "Moderate, uniform moisture",
        "duration": "90–120 days",
    },
    {
        "id": "Banana",
        "name": "Banana",
        "scientific_name": "Musa paradisiaca",
        "category": "Fruits & Vegetables",
        "image": "images/banana.jpg",
        "description": "Heavy-feeding tropical fruit crop with a long vegetative cycle. Benefits from root-zone biofertilizers combined with organic manure.",
        "suitable_biofertilizers": ["Azospirillum", "Azotobacter", "PSB"],
        "season": "Year-round (Jun–Sep / Feb–Mar)",
        "soil": "Deep, rich loamy soil (pH 6.0–7.5)",
        "water": "High, regular drip or basin irrigation",
        "duration": "11–14 months",
    },
    {
        "id": "Groundnut",
        "name": "Groundnut",
        "scientific_name": "Arachis hypogaea",
        "category": "Legumes & Oilseeds",
        "image": "images/groundnut.jpg",
        "description": "Major nitrogen-fixing legume and oilseed crop. Specific Rhizobium inoculation forms active root nodules and improves pod filling.",
        "suitable_biofertilizers": ["Rhizobium", "PSB"],
        "season": "Kharif (Jun–Jul) & Rabi/Summer",
        "soil": "Well-drained sandy loam / red loam (pH 6.0–7.0)",
        "water": "Moderate; critical at pegging & pod development",
        "duration": "100–125 days",
    },
    {
        "id": "Soybean",
        "name": "Soybean",
        "scientific_name": "Glycine max",
        "category": "Legumes & Oilseeds",
        "image": "images/soybean.jpg",
        "description": "Protein-rich leguminous oilseed crop. Responds strongly to Rhizobium and PSB for symbiotic nitrogen fixation and vigorous pod set.",
        "suitable_biofertilizers": ["Rhizobium", "PSB"],
        "season": "Kharif (Jun–Oct)",
        "soil": "Fertile, well-drained loamy soil (pH 6.0–7.0)",
        "water": "Moderate; avoid waterlogging at germination",
        "duration": "90–110 days",
    },
    {
        "id": "Sugarcane",
        "name": "Sugarcane",
        "scientific_name": "Saccharum officinarum",
        "category": "Cash Crops",
        "image": "images/sugarcane.jpg",
        "description": "Long-duration tropical cash crop with high biomass yield. Sett treatment with Azospirillum and PSB promotes rapid germination and tillering.",
        "suitable_biofertilizers": ["Azospirillum", "Azotobacter", "PSB"],
        "season": "Adsali, Pre-seasonal & Suru (Dec–Mar)",
        "soil": "Deep, fertile loamy soil (pH 6.5–7.5)",
        "water": "High throughout vegetative grand growth phase",
        "duration": "10–14 months",
    },
    {
        "id": "Cotton",
        "name": "Cotton",
        "scientific_name": "Gossypium hirsutum",
        "category": "Cash Crops",
        "image": "images/cotton.jpg",
        "description": "Premier natural fiber crop. Azospirillum, Azotobacter, and PSB enhance early root anchorage, boll retention, and nutrient efficiency.",
        "suitable_biofertilizers": ["Azospirillum", "Azotobacter", "PSB"],
        "season": "Kharif (May–Jun) & Irrigated Winter",
        "soil": "Deep black cotton soil or sandy loam (pH 6.0–8.0)",
        "water": "Moderate; critical during flowering and boll formation",
        "duration": "150–180 days",
    },
]

FERTILIZERS = [
    {
        "id": "Rhizobium",
        "name": "Rhizobium",
        "short_name": "Rhizobium",
        "role": "Symbiotic Nitrogen Fixer (Legumes Only)",
        "benefits": "Forms root nodules in leguminous plants and converts atmospheric nitrogen into plant-available ammonia, cutting synthetic nitrogen needs by 20–30%.",
        "suitable_crops": "Groundnut, Soybean, Chickpea, Blackgram, Greengram & other legumes — not for non-legumes.",
        "application_methods": "Seed treatment using cooled jaggery/rice gruel slurry (200 g–600 g/ha depending on crop), or soil application with FYM.",
        "precautions": "Use legume-specific strains. Do not apply to non-legume cereals or fruits; avoid mixing with chemical fungicides.",
    },
    {
        "id": "Azotobacter",
        "name": "Azotobacter",
        "short_name": "Azotobacter",
        "role": "Free-Living Nitrogen Fixer & Growth Promoter",
        "benefits": "Fixes atmospheric nitrogen in the rhizosphere of non-legume crops and produces growth-promoting hormones (IAA, gibberellins) that boost germination and root growth.",
        "suitable_crops": "Wheat, Maize, Tomato, Banana, Sugarcane, Cotton, and Vegetables.",
        "application_methods": "Soil application mixed with well-decomposed FYM/compost (2.5 kg/ha), or seed treatment before sowing.",
        "precautions": "Requires moist, aerated soil rich in organic matter. Not recommended as primary N-fixer for flooded paddy; keep away from direct sunlight.",
    },
    {
        "id": "Azospirillum",
        "name": "Azospirillum",
        "short_name": "Azospirillum",
        "role": "Associative Nitrogen Fixer",
        "benefits": "Colonizes crop roots to fix nitrogen, stimulate lateral root branching, and improve water and mineral uptake in cereals and horticultural crops.",
        "suitable_crops": "Rice, Wheat, Maize, Tomato, Banana, Sugarcane, Cotton, and Millets.",
        "application_methods": "Soil application with FYM (2 kg/ha), seedling root dip for transplanted crops (Rice/Tomato), or sett/seed treatment.",
        "precautions": "Apply in moist soil during cool morning or evening hours. Do not mix directly with chemical fertilizers or pesticides.",
    },
    {
        "id": "PSB",
        "name": "Phosphate Solubilizing Bacteria (PSB)",
        "short_name": "PSB",
        "role": "Phosphorus Mobilizer",
        "benefits": "Secretes organic acids that convert insoluble soil phosphates into soluble forms available to plants, improving root development and crop yield.",
        "suitable_crops": "Rice, Wheat, Maize, Tomato, Banana, Groundnut, Soybean, Sugarcane, Cotton & all field crops.",
        "application_methods": "Soil application mixed with FYM/compost (2 kg/ha), seed treatment, or sett dipping.",
        "precautions": "Store in a cool, shaded place below 30°C. Ensure adequate soil moisture and organic matter; use before the expiry date on the packet.",
    },
]

# Verified crop + fertilizer recommendations (carrier-based rate in kg/ha).
# Entries with available = False have no validated rate for that crop-fertilizer pair.
RECOMMENDATIONS = {
    ("Rice", "Azospirillum"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Carrier-based soil application standard)",
        "application_method": "Basal soil application with Farmyard Manure (FYM) or seedling root dip before transplanting.",
        "usage_instructions": (
            "Mix the required quantity of Azospirillum uniformly with 25 kg of well-decomposed FYM and 25 kg of fine soil per hectare. "
            "Broadcast evenly over the main field just before transplanting. Alternatively, prepare a slurry with 1 kg/ha in 40–50 L water "
            "and dip rice seedling roots for 15–30 minutes before planting."
        ),
        "precautions": (
            "Do not mix directly with chemical fertilizers, herbicides, or fungicides. Maintain a thin film of water/moisture after application "
            "and avoid storing the biofertilizer in direct sunlight."
        ),
    },
    ("Rice", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Phosphobacteria soil application standard)",
        "application_method": "Basal soil incorporation mixed with Farmyard Manure (FYM) prior to transplanting.",
        "usage_instructions": (
            "Blend the calculated PSB quantity with 25 kg well-rotted FYM and 25 kg field soil per hectare. "
            "Keep the mixture shaded and moist for 12–24 hours to activate microbes, then broadcast uniformly before transplanting."
        ),
        "precautions": (
            "Apply separately from chemical superphosphate or pesticides (maintain at least a 3–5 day gap if chemical seed treatment was used). "
            "Use within the packet's expiry date."
        ),
    },
    ("Rice", "Azotobacter"): {
        "available": False,
        "reason": (
            "No validated standard rate is listed for Azotobacter in flooded paddy Rice. "
            "Azotobacter is strictly aerobic and performs poorly in waterlogged soils; Azospirillum is recommended for Rice instead. "
            "Please consult the product label or a local agricultural expert if growing upland/aerobic rice."
        ),
    },
    ("Rice", "Rhizobium"): {
        "available": False,
        "reason": (
            "No validated dosage rate is available for Rhizobium on Rice. "
            "Rhizobium forms nitrogen-fixing nodules exclusively on leguminous crops (such as Groundnut and Soybean). "
            "Please consult the product label or an agricultural expert before use."
        ),
    },
    ("Tomato", "Azospirillum"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Horticultural soil application standard)",
        "application_method": "Ridge/furrow soil application with FYM before transplanting (or seedling root dip).",
        "usage_instructions": (
            "Mix the required Azospirillum with 50 kg of well-decomposed FYM per hectare and apply along the planting ridges/beds "
            "prior to transplanting tomato seedlings. Irrigate lightly immediately after transplanting."
        ),
        "precautions": (
            "Avoid applying in dry, hot soil or midday sun. Do not combine directly with copper fungicides or chemical fertilizers."
        ),
    },
    ("Tomato", "Azotobacter"): {
        "available": True,
        "rate_kg_per_ha": 2.5,
        "source": "ICAR / NCOF PGS-India Carrier-Based Soil Application Standard",
        "application_method": "Root-zone soil application blended with compost or FYM.",
        "usage_instructions": (
            "Mix the required Azotobacter with 50–100 kg of moist FYM or vermicompost per hectare, incubate in shade for 24 hours, "
            "and apply near the root zone during bed preparation or transplanting."
        ),
        "precautions": (
            "Ensure adequate soil moisture for microbial survival. Keep biofertilizer packets in a cool, dry place away from sunlight."
        ),
    },
    ("Tomato", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Horticultural Phosphobacteria standard)",
        "application_method": "Soil application along planting ridges mixed with organic manure.",
        "usage_instructions": (
            "Combine the calculated PSB quantity with 50 kg of well-rotted FYM per hectare and incorporate into the soil ridges "
            "before transplanting seedlings to boost phosphorus availability and early rooting."
        ),
        "precautions": (
            "Do not mix with chemical fertilizers or bactericides. Apply during cool morning or late afternoon hours."
        ),
    },
    ("Tomato", "Rhizobium"): {
        "available": False,
        "reason": (
            "No validated dosage rate is available for Rhizobium on Tomato. "
            "Rhizobium is a legume-specific symbiotic biofertilizer and does not nodulate solanaceous crops like Tomato. "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Banana", "Azospirillum"): {
        "available": True,
        "rate_kg_per_ha": 40.0,
        "source": "TNAU Agritech Portal (20 g/plant at ~2,000 plants/ha standard)",
        "application_method": "Individual plant basin/root-zone application mixed with organic manure.",
        "usage_instructions": (
            "Based on the TNAU recommendation of 20 g per plant (approx. 2,000 plants/ha = 40 kg/ha), mix the calculated Azospirillum "
            "with well-decomposed FYM or compost and apply in the circular basin around each banana plant's root zone around 3–5 months after planting. "
            "Adjust proportionally if your spacing uses a different plant count."
        ),
        "precautions": (
            "Ensure soil in the basin is moist before and after application. Do not apply alongside chemical fertilizers or nematicides."
        ),
    },
    ("Banana", "Azotobacter"): {
        "available": True,
        "rate_kg_per_ha": 2.5,
        "source": "ICAR / NCOF PGS-India Carrier-Based Soil Application Standard",
        "application_method": "Basin soil application mixed with well-rotted FYM/compost.",
        "usage_instructions": (
            "Mix the required Azotobacter with 50–100 kg of moist FYM/compost per hectare and distribute uniformly in the root basins "
            "of banana plants during active vegetative growth, followed by light irrigation."
        ),
        "precautions": (
            "Verify plant-density-specific product label instructions for high-density plantations. Avoid direct exposure to sunlight."
        ),
    },
    ("Banana", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 40.0,
        "source": "TNAU Agritech Portal (20 g/plant at ~2,000 plants/ha standard)",
        "application_method": "Individual plant basin/root-zone application with organic manure.",
        "usage_instructions": (
            "Based on the TNAU recommendation of 20 g per plant (approx. 2,000 plants/ha = 40 kg/ha), blend PSB with organic compost "
            "and incorporate into the moist root zone around each banana plant. Adjust if your plant density differs."
        ),
        "precautions": (
            "Maintain adequate soil moisture and avoid mixing directly with chemical phosphate fertilizers or fungicides."
        ),
    },
    ("Banana", "Rhizobium"): {
        "available": False,
        "reason": (
            "No validated dosage rate is available for Rhizobium on Banana. "
            "Rhizobium is strictly for leguminous crops and has no symbiotic effect on Banana. "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Wheat", "Azotobacter"): {
        "available": True,
        "rate_kg_per_ha": 2.5,
        "source": "ICAR / NCOF PGS-India Carrier-Based Soil Application Standard",
        "application_method": "Basal soil application mixed with FYM/compost at final land preparation.",
        "usage_instructions": (
            "Mix the calculated Azotobacter with 50–100 kg of well-decomposed FYM or compost per hectare. "
            "Keep shaded overnight with light moisture, then broadcast evenly over the field just before sowing wheat."
        ),
        "precautions": (
            "Do not mix with chemical seed-treatment fungicides. Ensure timely crown-root initiation irrigation for best microbial activity."
        ),
    },
    ("Wheat", "Azospirillum"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Cereal soil application standard)",
        "application_method": "Basal soil application with FYM/soil or seed treatment prior to sowing.",
        "usage_instructions": (
            "Mix the required Azospirillum with 25 kg FYM and 25 kg fine soil per hectare and broadcast uniformly at final ploughing. "
            "For seed treatment alone, coat seeds using 600 g/ha mixed with cooled rice gruel."
        ),
        "precautions": (
            "Avoid direct contact with chemical fertilizers in the same hopper. Store packets below 30°C."
        ),
    },
    ("Wheat", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Cereal Phosphobacteria standard)",
        "application_method": "Basal soil incorporation mixed with FYM/compost before sowing.",
        "usage_instructions": (
            "Blend the required PSB with 25 kg FYM and 25 kg soil per hectare and broadcast uniformly during final field preparation "
            "to unlock fixed soil phosphorus for root development."
        ),
        "precautions": (
            "Apply in moist soil and avoid mixing directly with chemical fertilizers or pesticides."
        ),
    },
    ("Wheat", "Rhizobium"): {
        "available": False,
        "reason": (
            "No validated dosage rate is available for Rhizobium on Wheat. "
            "Rhizobium is only effective on leguminous crops (Groundnut, Soybean, Pulses). "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Maize", "Azospirillum"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Maize soil application standard)",
        "application_method": "Soil application mixed with FYM/compost during final land preparation.",
        "usage_instructions": (
            "Mix the calculated Azospirillum uniformly with well-rotted FYM/compost and apply to the soil during final land preparation "
            "before sowing maize. Can also be combined with seed treatment (600 g/ha) for early vigor."
        ),
        "precautions": (
            "Ensure soil is moist at sowing and avoid mixing with chemical fungicides or insecticides."
        ),
    },
    ("Maize", "Azotobacter"): {
        "available": True,
        "rate_kg_per_ha": 2.5,
        "source": "ICAR / NCOF PGS-India Carrier-Based Soil Application Standard",
        "application_method": "Basal soil application blended with FYM or vermicompost.",
        "usage_instructions": (
            "Mix the required Azotobacter with 50–100 kg of moist FYM/compost per hectare, keep under shade for 24 hours, "
            "and incorporate into the seedbed just before sowing maize."
        ),
        "precautions": (
            "Avoid waterlogging and direct sunlight exposure on the biofertilizer before incorporation."
        ),
    },
    ("Maize", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Agritech Portal (Maize Phosphobacteria standard)",
        "application_method": "Basal soil application mixed with organic manure/FYM prior to sowing.",
        "usage_instructions": (
            "Combine the required PSB with well-decomposed FYM or compost and apply uniformly during final ploughing "
            "to enhance phosphorus uptake and early root establishment in maize."
        ),
        "precautions": (
            "Do not mix directly with chemical fertilizers. Check packet expiry and store in a cool place."
        ),
    },
    ("Maize", "Rhizobium"): {
        "available": False,
        "reason": (
            "No validated dosage rate is available for Rhizobium on Maize. "
            "Rhizobium is specific to leguminous crops and does not fix nitrogen in cereal crops like Maize. "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Groundnut", "Rhizobium"): {
        "available": True,
        "rate_kg_per_ha": 0.2,
        "source": "TNAU Crop Production Guide (Groundnut seed treatment: 200 g/ha carrier-based)",
        "application_method": "Seed treatment using cooled rice gruel (kanji) or jaggery slurry before sowing.",
        "usage_instructions": (
            "Prepare a sticky slurry using cooled rice gruel (kanji) with the required Rhizobium culture (200 g/ha of seeds). "
            "Mix gently with groundnut kernels for uniform coating without damaging the seed coat, then shade-dry for 30 minutes before sowing."
        ),
        "precautions": (
            "If treating seeds with a chemical fungicide, apply the fungicide first and inoculate with Rhizobium 24 hours later. "
            "Use the groundnut-specific Rhizobium strain."
        ),
    },
    ("Groundnut", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 0.2,
        "source": "TNAU Crop Production Guide (Groundnut Phosphobacteria seed treatment: 200 g/ha)",
        "application_method": "Seed treatment blended with binder slurry prior to sowing.",
        "usage_instructions": (
            "Coat one hectare's seed requirement gently with 200 g/ha of Phosphobacteria (PSB) using cooled rice gruel as a sticker, "
            "and shade-dry for 30 minutes before sowing. Can be co-applied with Rhizobium."
        ),
        "precautions": (
            "Dry treated seeds strictly in shade—direct sunlight kills beneficial bacteria. Do not mix directly with chemical insecticides."
        ),
    },
    ("Groundnut", "Azospirillum"): {
        "available": False,
        "reason": (
            "No validated standard rate is listed for Azospirillum on Groundnut. "
            "Groundnut is a legume and relies on crop-specific Rhizobium plus PSB for nitrogen fixation and phosphorus mobilization. "
            "Please consult the product label or a local agricultural expert."
        ),
    },
    ("Groundnut", "Azotobacter"): {
        "available": False,
        "reason": (
            "No validated standard rate is listed for Azotobacter on Groundnut. "
            "Use legume-specific Rhizobium and PSB as recommended by TNAU. "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Soybean", "Rhizobium"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Crop Production Guide (Soybean soil application: 2.0 kg/ha; seed treatment: 600 g/ha)",
        "application_method": "Soil application mixed with FYM & soil before sowing (or 600 g/ha seed treatment).",
        "usage_instructions": (
            "For soil application, mix 2.0 kg/ha (10 packets of 200 g) of Soybean Rhizobium with 25 kg well-decomposed FYM and 25 kg soil, "
            "and apply uniformly before sowing. If treating seeds directly, use 600 g/ha with cooled rice kanji and shade-dry for 15 minutes."
        ),
        "precautions": (
            "Use a Soybean-specific Bradyrhizobium/Rhizobium culture. Avoid mixing with chemical fungicides on the seed."
        ),
    },
    ("Soybean", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Crop Production Guide (Soybean Phosphobacteria soil standard: 2.0 kg/ha)",
        "application_method": "Basal soil application with FYM & soil (or 600 g/ha seed treatment).",
        "usage_instructions": (
            "Blend 2.0 kg/ha (10 packets) of PSB with 25 kg FYM and 25 kg fine soil and incorporate evenly before sowing soybean "
            "(or use 600 g/ha as seed treatment alongside Rhizobium)."
        ),
        "precautions": (
            "Ensure soil has adequate moisture at sowing and keep biofertilizer packets away from heat and sunlight."
        ),
    },
    ("Soybean", "Azospirillum"): {
        "available": False,
        "reason": (
            "No validated standard rate is listed for Azospirillum on Soybean. "
            "Soybean is a legume crop and requires Rhizobium and PSB. "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Soybean", "Azotobacter"): {
        "available": False,
        "reason": (
            "No validated standard rate is listed for Azotobacter on Soybean. "
            "Use Soybean-specific Rhizobium and PSB per TNAU guidelines. "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Sugarcane", "Azospirillum"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Crop Production Guide (Sugarcane sett treatment: 2.0 kg/ha)",
        "application_method": "Sett treatment slurry dip before planting.",
        "usage_instructions": (
            "Prepare a slurry in water using 2.0 kg/ha of Azospirillum and dip the sugarcane setts required for one hectare "
            "for 30 minutes immediately before planting in furrows."
        ),
        "precautions": (
            "Plant dipped setts immediately in moist soil and avoid exposing treated setts to harsh midday sunlight."
        ),
    },
    ("Sugarcane", "Azotobacter"): {
        "available": True,
        "rate_kg_per_ha": 2.5,
        "source": "ICAR / NCOF PGS-India Carrier-Based Soil Application Standard",
        "application_method": "Furrow soil application blended with FYM or pressmud compost.",
        "usage_instructions": (
            "Mix 2.5 kg/ha of Azotobacter with 50–100 kg of moist FYM or compost, shade-incubate for 24 hours, "
            "and apply along the sugarcane planting furrows prior to covering the setts."
        ),
        "precautions": (
            "Do not apply simultaneously with chemical pesticides or hot synthetic urea. Maintain adequate soil moisture."
        ),
    },
    ("Sugarcane", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Crop Production Guide (Sugarcane Phosphobacteria sett treatment: 2.0 kg/ha)",
        "application_method": "Sett treatment slurry dip for 30 minutes before planting.",
        "usage_instructions": (
            "Combine 2.0 kg/ha of PSB in water slurry (can be mixed with Azospirillum) and dip sugarcane setts for 30 minutes "
            "before planting to stimulate early root emergence and phosphorus uptake."
        ),
        "precautions": (
            "Avoid mixing with chemical sett-treatment fungicides; maintain a separate treatment gap if chemical fungicides are required."
        ),
    },
    ("Sugarcane", "Rhizobium"): {
        "available": False,
        "reason": (
            "No validated dosage rate is available for Rhizobium on Sugarcane. "
            "Rhizobium is strictly for leguminous crops and does not nodulate Sugarcane. "
            "Please consult the product label or an agricultural expert."
        ),
    },
    ("Cotton", "Azospirillum"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Crop Production Guide (Cotton soil application: 2.0 kg/ha; seed treatment: 600 g/ha)",
        "application_method": "Basal soil application mixed with FYM & sand right before sowing.",
        "usage_instructions": (
            "Mix 2.0 kg/ha of Azospirillum uniformly with 25 kg of FYM and 25 kg of fine sand and apply evenly to the soil "
            "right before sowing cotton. For acid-delinted seed treatment, use 600 g/ha."
        ),
        "precautions": (
            "Do not mix with chemical fertilizers or seed-dressing insecticides. Ensure moist seedbed conditions."
        ),
    },
    ("Cotton", "Azotobacter"): {
        "available": True,
        "rate_kg_per_ha": 2.5,
        "source": "ICAR / NCOF PGS-India Carrier-Based Soil Application Standard",
        "application_method": "Basal soil application mixed with FYM or vermicompost.",
        "usage_instructions": (
            "Blend 2.5 kg/ha of Azotobacter with 50–100 kg of moist FYM/compost, keep shaded overnight, "
            "and incorporate into cotton ridges or furrows before sowing."
        ),
        "precautions": (
            "Avoid waterlogging and direct sunlight exposure before soil incorporation."
        ),
    },
    ("Cotton", "PSB"): {
        "available": True,
        "rate_kg_per_ha": 2.0,
        "source": "TNAU Crop Production Guide (Cotton Phosphobacteria soil application: 2.0 kg/ha)",
        "application_method": "Basal soil application mixed with FYM and sand before sowing.",
        "usage_instructions": (
            "Mix 2.0 kg/ha of PSB with 25 kg FYM and 25 kg sand per hectare and broadcast uniformly just prior to sowing cotton "
            "(can be co-applied with Azospirillum)."
        ),
        "precautions": (
            "Store in a cool place below 30°C and avoid direct mixing with chemical pesticides."
        ),
    },
    ("Cotton", "Rhizobium"): {
        "available": False,
        "reason": (
            "No validated dosage rate is available for Rhizobium on Cotton. "
            "Rhizobium is specific to leguminous crops and has no symbiotic effect on Cotton. "
            "Please consult the product label or an agricultural expert."
        ),
    },
}
