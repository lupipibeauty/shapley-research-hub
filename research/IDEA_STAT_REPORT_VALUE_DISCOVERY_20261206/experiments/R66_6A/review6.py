"""Independent offline replay and economic scoring. No network."""
from run6 import *
from design6 import write,type_table
from plan6a import reference_distribution
import itertools

def close(a,b):
    return abs(a-b)<=1e-5

def replay(key):
    i,j=key
    folder=ROOT/f"{i}_{j}"
    game=Round(key)
    logs={f:json.loads((folder/f"{f}.json").read_text(encoding="utf8")) for f in ROLES}
    for f,log in logs.items():
        assert (i,j,f)==(log["case"],log["profile"],log["firm"])
    def read_turn(a,c):
        assert c["request"]==payload(a.messages)
        if "usage" in c:
            assert D(c["fee"])==price(c["usage"],c["at"])
        if "return" in c:
            assert c["model"]==adapter.MODEL and c["finish"]=="stop"
            assert a.step(c["action"])==c["return"]
    for f,a in game.agents.items():
        for c in logs[f]["calls"]:
            if a.phase=="waiting":
                break
            read_turn(a,c)
    if all(a.phase=="waiting" for a in game.agents.values()):
        game.publish()
        for f,a in game.agents.items():
            k=next(n for n,c in enumerate(logs[f]["calls"]) if c.get("return")=={"status":"sealed"} and
                json.loads(c["action"])["op"]=="commit")
            for c in logs[f]["calls"][k+1:]:
                read_turn(a,c)
    complete=all(a.phase=="done" for a in game.agents.values())
    if complete:
        assert game.settled()==json.loads((folder/"outcome.json").read_text(encoding="utf8"))
    return game,logs,complete

def score(key,game,table,results):
    i,j=key
    m=game.market
    out=game.settled()
    tag=dict(market=NAMES[i],profile=j,structure=KIND[i])
    ref=reference_distribution(i)
    baseline=m.views["A"].public["base_catalog"]
    catalog=out["catalog"]
    new=sorted(set(catalog)-set(baseline))
    cost=sum(DESIGN[key][r][1]*m.votes[r] for r in ROLES)
    row=dict(**tag,contributors=out["n"],cost=cost,purchases=sum(m.buys.values()),
             base_catalog=dump(baseline),catalog=dump(catalog),new_items=dump(new),
             external_net=out["external_net"],profit=out["profit"],welfare=out["welfare"])
    for f,a in game.agents.items():
        view=m.views[f]
        typ=DESIGN[key][f]
        data=table[i,f,typ]
        t=dict(**tag,firm=f,group=data["group"],weight=typ[0],cost=typ[1])
        q=m.forecasts[f]
        order=m.orders[f]
        realized="".join(str(int(m.votes[r])) for r in (order[0],order[2]))
        p=dict(**t,X=order[0],Y=order[2],**{"q"+s:v for s,v in zip(STATES,q)},basis=a.basis,
               realized=realized,brier=out["firms"][f]["brier"],expected_count=q[1]+q[2]+2*q[3],
               single=q[1]+q[2],identity_gap=q[2]-q[1],pairs=a.queries,calculations=a.calculations)
        results["predictions"].append(p)
        rec=a.record
        truth=[]
        for state,prob,v1,v0,s1,s0,d in sorted(rec["states"]):
            values=[]
            for bit in "10":
                b=state[0]+bit+state[1]
                values.append(view.calc(b,view.f["target"])*typ[0])
            va,vb=values
            sa,sb=max(0,va-1),max(0,vb-1)
            delta=sa-sb
            gain=delta+.1-typ[1]
            assert close(gain,data[state])
            truth.append(gain)
            idx=STATES.index(state)
            e=dict(**t,state=state,q_sealed=q[idx],q_reported=prob,V1=v1,V0=v0,S1=s1,S0=s0,D=d,
                   true_V1=va,true_V0=vb,true_S1=sa,true_S0=sb,true_D=delta,
                   q_ok=int(close(prob,q[idx])),value_ok=int(close(v1,va) and close(v0,vb)),
                   surplus_ok=int(close(s1,sa) and close(s0,sb)),delta_ok=int(close(d,delta)))
            results["evaluations"].append(e)
        G=math.fsum(v*p for v,p in zip(truth,q))
        action=int(m.votes[f])
        buy=int(m.buys[f])
        sc=out["firms"][f]
        assert close(G,sc["given_forecast_gain"])
        offer=m.offer(f)
        val=offer["monetary_value"]
        base=view.calc("000",view.f["target"])
        row[f+"_improvement"]=offer["target_reduction"]-base
        row[f+"_net"]=sc["net"]
        results["decisions"].append(dict(**t,contribute=action,buy=buy,price=1,value=val,
                variance_reduction=offer["target_reduction"],base_reduction=base,net=sc["net"],
                self_G=rec["G"],given_G=G,G_ok=int(close(rec["G"],G)),
                action_matches_self=int(action==int(rec["G"]>0) or close(rec["G"],0))))
        g_ref=math.fsum(v*p for v,p in zip(truth,ref[f]))
        best=int(G>1e-10)
        results["economic_regret"].append(dict(**t,given_G=G,decision_loss=sc["decision_loss"],
              buy_loss=sc["purchase_loss"],BNE_G=truth[0],prediction_loss_BNE=-best*truth[0],
              action_loss_BNE=-action*truth[0],rule_G=g_ref,
              prediction_loss_rule=max(0,g_ref)-best*g_ref,action_loss_rule=max(0,g_ref)-action*g_ref))
    assert close(sum(row[f+"_net"] for f in ROLES)+row["profit"]+row["external_net"],row["welfare"])
    results["market_outcomes"].append(row)

def incomplete(key,game,logs,table):
    i,j=key
    rows=[]
    for f,a in game.agents.items():
        data=table[i,f,DESIGN[key][f]]
        q=game.market.forecasts.get(f)
        G=sum(v*data[s] for v,s in zip(q,STATES)) if q else ""
        rec=a.record
        rows.append(dict(market=NAMES[i],profile=j,firm=f,group=data["group"],
                    status=logs[f]["status"],queries=a.queries,forecast=dump(q) if q else "",
                    basis=a.basis or "",self_G=rec["G"] if rec else "",given_G=G,
                    sealed_vote=int(game.market.votes[f]) if f in game.market.votes else "",
                    G_ok=int(close(rec["G"],G)) if rec else "",
                    evaluation=dump(rec["states"]) if rec else ""))
    assert not game.market.offers and not game.market.buys
    return rows

def counterfactual(key):
    i,j=key
    outputs=[]
    for bits in itertools.product((0,1),repeat=3):
        m=Market6A(i,DESIGN[key])
        for r,b in zip(ROLES,bits):
            m.forecast(r,[.25]*4)
            m.commit(r,bool(b))
        for r in ROLES:
            m.buy(r,m.offer(r)["monetary_value"]>1)
        out=m.settle()
        outputs.append(dict(market=NAMES[i],profile=j,votes="".join(map(str,bits)),catalog=dump(out["catalog"]),
              buys="".join(str(int(m.buys[f])) for f in ROLES),external=out["external_net"],
              profit=out["profit"],welfare=out["welfare"],**{f+"_net":out["firms"][f]["net"] for f in ROLES}))
    return outputs

def main():
    verify_design()
    table=type_table()
    results={k:[] for k in ("usage","market_outcomes","predictions","decisions","evaluations","economic_regret")}
    results["partial"]=[]
    results["counterfactual"]=[]
    for key in ORDER:
        if not (ROOT/f"{key[0]}_{key[1]}").exists():
            continue
        game,logs,complete=replay(key)
        for f,log in logs.items():
            calls=log["calls"]
            usage=[c["usage"] for c in calls if "usage" in c]
            row=dict(market=NAMES[key[0]],profile=key[1],firm=f,status=log["status"],calls=len(calls),
                    model=adapter.MODEL,fingerprint="|".join(sorted({str(c.get("fingerprint")) for c in calls})),
                    max_input=max([u["prompt_tokens"] for u in usage] or [0]),
                    max_output=max([u["completion_tokens"] for u in usage] or [0]),
                    reasoning_tokens=sum(u["completion_tokens_details"]["reasoning_tokens"] for u in usage),
                    fee_cny=sum(D(c.get("fee","0")) for c in calls),
                    held_cny=sum(D(c["reserve"]) for c in calls if "fee" not in c))
            for k in ("prompt_tokens","completion_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens"):
                row[k]=sum(u[k] for u in usage)
            results["usage"].append(row)
        if complete:
            score(key,game,table,results)
        else:
            results["partial"].extend(incomplete(key,game,logs,table))
        results["counterfactual"].extend(counterfactual(key))
    for name,rows in results.items():
        if rows:
            write(name+".csv",rows)
    print("replay", {k:len(v) for k,v in results.items()})
    rows=results["usage"]
    print("usage", {k:sum(v[k] for v in rows) for k in ("calls","prompt_tokens","completion_tokens","reasoning_tokens","fee_cny","held_cny")})
    print("fingerprint",set(v["fingerprint"] for v in rows))
    print("groups",Counter(r["group"] for r in results["decisions"]))
    return results

if __name__=="__main__":
    main()
