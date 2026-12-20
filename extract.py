import logging
import time

import pandas as pd
import requests

log = logging.getLogger(__name__)

def extract_csv(path):
    log.info('Reading %s' , path)
    df = pd.read_csv(path)
    log.info(' Read %d rows from the CSV', len(df))
    return df

def get_json(url, retries=3):
    '''Call an API and return its JSON, retrying if it fails.'''
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url,timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as exc:
            log.warning('Attempt %d of %d failed: %s', attempt, retries, exc)
            if attempt ==retries:
                raise
            time.sleep(2 ** attempt)  #wait 2s, then 4s: exponential backoff


def extract_owners(url='https://jsonplaceholder.typicode.com/users'):
    data = get_json(url)
    owners = pd.json_normalize(data)[['id', 'name', 'company.name']]
    owners = owners.rename(columns={
        'id': 'owner_id',
        'name': 'owner_name',
        'company.name': 'owner_company',
        })
    log.info('Got %d owners from the API', len(owners))
    return owners