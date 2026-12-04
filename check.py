import re
import json
import argparse
import yaml
from collections import Counter

# Option parse karna
parser = argparse.ArgumentParser(description="Failed SSH logins ginne wali script")
parser.add_argument("--file", required=True, help="Log file ka path")
parser.add_argument("--min", type=int, default=None, help="Kam az kam itne failed logins wali IP dikhao")
parser.add_argument("--json", action="store_true", help="Output JSON format mein do")
parser.add_argument("--config", help="YAML config file ka path")
args = parser.parse_args()

# Config padhna (agar di gayi ho)
config = {}
if args.config:
    with open(args.config) as c:
        config = yaml.safe_load(c)

# --min terminal se mila to wo, warna config se, warna 1
min_failed = args.min if args.min is not None else config.get("min_failed", 1)
trusted = config.get("trusted_ips", [])

ip_count = Counter()

with open(args.file) as f:
    for line in f:
        if "Failed password" in line:
            match = re.search(r"from (\S+) port", line)
            if match:
                ip_count[match.group(1)] += 1

# Trusted IPs hatao aur min se kam wali IPs bhi hatao
result = {
    ip: count
    for ip, count in ip_count.most_common()
    if count >= min_failed and ip not in trusted
}

if args.json:
    print(json.dumps(result, indent=2))
else:
    for ip, count in result.items():
        print(ip, "->", count, "failed logins")
