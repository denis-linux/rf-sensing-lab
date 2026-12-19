import argparse
import csv
import json

def evaluate(rows):
    c = dict(tp=0, tn=0, fp=0, fn=0)
    for truth, pred in rows:
        if truth not in (0, 1) or pred not in (0, 1):
            raise ValueError("Labels must be 0 or 1")
        c[{(1,1):"tp",(0,0):"tn",(0,1):"fp",(1,0):"fn"}[(truth,pred)]] += 1
    tp, tn, fp, fn = (c[k] for k in ("tp","tn","fp","fn"))
    n = sum(c.values())
    if not n:
        raise ValueError("Empty dataset")
    def ratio(a,b):
        return a/b if b else None
    return dict(c, n=n, accuracy=ratio(tp+tn,n),
                false_positive_rate=ratio(fp,fp+tn),
                false_negative_rate=ratio(fn,fn+tp))

def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--csv")
    args = parser.parse_args()
    if args.demo:
        rows = [(0,0),(0,1),(1,1),(1,0),(0,0),(1,1)]
        source = "synthetic_demo"
    else:
        with open(args.csv, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            if not {"truth","prediction"}.issubset(reader.fieldnames or []):
                parser.error("CSV requires truth,prediction columns")
            rows = [(int(r["truth"]),int(r["prediction"])) for r in reader]
        source = "user_supplied_labels"
    print(json.dumps({"source":source, **evaluate(rows)}, indent=2))

if __name__ == "__main__":
    main()
