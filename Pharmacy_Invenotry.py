import pandas as pd
import random
import os

# Real-world Canadian medicine data (Name, Base Price, Usage/Description)
# Prices are in CAD
meds_data = [
    ("Tylenol Extra Strength", 12.99, "Effective for fever and pain relief. Contains 500mg Acetaminophen."),
    ("Advil Liqui-Gels", 15.49, "Fast-acting relief for headaches, muscle aches, and joint pain."),
    ("Benadryl Allergy", 11.00, "Relieves sneezing, runny nose, and itchy throat or eyes."),
    ("Claritin 24H", 24.00, "Non-drowsy allergy relief from pollen, dust, and pets."),
    ("Buckleys Mixture", 10.50, "Classic Canadian cough suppressant. It tastes awful, but it works."),
    ("NeoCitran Cold and Flu", 14.00, "Hot lemon drink mix for nighttime relief of cold symptoms."),
    ("Robax Platinum", 18.00, "Effective for back and muscle pain relief with a relaxant."),
    ("Reactine", 22.00, "Fast relief from indoor and outdoor seasonal allergies."),
    ("Gravol", 9.00, "Canada's choice for nausea, vomiting, and dizziness relief."),
    ("Voltaren Emulgel", 16.50, "Topical anti-inflammatory for joint pain and inflammation."),
    ("Centrum Adult Multivitamins", 19.99, "Daily vitamin and mineral supplement for overall health."),
    ("Jamieson Vitamin D3", 13.00, "The sunshine vitamin, essential for Canadian winters."),
    ("Polysporin Triple Action", 12.00, "Antibiotic ointment to prevent infection in minor cuts."),
    ("Gaviscon Liquid", 14.50, "Fast-acting relief of heartburn and acid reflux."),
    ("Metamucil Powder", 21.00, "Fiber supplement for digestive health and regularity."),
    ("Aspirin 81mg", 8.50, "Low-dose acetylsalicylic acid for doctor-recommended heart health."),
    ("Canesten Cream", 17.00, "Effective treatment for fungal infections and itch."),
    ("Visine Redness Relief", 7.50, "Fast-acting eye drops to clear red and irritated eyes."),
    ("Otrivin Nasal Spray", 11.50, "Quickly clears nasal congestion due to colds or allergies."),
    ("Zantac 360", 15.00, "Prevents and relieves heartburn associated with acid indigestion.")
]

data = []
for i in range(1, 101):
    base_name, base_price, desc = random.choice(meds_data)
    
    # Adding slight price variation and random stock levels
    price = round(base_price + random.uniform(-1.0, 3.0), 2)
    stock_status = random.choice(["In Stock", "In Stock", "Low Stock", "Behind Counter"])
    
    data.append({
        "medicine_id": f"med-{2000 + i}",
        "name": base_name,
        "price_cad": price,
        "description": desc,
        "availability": stock_status
    })

df = pd.DataFrame(data)
file_name = "pharmacy_inventory.xlsx"
df.to_excel(file_name, index=False)

print("-" * 30)
print(f"SUCCESS: {file_name} generated!")
print(f"Location: {os.path.abspath(file_name)}")
print("-" * 30)