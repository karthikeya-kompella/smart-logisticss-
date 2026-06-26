import os
import django
import pandas as pd
import glob

# 1. FIND THE CSV AUTOMATICALLY
base_path = os.path.dirname(os.path.abspath(__file__))
# Searches for any CSV file so you don't have to worry about exact naming
all_csv_files = glob.glob(os.path.join(base_path, "*.csv"))

if not all_csv_files:
    print(f"❌ ERROR: Still can't find a CSV in {base_path}")
    exit()

csv_path = all_csv_files[0]
print(f"✅ Found file: {os.path.basename(csv_path)}")

# 2. SETUP DJANGO & IMPORT
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_logistics.settings')
django.setup()
from tracker.models import Package

df = pd.read_csv(csv_path)
for index, row in df.iterrows():
    Package.objects.get_or_create(
        tracking_id=f"TRK-{row['Asset_ID']}-{index}",
        defaults={
            'current_status': row['Shipment_Status'],
            'destination': 'VIT AP Hub',
            'delay_probability': 0.78 if row['Shipment_Status'] == 'Delayed' else 0.12,
            'predicted_reason': row['Logistics_Delay_Reason']
        }
    )
print(f"🚀 SUCCESS: Imported {len(df)} rows!")