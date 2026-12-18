"""Validate the exact public payload before an artifact or Pages publication."""
import json
import math
import os
import re
from datetime import date, datetime
from pathlib import Path
import sys

HEADER = {"schema", "asof", "status", "ranked_total", "rows", "updated_kst", "next_refresh_due_kst"}
FIELDS = {"code", "name", "market", "rank", "score", "areas", "short_term"}
AREAS = {"volume":25, "technical":30, "financial":12.5, "valuation":12.5, "momentum":20}
def require(condition):
    if not condition:
        raise ValueError("Unexpected public ranking payload")
def points(value, limit):
    return type(value) in (float, int) and math.isfinite(value) and 0 <= value <= limit
def validate(data, history=None):
    require(type(data) is dict)
    present = "history_dates" in data
    if history is not None:
        require(present is history)
    require(set(data) == (HEADER | ({"history_dates"} if present else set())) and data["schema"] == "public-screener-1" and data["status"] == "provisional")
    require(type(data["asof"]) is str and date.fromisoformat(data["asof"]).isoformat() == data["asof"])
    for key in ("updated_kst", "next_refresh_due_kst"):
        stamp = datetime.fromisoformat(data[key])
        require(stamp.utcoffset() is not None and stamp.utcoffset().total_seconds() == 32400)
    rows=data["rows"]
    require(type(rows) is list and type(data["ranked_total"]) is int and 0 < len(rows) == data["ranked_total"] <= 10000)
    dates=data.get("history_dates",[])
    if present:
        require(type(dates) is list and 0<len(dates)<=32)
        require(all(type(d) is str and date.fromisoformat(d).isoformat()==d for d in dates))
        require(dates==sorted(set(dates)) and dates[-1]==data["asof"])
        require((date.fromisoformat(dates[-1])-date.fromisoformat(dates[0])).days<=30)
    codes=set()
    for rank,row in enumerate(rows,1):
        require(type(row) is dict and set(row)==(FIELDS | ({'history'} if present else set())))
        require(type(row["code"]) is str and re.fullmatch(r"[0-9A-Z]{6}",row["code"]) and row["code"] not in codes)
        codes.add(row["code"])
        require(type(row["name"]) is str and 0<len(row["name"].strip())<=100 and not any(ord(c)<32 for c in row["name"]))
        require(row["market"] in ("KOSPI","KOSDAQ") and type(row["rank"]) is int and row["rank"]==rank and points(row["score"],100))
        require(type(row["areas"]) is dict and set(row["areas"])==set(AREAS) and all(points(row["areas"][k],v) for k,v in AREAS.items()))
        require(type(row["short_term"]) is bool)
        if present:
            h=row["history"]
            require(type(h) is list and len(h)==len(dates) and h[-1]==rank)
            require(all(v is None or (type(v) is int and 0<v<=10000) for v in h))
def main(candidate, previous=None, history=None):
    new=json.loads(candidate.read_bytes())
    validate(new,history)
    if previous and previous.exists():
        old=json.loads(previous.read_bytes())
        validate(old)
        if new["asof"]<old["asof"]:
            raise ValueError("Refuse older trading date")
        if {k:v for k,v in new.items() if k!="updated_kst"}=={k:v for k,v in old.items() if k!="updated_kst"}:
            candidate.write_bytes(previous.read_bytes())
if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)==3 else None,
         os.environ.get("PUBLIC_HISTORY")=="true")
