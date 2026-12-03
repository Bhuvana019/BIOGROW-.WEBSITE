# BioGrow – Smart Biofertilizer Calculator

A responsive full-stack agriculture web application that helps farmers calculate biofertilizer quantities based on **crop**, **biofertilizer type**, and **land area** (Acres, Hectares, or Cents), backed by **Python Flask** and **SQLite**.

## Project Structure

```
biogrow/
├── README.md
├── backend/
│   ├── app.py              # Flask API + static frontend server
│   ├── data.py             # Verified agricultural rates, 9 crops & 4 biofertilizers
│   ├── database.py         # SQLite setup, sample demo rows, and history helpers
│   └── requirements.txt    # Python dependencies (Flask, flask-cors)
└── frontend/
    ├── index.html          # Responsive semantic HTML
    ├── css/
    │   └── styles.css      # Green, white & cream AgriTech UI
    ├── js/
    │   └── app.js          # Calculator validation, live conversions, filters & history
    └── images/             # Locally verified crop & farming photography
```

## Supported Crops (9)
- **Cereals:** Rice, Wheat, Maize
- **Fruits & Vegetables:** Tomato, Banana
- **Legumes & Oilseeds:** Groundnut, Soybean
- **Cash Crops:** Sugarcane, Cotton

## Verified Dosage Data & Disclaimer

- Crop-specific and biofertilizer-specific rates are sourced from **Tamil Nadu Agricultural University (TNAU) Crop Production Guide / Agritech Portal** and **ICAR / NCOF PGS-India** carrier-based guidelines.
- Combinations without a validated rate (such as **Rhizobium** on non-legume crops, or **Azotobacter** on flooded paddy Rice) do **not** invent a rate; instead, BioGrow advises consulting the product label or a local agricultural expert.
- Initial history entries marked **Sample** and footer contact details are sample demonstration data.

## Installation & Running Locally

1. **Open a terminal** in the `biogrow/backend` folder:
   ```bash
   cd biogrow/backend
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Flask server**:
   ```bash
   python app.py
   ```

4. **Open in your browser**:
   Visit [http://127.0.0.1:5000](http://127.0.0.1:5000)

The SQLite database (`biogrow/backend/biogrow.db`) is created automatically on first run.
