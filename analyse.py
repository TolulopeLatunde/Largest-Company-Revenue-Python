import csv
import json
from pathlib import Path

def summarise(rows):
    totals={}
    seen=set()
    for row in rows:
        rank=int(row["Rank"])
        revenue=int(row["Revenue (USD millions)"].replace(",",""))
        if rank<1 or rank in seen or revenue<0:
            raise ValueError("Invalid rank or revenue")
        seen.add(rank)
        industry=row["Industry"].strip()
        totals[industry]=totals.get(industry,0)+revenue
    return [{"industry":k,"revenue_usd_millions":v} for k,v in sorted(totals.items(),key=lambda x:(-x[1],x[0]))]

if __name__ == "__main__":
    with (Path(__file__).parent/"Python Web Scrapping/Company_Revenue.csv.csv").open(encoding="utf-8-sig",newline="") as f:
        print(json.dumps(summarise(csv.DictReader(f)),indent=2))
