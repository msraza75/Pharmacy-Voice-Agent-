import pandas as pd
import os

class MedicineDatabase:
    def __init__(self, file_path="pharmacy_inventory.xlsx"):
        self.file_path = file_path
        self.inventory = {}
        self.load_data()

    def load_data(self):
        """Reads the Excel file into an in-memory dictionary for the pharmacy."""
        if not os.path.exists(self.file_path):
            print(f"ERROR: {self.file_path} not found. Please run the generator script.")
            return

        # Load Excel using openpyxl engine
        df = pd.read_excel(self.file_path, engine='openpyxl')
        
        for _, row in df.iterrows():
            m_id = str(row['medicine_id']).lower()
            
            # We store the price as a clean string to prevent AI bolding issues
            price_val = row['price_cad']
            
            self.inventory[m_id] = {
                "name": str(row['name']),
                "price": f"{price_val} Canadian dollars", 
                "description": str(row['description']),
                "availability": str(row['availability'])
            }
        print(f"--- Pharmacy Database: {len(self.inventory)} medicines loaded ---")

    def lookup(self, search_term):
        """Finds a medicine by ID or partial Name."""
        if not search_term:
            return None
            
        term = str(search_term).lower()
        
        # 1. Exact ID match (e.g., "med-2005")
        if term in self.inventory:
            details = self.inventory[term].copy()
            details["medicine_id"] = term
            return details
        
        # 2. Fuzzy Name match (e.g., "Tylenol")
        for mid, details in self.inventory.items():
            if term in details['name'].lower():
                # Success: Return a copy to keep the DB clean
                result = details.copy()
                result["medicine_id"] = mid  
                return result
        
        return None

# Initialize the medicine database instance
db = MedicineDatabase()