# Log Analyzer

Ek chhota Python CLI tool jo SSH logs mein failed logins dhoondhta hai aur har IP ke hisab se ginta hai.

## Install

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

## Use

    python3 check.py --file sample.log
    python3 check.py --file sample.log --min 2
    python3 check.py --file sample.log --json
    python3 check.py --file sample.log --config config.yaml

## Options

- `--file`: log file ka path (zaroori)
- `--min`: kam az kam itne failed logins wali IP dikhao
- `--json`: output JSON mein do
- `--config`: YAML config file (min_failed aur trusted_ips)

## Note

Sirf apni lab ke logs par chalayen. Asli logs ya passwords repo mein commit na karen.
