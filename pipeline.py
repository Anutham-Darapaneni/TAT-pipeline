import argparse
import logging
import sys

from checks import run_checks
from extract import extract_csv, extract_owners
from load import load
from transform import clean_lots

LOG_FORMAT = '%(asctime)s %(levelname)s %(name)s: %(message)s'


def parse_args():
    parser = argparse.ArgumentParser(description='TAT ETL pipeline')
    parser.add_argument(
        '--input',
        default='data/raw/lots.csv',
        help='path to the lot CSV',
    )
    parser.add_argument(
        '--db',
        default='data/tat.db',
        help='path to the SQLite database',
    )
    return parser.parse_args()


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format=LOG_FORMAT,
        handlers=[
            logging.FileHandler('pipeline.log'),
            logging.StreamHandler(),
        ],
    )


def run(input_path, db_path):
    log = logging.getLogger('pipeline')
    raw = extract_csv(input_path)
    owners = extract_owners()
    clean, rejected, dups = clean_lots(raw, owners)

    problems = run_checks(len(raw), clean, rejected, dups)
    if problems:
        for problem in problems:
            log.error('CHECK FAILED: %s', problem)
        return False

    load(clean, rejected, db_path)
    log.info('Pipeline finished successfully')
    return True


def main():
    args = parse_args()
    setup_logging()
    log = logging.getLogger('pipeline')
    try:
        ok = run(args.input, args.db)
    except Exception:
        log.exception('Pipeline failed')
        sys.exit(1)
    if not ok:
        sys.exit(1)


if __name__ == '__main__':
    main()