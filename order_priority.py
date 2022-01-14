import numpy as np
def prioritize_orders(orders, weights=None):
    if weights is None: weights={"revenue":0.25,"margin":0.20,"customer_tier":0.20,"due_urgency":0.20,"sla_risk":0.15}
    scored=[]
    for o in orders:
        scores={}
        scores["revenue"]=min(o.get("revenue",0)/1000,1)
        scores["margin"]=min(o.get("margin_pct",0)/50,1)
        tier_map={"platinum":1.0,"gold":0.75,"silver":0.5,"bronze":0.25}
        scores["customer_tier"]=tier_map.get(o.get("tier","bronze"),0.25)
        days_until_due=o.get("days_until_due",30)
        scores["due_urgency"]=max(0,1-days_until_due/14)
        scores["sla_risk"]=1.0 if o.get("sla_at_risk",False) else 0.0
        total=sum(scores[k]*weights.get(k,0) for k in scores)
        scored.append({**o,"priority_score":round(total,3),"scores":scores})
    return sorted(scored,key=lambda x:-x["priority_score"])
if __name__=="__main__":
    orders=[{"id":"O1","revenue":5000,"margin_pct":35,"tier":"platinum","days_until_due":1,"sla_at_risk":True},
            {"id":"O2","revenue":800,"margin_pct":20,"tier":"silver","days_until_due":7,"sla_at_risk":False},
            {"id":"O3","revenue":2000,"margin_pct":45,"tier":"gold","days_until_due":3,"sla_at_risk":True}]
    for o in prioritize_orders(orders): print(f"{o['id']}: score={o['priority_score']}")
