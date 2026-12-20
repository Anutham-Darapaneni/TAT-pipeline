def run_checks(raw_count, clean, rejected, duplicates_removed):
    '''Return a list of problems. An empty list means everything passed.'''
    problems = []

    if clean['lot_id'].duplicated().any():
        problems.append('Duplicate lot_id values in the clean data')
    if (clean['lot_id'] == '').any():
        problems.append('Blank lot_id values in the clean data')
    if (clean['tat_days'] < 0).any():
        problems.append('Negative TAT values in the clean data')

    accounted_for = len(clean) + len(rejected) + duplicates_removed
    if raw_count != accounted_for:
        msg = f'Row counts do not reconcile: {raw_count} in, {accounted_for} accounted for'
        problems.append(msg)

    return problems