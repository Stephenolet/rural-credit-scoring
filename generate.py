"""Generate wholly fictional portfolio data. No external files are read."""
import argparse, csv, random
from pathlib import Path

def generate(kind, out):
    r = random.Random(42)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    if kind == "markets":
        rows = [{"market_id":f"M{i:02}", "x_km":round(r.uniform(0,40),2), "y_km":round(r.uniform(0,40),2)} for i in range(1,9)]
    else:
        rows = []
        for i in range(1,181):
            zone = ["Zone A","Zone B","Zone C"][i % 3]
            area = round(r.uniform(.3,4),2)
            yield_t = round(max(.4, 1.2 + .22*area + r.gauss(0,.35)),2)
            loan = r.randrange(30,301,10)
            repaid = min(loan, round(loan*r.uniform(.35,1.1),2))
            enrolled = int(r.random() < .62)
            rows.append({"farm_id":f"F{i:03}", "zone":zone, "area_ha":area,
                "yield_t_ha":yield_t, "loan_units":loan, "repaid_units":repaid,
                "food_groups":r.randint(2,9), "coping_days":r.randint(0,7),
                "x_km":round(r.uniform(0,40),2), "y_km":round(r.uniform(0,40),2),
                "enrolled":enrolled, "season":"Season 1" if i%2 else "Season 2"})
        fields = {
          "yield":["farm_id","zone","area_ha","yield_t_ha","season"],
          "credit":["farm_id","zone","area_ha","loan_units","repaid_units"],
          "food":["farm_id","zone","season","food_groups","coping_days"],
          "farms":["farm_id","zone","x_km","y_km"],
          "kpi":["farm_id","zone","loan_units","repaid_units","enrolled"],
          "adoption":["farm_id","zone","season","enrolled"],
          "monitoring":["farm_id","zone","season","area_ha","yield_t_ha","enrolled"]
        }[kind]
        rows = [{k:row[k] for k in fields} for row in rows]
    with (out / (kind+".csv")).open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("kind",choices=["yield","credit","food","farms","markets","kpi","adoption","monitoring"])
    p.add_argument("--out",default="data")
    a=p.parse_args(); generate(a.kind,a.out)
