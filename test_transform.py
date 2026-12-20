import pandas as pd

from transform import clean_lots

COLUMNS = ['lot_id', 'product', 'start_date', 'end_date', 'owner_id']

OWNERS = pd.DataFrame({
    'owner_id': [1, 2],
    'owner_name': ['Ann', 'Bob'],
    'owner_company': ['X Co', 'Y Co'],
})


def make_raw(rows):
    return pd.DataFrame(rows, columns=COLUMNS)


def test_tat_is_end_minus_start():
    raw = make_raw([['L1', 'probiotic', '2026-01-05', '2026-01-09', 1]])
    clean, rejected, dups = clean_lots(raw, OWNERS)
    assert clean.loc[0, 'tat_days'] == 4


def test_duplicates_are_removed_and_counted():
    row = ['L1', 'probiotic', '2026-01-05', '2026-01-09', 1]
    clean, rejected, dups = clean_lots(make_raw([row, row]), OWNERS)
    assert len(clean) == 1
    assert dups == 1


def test_end_before_start_is_rejected():
    raw = make_raw([['L1', 'probiotic', '2026-01-10', '2026-01-08', 1]])
    clean, rejected, dups = clean_lots(raw, OWNERS)
    assert clean.empty
    assert rejected.iloc[0]['reason'] == 'end date before start date'


def test_missing_end_date_means_in_progress():
    raw = make_raw([['L1', 'probiotic', '2026-01-10', None, 1]])
    clean, rejected, dups = clean_lots(raw, OWNERS)
    assert clean.iloc[0]['status'] == 'in_progress'