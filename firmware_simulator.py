from pathlib import Path
from datetime import datetime
import csv, sys

REQUIRED = ["sample_id","timestamp","sensor","value","threshold","status"]
SENSORS = {"voltage","current","temperature"}
STATUSES = {"open","pending","closed"}

def validate(row, line):
    errors=[]
    for field in REQUIRED:
        if field not in row or str(row[field]).strip()=="":
            errors.append(f"Line {line}: missing/empty {field}")
    if errors: return errors
    if row["sensor"].lower() not in SENSORS:
        errors.append(f"Line {line}: unsupported sensor {row['sensor']}")
    if row["status"].lower() not in STATUSES:
        errors.append(f"Line {line}: invalid status {row['status']}")
    try: datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
    except ValueError: errors.append(f"Line {line}: invalid ISO-8601 timestamp")
    try:
        if float(row["value"]) < 0 or float(row["threshold"]) < 0:
            errors.append(f"Line {line}: negative value or threshold")
    except ValueError: errors.append(f"Line {line}: value and threshold must be numeric")
    return errors

def simulate(row, previous="START"):
    state = "ALERT" if float(row["value"]) > float(row["threshold"]) else "NORMAL"
    result = dict(row)
    result["threshold_exceeded"] = str(state=="ALERT").lower()
    result["firmware_state"] = state
    result["state_transition"] = f"{previous}->{state}"
    return result, state

def run(source, destination):
    source=Path(source); destination=Path(destination)
    with source.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f)
        if reader.fieldnames is None or not set(REQUIRED).issubset(reader.fieldnames):
            raise ValueError("Required CSV columns are missing")
        records=list(reader)
    if not records: raise ValueError("Input CSV contains zero data records")
    output=[]; errors=[]; previous="START"
    for line,row in enumerate(records,2):
        problems=validate(row,line)
        if problems: errors.extend(problems); continue
        result,previous=simulate(row,previous); output.append(result)
    fields=REQUIRED+["threshold_exceeded","firmware_state","state_transition"]
    with destination.open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader(); writer.writerows(output)
    alerts=sum(r["firmware_state"]=="ALERT" for r in output)
    normals=sum(r["firmware_state"]=="NORMAL" for r in output)
    log=(f"Input: {source.name}\nRecords read: {len(records)}\nProcessed: {len(output)}\n"
         f"Rejected: {len(errors)}\nNORMAL: {normals}\nALERT: {alerts}\n"
         f"Errors: {'; '.join(errors) if errors else 'None'}\nSimulation completed.\n")
    (destination.parent/"execution-log.txt").write_text(log,encoding="utf-8")
    print(log)
    return len(output),normals,alerts

if __name__=="__main__":
    folder=Path(__file__).resolve().parent
    src=Path(sys.argv[1]) if len(sys.argv)>1 else folder/"practice-data.csv"
    dst=Path(sys.argv[2]) if len(sys.argv)>2 else folder/"simulator-output.csv"
    run(src,dst)
