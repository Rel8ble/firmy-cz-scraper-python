"""Export Czech companies from Firmy.cz to CSV and keep the ones you can contact.

Usage:
  python example.py --url https://www.firmy.cz/Remesla-a-sluzby/Remesla/Instalaterstvi-a-topenarstvi/Instalaterstvi --region praha --max 50
  python example.py --from-json sample-output.json
"""
import argparse
import csv
import json
import os
import sys

COLUMNS = ["name", "ico", "phoneE164", "email", "website", "city", "postalCode",
           "rating", "reviewCount", "url"]


def fetch(args):
    from apify_client import ApifyClient

    client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))
    run = client.actor("rel8ble/firmy-cz-scraper").call(run_input={
        "startUrls": args.url,
        "regions": args.region,
        "maxResultsPerSearch": args.max,
    })
    return list(client.dataset(run["defaultDatasetId"]).iterate_items())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--url", action="append", default=[], help="firmy.cz category URL, repeatable")
    p.add_argument("--region", action="append", default=[], help="praha, jihomoravsky, ...")
    p.add_argument("--max", type=int, default=50)
    p.add_argument("--from-json", help="read saved results instead of calling the actor")
    args = p.parse_args()

    if args.from_json:
        with open(args.from_json, encoding="utf-8") as f:
            rows = json.load(f)
    else:
        if not args.url:
            p.error("give --url or --from-json")
        rows = fetch(args)

    with open("firmy_cz_companies.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    n = len(rows) or 1
    print(f"{len(rows)} companies -> firmy_cz_companies.csv")
    for field in ("ico", "phoneE164", "email", "website"):
        have = sum(1 for r in rows if r.get(field))
        print(f"  {field:10} {have}/{len(rows)} ({100 * have // n}%)")

    with_email = [r for r in rows if r.get("email")]
    print(f"\nWith an e-mail, best rated first ({len(with_email)}):")
    with_email.sort(key=lambda r: (r.get("rating") or 0, r.get("reviewCount") or 0), reverse=True)
    for r in with_email[:10]:
        print(f"  {r.get('rating')} ({r.get('reviewCount')} reviews)  {r['name']}  IC {r.get('ico')}")


if __name__ == "__main__":
    main()
