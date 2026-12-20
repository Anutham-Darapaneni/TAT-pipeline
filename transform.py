import logging

import pandas as pd

log = logging.getLogger(__name__)
def parse_dates(series):
    '''Turn text dates in mixed formats into real dates. Bad values become
NaT (missing).'''
    return pd.to_datetime(series, format='mixed', errors='coerce')

def clean_lots(raw, owners):
    '''Return (clean, rejected, duplicates_removed).'''
    df = raw.copy()
    rejected_parts = []
    # 1. Tidy text
    df['lot_id'] = df['lot_id'].fillna('').astype(str).str.strip()
    df['product'] = df['product'].str.strip().str.title()

    # 2. Convert text dates into real dates
    df['start_date'] = parse_dates(df['start_date'])
    df['end_date'] = parse_dates(df['end_date'])

    # 3. Reject rows with no lot ID
    missing_id = df['lot_id'] == ''
    rejected_parts.append(df[missing_id].assign(reason='missing lot_id'))
    df = df[~missing_id].copy()

    # 4. Remove exact duplicate lots (keep the last one)
    before = len(df)
    df = df.drop_duplicates(subset='lot_id', keep='last').copy()
    duplicates_removed = before - len(df)

    # 5. Reject rows with no usable start date
    bad_start = df['start_date'].isna()
    rejected_parts.append(df[bad_start].assign(reason='missing or invalidstart_date'))
    df = df[~bad_start].copy()

    # 6. Calculate TAT in days (stays empty if the lot is not finished)
    df['tat_days'] = (df['end_date'] - df['start_date']).dt.days

    # 7. Reject impossible values: finished before it started
    negative = df['tat_days'] < 0
    rejected_parts.append(df[negative].assign(reason='end date before start date'))
    df = df[~negative].copy()

    # 8. Label each lot
    df['status'] = 'complete'
    df.loc[df['tat_days'].isna(), 'status'] = 'in_progress'

    # 9. Add owner details from the API (keep every lot even if no owner matches)
    df = df.merge(owners, on='owner_id', how='left', validate='many_to_one')

    rejected = pd.concat(rejected_parts, ignore_index=True)
    log.info('Transform: %d clean, %d rejected, %d duplicates removed',
    len(df), len(rejected), duplicates_removed)
    return df, rejected, duplicates_removed