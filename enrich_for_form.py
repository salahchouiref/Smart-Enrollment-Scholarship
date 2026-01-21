"""
Enrich 500k dataset to match StudentRegister.js form requirements
Includes all fields needed for student scholarship applications
"""
import pandas as pd
import numpy as np
from datetime import datetime
import os

print("[*] Enriching dataset to match StudentRegister form...")

# Load original dataset
csv_path = 'moroccan_students_scholarship_dataset_500k.csv'
df = pd.read_csv(csv_path)

print(f"[✓] Loaded {len(df):,} records")

# Moroccan names and data
moroccan_surnames = ['Benali', 'Bennani', 'Bouhaddi', 'Chammakh', 'Chabani', 'Darif', 'Diallo', 
                     'Elmasry', 'Essoulami', 'Fakhri', 'Guelzim', 'Hajji', 'Hamidi', 'Hassan',
                     'Idrissi', 'Jaidi', 'Khalili', 'Khaloui', 'Kharbouchi', 'Lebbar', 'Makki',
                     'Manai', 'Mansouri', 'Marzouki', 'Masri', 'Mellouki', 'Merabet', 'Merzouki',
                     'Messaoudi', 'Mezguiche', 'Mokadem', 'Mokhtar', 'Moubarak', 'Mouline', 'Moussa']

prenoms = ['Mohammed', 'Ahmed', 'Fatima', 'Aisha', 'Ali', 'Hassan', 'Leila', 'Amira', 
           'Omar', 'Karim', 'Zainab', 'Hana', 'Ibrahim', 'Nour', 'Yasmine', 'Rania',
           'Khalid', 'Aziz', 'Sara', 'Dina', 'Tarek', 'Jamal', 'Mariam', 'Layla']

np.random.seed(42)

print("[*] Adding all StudentRegister form fields...")

# 1. Personal Info fields
df['prenom'] = np.random.choice(prenoms, len(df))
df['nom'] = np.random.choice(moroccan_surnames, len(df))
df['email'] = [f"{moroccan_surnames[i % len(moroccan_surnames)].lower()}_{i}@etudiant.ma" for i in range(len(df))]
df['phone'] = [f"+212{'6' if i % 2 == 0 else '7'}{np.random.randint(10000000, 99999999)}" for i in range(len(df))]
df['address'] = [f"Rue {i % 100}, Quartier {i % 50}" for i in range(len(df))]

# 2. Education fields
df['niveau_etude'] = np.random.choice(['Baccalauréat', 'Bac+2', 'Bac+3', 'Bac+4'], len(df), p=[0.5, 0.3, 0.15, 0.05])
df['option_bac'] = np.random.choice(['Maths', 'Physique', 'SVT'], len(df))
df['notes_regionales'] = np.random.uniform(8, 20, len(df))  # Between 0-20
df['note_generale'] = np.random.uniform(8, 20, len(df))    # Between 0-20

# For Bac+2 and above students, add diplôme data
df['notes_diplome'] = np.where(
    df['niveau_etude'].isin(['Bac+2', 'Bac+3', 'Bac+4']),
    np.random.uniform(8, 20, len(df)),
    np.nan
)

specialities = ['Informatique', 'Commerce', 'Ingénierie', 'Droit', 'Médecine', 'Économie', 'Gestion', 'Marketing']
df['option_diplome'] = np.where(
    df['niveau_etude'].isin(['Bac+2', 'Bac+3', 'Bac+4']),
    np.random.choice(specialities, len(df)),
    ''
)

# 3. Financial fields (already in dataset, but rename for form compatibility)
# Keep: family_income, dependents, distance_km
df['revenu'] = df['family_income']
df['dependants'] = df['dependents']
df['distance'] = df['distance_km']

# 4. Sponsorship type
df['type_sponsorship'] = np.random.choice(['Complète', 'Partielle', 'Moitié'], len(df), p=[0.5, 0.35, 0.15])

# 5. Status and year fields
df['annee'] = np.random.choice([2024, 2025, 2026], len(df), p=[0.33, 0.33, 0.34])
df['statut'] = 'En attente'

# 6. Metadata
df['source'] = 'moroccan_students_scholarship_dataset_enriched'
df['inserted_at'] = datetime.now().isoformat()
df['batch_id'] = [f"batch_{i}" for i in range(len(df))]

print(f"[✓] Added all form fields")
print(f"[✓] Total fields: {len(df.columns)}")

# Save enriched dataset
output_path = 'moroccan_students_scholarship_dataset_500k.csv'
df.to_csv(output_path, index=False)
print(f"[✓] Saved enriched dataset to: {output_path}")

# Show sample
print(f"\n[✓] SAMPLE ENRICHED RECORD:")
sample = df.iloc[0]
print(f"    prenom: {sample['prenom']}")
print(f"    nom: {sample['nom']}")
print(f"    email: {sample['email']}")
print(f"    phone: {sample['phone']}")
print(f"    niveau_etude: {sample['niveau_etude']}")
print(f"    notes_regionales: {sample['notes_regionales']:.2f}")
print(f"    note_generale: {sample['note_generale']:.2f}")
print(f"    revenu: {sample['revenu']:.2f}")
print(f"    dependants: {sample['dependants']}")
print(f"    distance: {sample['distance']:.2f}")
print(f"    type_sponsorship: {sample['type_sponsorship']}")
print(f"    statut: {sample['statut']}")

print(f"\n[✓] Dataset enrichment complete!")
