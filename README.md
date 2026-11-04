# Firmy.cz scraper in Python: export Czech company data and leads to CSV

Firmy.cz scraper API example in Python and Node: get Czech business names, IČO, phones, e-mails, websites, addresses, GPS and ratings from any firmy.cz category through the [Firmy.cz Scraper on Apify](https://apify.com/rel8ble/firmy-cz-scraper).

I built this actor; it's a paid tool on Apify ($0.30 per 1,000 businesses, read from the Apify API on 2026-11-04). This repo is the free example code.

## Quick start

```bash
pip install -r requirements.txt
export APIFY_TOKEN=<YOUR_APIFY_TOKEN>
python example.py --url https://www.firmy.cz/Remesla-a-sluzby/Remesla/Instalaterstvi-a-topenarstvi/Instalaterstvi --region praha --max 50
```

This writes `firmy_cz_companies.csv`, prints how many rows have each contact field, and lists the best-rated companies with an e-mail. To try it for free on the saved rows:

```bash
python example.py --from-json sample-output.json
```

## Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/firmy-cz-scraper").call(run_input={
    "startUrls": ["https://www.firmy.cz/Remesla-a-sluzby/Remesla/Instalaterstvi-a-topenarstvi/Instalaterstvi"],
    "regions": ["praha"],
    "maxResultsPerSearch": 50,
})
for company in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(company["name"], company.get("ico"), company.get("email"))
```

## Node

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/firmy-cz-scraper').call({
    startUrls: ['https://www.firmy.cz/Remesla-a-sluzby/Remesla/Instalaterstvi-a-topenarstvi/Instalaterstvi'],
    regions: ['praha'],
    maxResultsPerSearch: 50,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length);
```

## Input

| Field | What it does |
|---|---|
| `startUrls` | firmy.cz category, region or city pages, or single business pages |
| `regions` | Narrows category URLs to regions such as `praha` or `jihomoravsky`. Empty means the whole country |
| `searchTerms` | Keyword searches, first result page only (about 14 businesses) |
| `maxResultsPerSearch` | Businesses per category-region pair or keyword. Default 100, 0 means all |
| `scrapeDetails` | Default true. Opens each business page for e-mail, all phones, IČO, tags and hours |
| `requireEmail` | Skips businesses without an e-mail. Skipped ones are not charged |

## Output (real row, trimmed, scraped 27 Oct 2026)

```json
{
  "name": "Donerios s.r.o. - Čištění kanalizace 24/7",
  "ico": "05143012",
  "dataBoxId": "eqkwsys",
  "phoneE164": "+420608608962",
  "email": "admin@cisteni24.cz",
  "website": "https://www.cisteni24.cz",
  "categories": [
    "Čištění kanalizací",
    "Revize",
    "Kanalizace",
    "Instalatérství",
    "Služby a řemesla",
    "Komunální a městské služby",
    "Čistírny odpadních vod a kanalizací",
    "Technické služby",
    "Instalatérství a topenářství",
    "Úklid, údržba a čištění",
    "Služby pro dům, byt a zahradu",
    "Vodárenství",
    "Zemní a výkopové práce",
    "Služby pro firmy"
  ],
  "address": "Na Jarově 2424/2, 130 00 Praha, Žižkov",
  "latitude": 50.088044,
  "longitude": 14.490813,
  "rating": 4.4,
  "reviewCount": 10,
  "url": "https://www.firmy.cz/detail/13230427-donerios-s-r-o-cisteni-kanalizace-24-7-praha-zizkov.html",
  "scrapedAt": "2026-10-27T23:41:51.175Z"
}
```

In the 20-row test run this sample comes from (Prague plumbers), all 20 had an IČO, 19 a website and 8 an e-mail. That is one category, so expect other numbers elsewhere. `sample-output.json` here keeps only the 2 incorporated companies from that run, so sole traders' contact details are not in a public repo.

## Limits

- Czechia only.
- Keyword searches return the first result page only, because of firmy.cz's robots.txt. Use category URLs for complete lists.
- E-mail, IČO, tags, hours and social links appear only when the business lists them, and need `scrapeDetails` on.
- Results come in Firmy.cz's order, with paying "recommended" profiles first.
- Check your local e-mail marketing rules before contacting anyone.

## Links

- [Firmy.cz Scraper on Apify](https://apify.com/rel8ble/firmy-cz-scraper)
- [North Data scraper example](https://github.com/Rel8ble/northdata-scraper-python)
- [Gelbe Seiten scraper example](https://github.com/Rel8ble/gelbe-seiten-scraper-python)

Need a custom scraper or a ready dataset? Hire me on Fiverr: https://www.fiverr.com/rel8ble

MIT licensed.
