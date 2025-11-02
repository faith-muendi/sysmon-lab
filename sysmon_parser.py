#!/usr/bin/env python3
"""
Lightweight Sysmon CSV -> parsed CSV converter.
Expects CSV with header containing: TimeCreated, Id, Message
Message is the XML event exported by Get-WinEvent (Sysmon).
Outputs sysmon_parsed_report.csv with columns:
 EventID, Time, Image, ParentImage, CommandLine, Hashes
"""
import csv
import xml.etree.ElementTree as ET
import sys
from collections import Counter

INPUT = "sysmon_events.csv"
OUT = "sysmon_parsed_report.csv"

def parse_event_xml(xmltext):
    # xmltext may be quoted; strip surrounding whitespace/quotes
    if not xmltext:
        return {}
    xmltext = xmltext.strip()
    # remove wrapping double quotes if present
    if xmltext.startswith('"') and xmltext.endswith('"'):
        xmltext = xmltext[1:-1]
    # Some CSV exports escape quotes inside; replace doubled quotes with single
    xmltext = xmltext.replace('""', '"')
    try:
        root = ET.fromstring(xmltext)
    except Exception:
        return {}
    data = {}
    # EventID
    ev = root.find('.//{http://schemas.microsoft.com/win/2004/08/events/event}EventID')
    if ev is None:
        # try without namespace
        ev = root.find('.//EventID')
    if ev is not None and ev.text:
        data['EventID'] = ev.text.strip()
    # Time from System/TimeCreated SystemTime attr
    t = root.find('.//{http://schemas.microsoft.com/win/2004/08/events/event}TimeCreated')
    if t is None:
        t = root.find('.//TimeCreated')
    if t is not None:
        st = t.get('SystemTime') or t.get('TimeCreated') or ''
        data['Time'] = st
    # EventData/Data nodes
    for ed in root.findall('.//{http://schemas.microsoft.com/win/2004/08/events/event}EventData'):
        for d in ed.findall('{http://schemas.microsoft.com/win/2004/08/events/event}Data'):
            name = d.get('Name')
            if name:
                data[name] = (d.text or '').strip()
    # fallback: find any Data nodes without namespace
    for ed in root.findall('.//EventData'):
        for d in ed.findall('Data'):
            name = d.get('Name')
            if name and name not in data:
                data[name] = (d.text or '').strip()
    return data

def main():
    rows = []
    counts = Counter()
    try:
        with open(INPUT, newline='', encoding='utf-8', errors='ignore') as fh:
            reader = csv.DictReader(fh)
            headers = reader.fieldnames or []
            # basic header check
            if not any(h.lower() in ('message','id','timecreated') for h in headers):
                print("Warning: CSV headers look unusual:", headers, file=sys.stderr)
            for r in reader:
                msg = r.get('Message') or r.get('message') or ''
                parsed = parse_event_xml(msg)
                # get event id/time fallback to CSV columns
                eventid = parsed.get('EventID') or r.get('Id') or r.get('id') or ''
                time = parsed.get('Time') or r.get('TimeCreated') or r.get('Time') or r.get('timecreated') or r.get('TimeCreated') or ''
                image = parsed.get('Image','')
                parent = parsed.get('ParentImage','')
                cmd = parsed.get('CommandLine','')
                hashes = parsed.get('Hashes','')
                rows.append({
                    'EventID': eventid,
                    'Time': time,
                    'Image': image,
                    'ParentImage': parent,
                    'CommandLine': cmd,
                    'Hashes': hashes
                })
                counts[eventid or 'Unknown'] += 1
    except FileNotFoundError:
        print(f"ERROR: Input file {INPUT} not found in working dir ({sys.path[0]}).", file=sys.stderr)
        sys.exit(2)

    # write output
    with open(OUT, 'w', newline='', encoding='utf-8') as of:
        fieldnames = ['EventID','Time','Image','ParentImage','CommandLine','Hashes']
        w = csv.DictWriter(of, fieldnames=fieldnames)
        w.writeheader()
        for row in rows:
            w.writerow(row)

    print("Wrote", len(rows), "parsed events to", OUT)
    print("EventID counts:")
    for k,v in counts.most_common():
        print(" ", k if k else "Unknown:", v)

if __name__ == '__main__':
    main()
