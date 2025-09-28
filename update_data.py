

import pandas as pd
from database import SessionLocal, init_db
from models import Player


def clean_and_import(csv_path):
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return

    # Normalize column names for consistency
    df.columns = [c.lower() for c in df.columns]
    # Rename 'name' or 'players' to 'name' for compatibility
    if 'name' not in df.columns:
        if 'players' in df.columns:
            df = df.rename(columns={'players': 'name'})
        elif 'Name' in df.columns:
            df = df.rename(columns={'Name': 'name'})
    # Drop duplicates and NaNs
    df = df.drop_duplicates(subset=['name'])
    # For ICC CSV, columns may be: name, team, rating, rank
    # For ESPN CSV, columns: name, team, matches, runs, average
    # Try to coerce missing columns for ICC CSV
    for col in ['matches', 'runs', 'average']:
        if col not in df.columns:
            df[col] = None
    df = df.dropna(subset=['name'])
    for col in ['matches', 'runs', 'average']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    # Only drop rows if columns exist
    drop_cols = [c for c in ['matches', 'runs', 'average'] if c in df.columns]
    if drop_cols:
        df = df.dropna(subset=drop_cols)

    session = SessionLocal()
    try:
        for _, row in df.iterrows():
            existing = session.query(Player).filter_by(name=row['name']).first()
            if existing:
                existing.team = row.get('team', None)
                existing.matches = int(row['matches'])
                existing.runs = int(row['runs'])
                existing.average = float(row['average'])
            else:
                player = Player(
                    name=row['name'],
                    team=row.get('team', None),
                    matches=int(row['matches']),
                    runs=int(row['runs']),
                    average=float(row['average'])
                )
                session.add(player)
        session.commit()
        print(f"Data from {csv_path} imported successfully.")
    except Exception as e:
        session.rollback()
        print(f"Database error: {e}")
    finally:
        session.close()

if __name__ == "__main__":
    init_db()
    clean_and_import('players.csv')
    clean_and_import('icc_players.csv')
    clean_and_import('dynamic_players.csv')