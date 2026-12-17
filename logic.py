from itertools import combinations, permutations
def tickets(order):
    nums=[int(x[0]) for x in order]
    core=set(nums[:3])
    pairs=[p for p in combinations(nums,2) if core.intersection(p)]
    triples=[p for p in combinations(nums,3) if len(core.intersection(p))>=2]
    frames={int(x[0]):x[1] for x in order}
    framepairs=[(int(frames[a]),int(frames[b])) for a,b in pairs if frames[a] and frames[b]]
    raw=[[(x,) for x in (nums[:1] if len(nums)<=3 else nums)],[(x,) for x in nums],framepairs,pairs,pairs,
         [p for pair in pairs for p in permutations(pair)],triples,[p for triple in triples for p in permutations(triple)]]
    return [list(dict.fromkeys(tuple(v) if k in (5,7) else tuple(sorted(v)) for v in group)) for k,group in enumerate(raw)]

def profile(order):
    base=order[:5]
    rest=order[5:]
    outside=[]
    for low,high in [(6,9),(10,99)]:
        match=next((x for x in rest if low<=x[3]<=high),None)
        if match: outside.append(match)
    wide=(base+outside+[r for r in rest if r not in outside])[:7]
    return dict(field=order,plans=[dict(top=o,groups=tickets(o)) for o in [order[:3],base,wide]])

