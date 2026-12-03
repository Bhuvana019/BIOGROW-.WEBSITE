import os
from datetime import datetime
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from data import CROPS, FERTILIZERS, RECOMMENDATIONS, UNIT_TO_HECTARES
from database import (
    add_history_entry,
    clear_history,
    delete_history_entry,
    get_history,
    init_db,
)

FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "frontend")
)

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)

# Ensure SQLite database and sample demo rows exist on startup
init_db()


@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "app": "BioGrow – Smart Biofertilizer Calculator"})


@app.route("/api/info", methods=["GET"])
def get_info():
    return jsonify({"crops": CROPS, "fertilizers": FERTILIZERS})


@app.route("/api/calculate", methods=["POST"])
def calculate():
    payload = request.get_json(silent=True) or {}

    crop = (payload.get("crop") or "").strip()
    fertilizer = (payload.get("fertilizer") or "").strip()
    land_unit = (payload.get("land_unit") or "").strip()
    raw_area = payload.get("land_area")

    valid_crops = {c["id"] for c in CROPS}
    valid_fertilizers = {f["id"] for f in FERTILIZERS}

    if crop not in valid_crops:
        return jsonify({"error": "Please select a valid crop."}), 400
    if fertilizer not in valid_fertilizers:
        return jsonify({"error": "Please select a valid biofertilizer."}), 400
    if land_unit not in UNIT_TO_HECTARES:
        return jsonify({"error": "Please select a valid land unit (Acres, Hectares, or Cents)."}), 400

    try:
        land_area = float(raw_area)
    except (TypeError, ValueError):
        return jsonify({"error": "Please enter a valid numeric land area."}), 400

    if land_area <= 0:
        return jsonify({"error": "Land area must be greater than 0."}), 400
    if land_area > 100000:
        return jsonify({"error": "Land area must be 100,000 or less."}), 400

    area_hectares = land_area * UNIT_TO_HECTARES[land_unit]
    area_acres = area_hectares / UNIT_TO_HECTARES["Acres"]
    area_cents = area_hectares / UNIT_TO_HECTARES["Cents"]

    rec = RECOMMENDATIONS.get((crop, fertilizer))
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    if not rec or not rec.get("available"):
        reason = (
            rec.get("reason")
            if rec
            else "No validated rate is available for this combination. Please consult the product label or a local agricultural expert."
        )
        add_history_entry(
            {
                "created_at": timestamp,
                "crop": crop,
                "fertilizer": fertilizer,
                "land_area": land_area,
                "land_unit": land_unit,
                "area_hectares": round(area_hectares, 4),
                "dose_per_hectare": None,
                "required_quantity_kg": None,
                "status": "consult_expert",
                "notes": reason,
            }
        )
        return jsonify(
            {
                "available": False,
                "crop": crop,
                "fertilizer": fertilizer,
                "land_area": land_area,
                "land_unit": land_unit,
                "area_hectares": round(area_hectares, 4),
                "area_acres": round(area_acres, 4),
                "area_cents": round(area_cents, 2),
                "message": reason,
                "history": get_history(),
            }
        )

    rate_kg_per_ha = rec["rate_kg_per_ha"]
    rate_kg_per_acre = rate_kg_per_ha * UNIT_TO_HECTARES["Acres"]
    rate_kg_per_cent = rate_kg_per_ha * UNIT_TO_HECTARES["Cents"]

    # Core formula: Required Quantity = Land Area (in hectares) x Recommended Fertilizer Dose (kg/ha)
    required_kg = area_hectares * rate_kg_per_ha
    required_grams = required_kg * 1000.0
    packets_200g = round(required_grams / 200.0, 1)

    add_history_entry(
        {
            "created_at": timestamp,
            "crop": crop,
            "fertilizer": fertilizer,
            "land_area": land_area,
            "land_unit": land_unit,
            "area_hectares": round(area_hectares, 4),
            "dose_per_hectare": rate_kg_per_ha,
            "required_quantity_kg": round(required_kg, 3),
            "status": "calculated",
            "notes": rec["source"],
        }
    )

    return jsonify(
        {
            "available": True,
            "crop": crop,
            "fertilizer": fertilizer,
            "land_area": land_area,
            "land_unit": land_unit,
            "area_hectares": round(area_hectares, 4),
            "area_acres": round(area_acres, 4),
            "area_cents": round(area_cents, 2),
            "dose_per_hectare_kg": rate_kg_per_ha,
            "dose_per_acre_kg": round(rate_kg_per_acre, 3),
            "dose_per_cent_g": round(rate_kg_per_cent * 1000, 2),
            "required_quantity_kg": round(required_kg, 3),
            "required_quantity_g": round(required_grams, 1),
            "packets_200g": packets_200g,
            "application_method": rec["application_method"],
            "usage_instructions": rec["usage_instructions"],
            "precautions": rec["precautions"],
            "source": rec["source"],
            "history": get_history(),
        }
    )


@app.route("/api/history", methods=["GET"])
def list_history():
    return jsonify({"history": get_history()})


@app.route("/api/history/<int:entry_id>", methods=["DELETE"])
def delete_single_history(entry_id):
    deleted = delete_history_entry(entry_id)
    if not deleted:
        return jsonify({"error": "History entry not found."}), 404
    return jsonify({"message": "Entry removed.", "history": get_history()})


@app.route("/api/history", methods=["DELETE"])
def delete_history():
    clear_history()
    return jsonify({"message": "Calculation history cleared.", "history": []})



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
