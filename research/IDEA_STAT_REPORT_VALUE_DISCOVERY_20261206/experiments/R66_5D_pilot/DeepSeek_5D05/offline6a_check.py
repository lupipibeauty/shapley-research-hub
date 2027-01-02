"""Offline compatibility check for the proposed 6A treatment, no transport."""
from tools12 import Session12, dump, STATES
from plan6a import profile_plan, Market6A, ROLES


def check():
    count, firms = 0, 0
    for case, index, types in profile_plan():
        market = Market6A(case, types)
        for firm in ROLES:
            view = market.public(firm)
            assert "independent_probabilities" not in view
            assert "sandbox_only_peer_counts" not in dump(view)
            agent = Session12((case, 0, 0))
            agent.g = market.views[firm]
            rows = []
            for st in STATES:
                op = dict(op="inspect_pair", X=int(st[0]), Y=int(st[1]))
                result = agent.step(dump(op))
                assert result["state"] == st and result["weight"] == types[firm][0]
                v1, v0 = [result[k]["monetary_value"] for k in ("B_join","B_exit")]
                s1, s0 = max(0,v1-1), max(0,v0-1)
                rows.append([st,.25,v1,v0,s1,s0,s1-s0])
            # Test fixture only. The forecast is an independent sealed action.
            market.forecast(firm,[.25]*4)
            assert agent.step(dump(dict(op="evaluate",states=rows,G=0))) == {"status":"recorded"}
            assert not market.offers
            firms += 1
        for firm in ROLES:
            assert market.commit(firm, firm=="B")=={"status":"sealed"}
            if len(market.votes)<3:
                assert not market.offers
        for firm in ROLES:
            market.buy(firm,market.offer(firm)["monetary_value"]>1)
        market.settle()
        count+=1
    print("Offline compatibility:",count, "profiles,",firms,"private views,",4*firms,"pairs")
    assert (count,firms)==(48,144)

if __name__=="__main__":
    check()
