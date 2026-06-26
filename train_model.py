import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os
import glob

# 1. FIND THE FILE AUTOMATICALLY
base_path = os.path.dirname(os.path.abspath(__file__))
# This looks for any CSV file starting with 'logistics' or 'smart_logistics'
possible_files = glob.glob(os.path.join(base_path, "*.csv"))

if not possible_files:
    print("❌ ERROR: No CSV file found in " + base_path)
    print("Make sure your dataset is in the same folder as this script!")
    exit()

csv_path = possible_files[0]
print(f"✅ Found file: {os.path.basename(csv_path)}")

# 2. LOAD AND TRAIN
try:
    df = pd.read_csv(csv_path)
    
    # We use dynamic column selection to avoid errors
    # Just selecting the columns that exist in your Excel screenshot
    feature_cols = [col for col in ['Asset_ID', 'Logistics_Delay_Reason'] if col in df.columns]
    
    if not feature_cols:
        print("❌ ERROR: Could not find columns 'Asset_ID' or 'Logistics_Delay_Reason' in your CSV!")
        print(f"Available columns are: {list(df.columns)}")
        exit()

    X = pd.get_dummies(df[feature_cols])
    y = df['Shipment_Status'].apply(lambda x: 1 if x == 'Delayed' else 0)

    model = RandomForestClassifier(n_estimators=100)
    model.fit(X, y)

    # 3. SAVE THE BRAIN
    joblib.dump(model, os.path.join(base_path, 'logistics_model.pkl'))
    print("🚀 SUCCESS: 'logistics_model.pkl' created!")

except Exception as e:
    print(f"❌ FAILED: {e}")