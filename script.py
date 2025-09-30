import requests
import csv
import io
import os
from dotenv import load_dotenv

load_dotenv()
POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
print(POLYGON_API_KEY)
LIMIT=100

url=f'https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'
response =requests.get(url)
tickers=[]

data= response.json()
# print(data['next_url'])
for ticker in data['results']:
    tickers.append(ticker)
    
while ('next_url') in data:
    # next_url = data['next_url']
    # response = requests.get(next_url+f'?apiKey={POLYGON_API_KEY})
    # print('request next page',data['next_url'])
    response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
    data = response.json()
    print(data)
    for ticker in data['results']:
        tickers.append(ticker)

# print(len(tickers))

example_ticker={
'ticker': 'HTAB',
'name': 'Hartford Schroders Tax-Aware Bond ETF',
'market': 'stocks',
'locale': 'us',
'primary_exchange': 'ARCX',
'type': 'ETF',
'active': True,
'currency_name': 'usd',
'cik': '0001501825',
'composite_figi': 'BBG00KN8FJK2',
'share_class_figi': 'BBG00KN8FKD7',
'last_updated_utc': '2025-09-30T06:05:29.845307144Z'
}

# Prepare CSV schema/order from example_ticker
fieldnames = list(example_ticker.keys())
output_csv_path = 'tickers.csv'
with open(output_csv_path, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for ticker in tickers:
            row = {key: ticker.get(key) for key in fieldnames}
            writer.writerow(row)
print(f"Wrote {len(tickers)} rows to {output_csv_path}")
