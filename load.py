import logging
import sqlite3

log = logging.getLogger(__name__)


def load(clean, rejected, db_path):
    conn = sqlite3.connect(db_path)
    try:
        clean.to_sql('lots_clean', conn, if_exists='replace', index=False)
        rejected.to_sql('lots_rejected', conn, if_exists='replace', index=False)
        log.info('Loaded %d clean and %d rejected rows into %s',
                 len(clean), len(rejected), db_path)
    finally:
        conn.close()