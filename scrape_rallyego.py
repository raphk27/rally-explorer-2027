#!/usr/bin/env python3
"""Extrait les épreuves de rallye du calendrier RallyeGo vers data/events.json.
Usage: pip install requests beautifulsoup4 && python scripts/scrape_rallyego.py
"""
import json, re
from pathlib import Path
from datetime import datetime
import requests
from bs4 import BeautifulSoup

URL="https://www.rallyego.com/calendrier-2027/"
MONTHS={"Janvier":1,"Février":2,"Mars":3,"Avril":4,"Mai":5,"Juin":6,"Juillet":7,"Août":8,"Septembre":9,"Octobre":10,"Novembre":11,"Décembre":12}
def main():
    r=requests.get(URL,headers={"User-Agent":"RallyExplorer/1.0 (personal calendar reader)"},timeout=30);r.raise_for_status()
    soup=BeautifulSoup(r.text,"html.parser")
    events=[]; month=""
    # Le calendrier est structuré en lignes de tableau dans la page RallyeGo.
    for tr in soup.select("tr"):
        cells=tr.find_all(["td","th"])
        txt=" ".join(c.get_text(" ",strip=True) for c in cells)
        if not txt: continue
        for m in MONTHS:
            if re.search(rf"\b{m}\s+2027\b",txt,re.I): month=m
        if not month or len(cells)<2: continue
        name_cell=cells[1] if len(cells)>1 else cells[0]
        name=name_cell.get_text(" ",strip=True)
        if not re.search(r"rallye|ronde|rally",name,re.I): continue
        # Exclure les courses de côte et slaloms même si un intitulé contient le mot rallye.
        if re.search(r"course de côte|slalom",name,re.I): continue
        date=cells[0].get_text(" ",strip=True)
        championship=cells[2].get_text(" ",strip=True) if len(cells)>2 else ""
        a=name_cell.find("a",href=True)
        href=a["href"] if a else URL
        if href.startswith("/"): href="https://www.rallyego.com"+href
        if href.startswith("//"): href="https:"+href
        code=(re.search(r"\(([^)]+)\)",name) or [None,""])[1]
        country="International" if code and len(code)>1 and code.isupper() else "France"
        events.append({"id":re.sub(r"[^a-z0-9]+","-",name.lower()).strip("-"),"name":name,"date":date,"month":month,"championship":championship or "À préciser","place":"","country":country,"kind":"Rallye","url":href})
    # Déduplique sur identifiant et conserve l'ordre de la page.
    unique={e["id"]:e for e in events}
    # Fusionne RallyeGo avec les calendriers internationaux déjà présents.
    # Les événements non issus de RallyeGo ne sont jamais supprimés par ce scraper.
    dest=Path(__file__).resolve().parents[1]/"data"/"events.json"
    previous=[]
    if dest.exists():
        try:
            previous=json.loads(dest.read_text(encoding="utf-8")).get("events",[])
        except (json.JSONDecodeError, OSError):
            previous=[]
    merged=[]
    # Conserve les événements mondiaux (WRC, ARA, CRC, NZRC, etc.).
    for event in previous:
        if event.get("source_name") not in ("RallyeGo", "RallyeGo / jeu de départ") and event.get("country") != "France":
            merged.append(event)
    # Conserve aussi les rallyes français préexistants si RallyeGo ne les a pas récupérés.
    scraped_names={re.sub(r"[^a-z0-9]+","",e["name"].lower()) for e in unique.values()}
    for event in previous:
        key=re.sub(r"[^a-z0-9]+","",event.get("name"," ").lower())
        if event.get("country")=="France" and key not in scraped_names:
            merged.append(event)
    merged.extend(unique.values())
    # Déduplication souple nom + pays.
    final={}
    for event in merged:
        key=(re.sub(r"[^a-z0-9]+","",event.get("name"," ").lower()),event.get("country",""))
        final[key]=event
    out={"source":"RallyeGo France + calendriers internationaux","updated_at":datetime.utcnow().isoformat(timespec="seconds")+"Z","events":list(final.values())}
    dest.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"{len(unique)} rallyes écrits dans {dest}")
if __name__=="__main__": main()
