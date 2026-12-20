import os
import pandas as pd

rows = [
    ['L001', 'digestive enzymes', '2026-01-05', '2026-01-09', 1],
    ['L002', 'Digestive Enzymes', '01/06/2026', '01/12/2026', 2],
    ['L003', 'Probiotic', 'Jan 7, 2026', 'Jan 15, 2026', 3],
    ['L003', 'Probiotic', 'Jan 7, 2026', 'Jan 15, 2026', 3],
    ['L004', 'Probiotic', '2026-01-08', '', 4],
    ['L005', 'Multivitamin', '2026-01-10', '2026-01-08', 5],
    ['L006', 'Multivitamin', '', '2026-01-14', 6],
    ['', 'Omega', '2026-01-11', '2026-01-13', 7],
    ['L008', 'Omega', '2026-01-12', '2026-01-30', 8],
    ['L009', 'Digestive Enzymes', '2026-01-13', '2026-01-16', 9],
    ['L010', 'Probiotic', '2026-01-14', '2026-01-19', 10],
]

df = pd.DataFrame(rows, columns=['lot_id', 'product', 'start_date', 'end_date', 'owner_id'])
os.makedirs('data/raw', exist_ok=True)
df.to_csv('data/raw/lots.csv', index=False)
print('Wrote', len(df), 'rows')