#!/usr/bin/env python3
"""SupraTransformer and Quantum Artificial Superintelligence.
Cristóbal Adolfo Cortés-Monroy Vicencio, XIMIOX LAB (2026).
Public reference listings. Python 3.12.16, standard library only.
Run with -json or --json to obtain a machine-readable report on stdout.
"""
import argparse
from contextlib import redirect_stdout
import hashlib
import io
import json
import math
from pathlib import Path
import platform
import sys
import traceback


def appendix_A1():
    from itertools import product
    from collections import Counter
    P,U,F = 1,0,-1
    def decide(g):
        if F in g: return 'ROLLBACK'
        if U in g: return 'HOLD'
        return 'COMMIT'

    def oracle(g):
        return {-1:'ROLLBACK', 0:'HOLD', 1:'COMMIT'}[min(g)]

    def sweep(n):
        count = Counter()
        for g in product((F,U,P), repeat=n):
            d = decide(g)
            assert d == oracle(g)
            count[d] += 1
        assert count == dict(COMMIT=1, HOLD=2**n-1,
                             ROLLBACK=3**n-2**n)
        return dict(count)

    gates = ('TYPE EXPR OBS REAL CAP COMP VER SOUND '
             'ROBUST SAFE AUTH NR ANCHOR').split()
    def receipt(i):
        g = [P]*13
        if i % 3 == 1: g[i % 13] = U
        if i % 3 == 2: g[i % 13] = F
        return dict(run=i, pre=i+20, check='V0',
                    gates=dict(zip(gates,g)), decision=decide(g))

    def valid(r,i):
        if type(r) is not dict or set(r) != set(receipt(i)):
            return False
        if type(r['run']) is not int or r['run'] != i: return False
        if type(r['pre']) is not int or r['pre'] != i+20: return False
        if r['check'] != 'V0': return False
        g = r['gates']
        if type(g) is not dict or set(g) != set(gates): return False
        if not all(type(v) is int and v in (F,U,P)
                   for v in g.values()): return False
        return r['decision'] == oracle(g.values())

    reject = Counter()
    for i in range(10):
        assert valid(receipt(i),i)
        for k in range(5):
            r = receipt(i)
            if k == 0: r['gates'].pop(gates[i])
            if k == 1: r['gates'][gates[i]] = 2
            if k == 2: r['pre'] += 1
            if k == 3: r['check'] = 'candidate'
            if k == 4:
                r['decision'] = ('HOLD' if r['decision']=='COMMIT'
                                 else 'COMMIT')
            assert not valid(r,i)
            reject[k] += 1
    assert list(reject.values()) == [10]*5
    print('CRAS', sweep(13), 'invalid', dict(reject))


def appendix_A2():
    from itertools import product
    from fractions import Fraction as Q
    X = list(product(range(2),repeat=3))
    def bit(f,i): return (f>>i)&1
    def key(x,s):
        t,a,b=x
        p=(a,b,a^b)
        return (t,)+tuple(p[i] for i in range(3) if bit(s,i))
    def factors(f,s):
        d={}
        for i,x in enumerate(X):
            k=key(x,s)
            if d.setdefault(k,bit(f,i))!=bit(f,i): return False
        return True
    def pairs(f,s):
        return all(key(x,s)!=key(y,s) or bit(f,i)==bit(f,j)
                   for i,x in enumerate(X) for j,y in enumerate(X))
    cost=lambda s: sum(bit(s,j) for j in range(3))
    order=sorted(range(8),key=cost)
    for f in range(256):
        assert factors(f,3)
        feasible={s for s in order if factors(f,s)}
        assert feasible=={s for s in order if pairs(f,s)}
        for b in range(4):
            ok=[s for s in order if s in feasible and cost(s)<=b]
            best=min((cost(s) for s in feasible if cost(s)<=b),
                     default=None)
            assert (cost(ok[0]) if ok else None)==best
    print('A-C',256*8,256,256*4)

    def law(hidden,leak):
        states={():Q(1)}
        for j in range(4):
            new={}
            for h,p in states.items():
                a=sum(h)%2
                q=Q(1+a+(hidden if leak else 0),4)
                for y in (0,1): new[h+(y,)]=p*(q if y else 1-q)
            states=new
        return states
    assert law(0,False)==law(1,False)!=law(1,True)
    def step(n,log,base,g):
        assert len(log)==n
        if n==base and all(v==1 for v in g):
            return n+1,log+(n+1,)
        return n,log
    for n,base,g in product(range(4),range(4),
                            product((-1,0,1),repeat=3)):
        log=tuple(range(1,n+1))
        v,L=step(n,log,base,g)
        assert L[:n]==log and len(L)==v and v==n+int(
            base==n and min(g)==1)
    print('D-E',16,432)


def appendix_B1():
    from itertools import product
    X = list(product((0,1), repeat=3))
    mask = 255
    def bit(f,i): return (f >> i) & 1
    projections = [sum(x[j]<<i for i,x in enumerate(X))
                   for j in range(3)]
    def closure(extra):
        s = {0, mask, *projections}
        while True:
            t = s.copy()
            for a,b in product(s,repeat=2):
                t.update([a&b,a|b])
                if extra: t.add(a & (mask ^ b))
            if t == s: return s
            s = t

    def monotone(f):
        return all(bit(f,i) <= bit(f,j)
                   for i in range(8) for j in range(8) if i&j==i)
    old, new = closure(False), closure(True)
    assert old == {f for f in range(256) if monotone(f)}
    assert len(old)==20 and new == set(range(256))
    checks = 0
    for f in new:
        terms = [X[i] for i in range(8) if bit(f,i)]
        for j,x in enumerate(X):
            dnf = any(all((v if b else 1-v) for v,b in zip(x,t))
                      for t in terms)
            assert dnf == bit(f,j)
            checks += 1
    print('E06.3',len(old),len(new),len(new-old),checks)

    def anchored(graph,roots,target):
        # Edges point from a claim to its premises.
        ok = set(roots)
        while True:
            add = {n for n,p in graph.items() if p and set(p)<=ok}
            if add <= ok: return target in ok
            ok.update(add)
    assert anchored({'a':['v'],'b':['a']},{'v'},'b')
    assert not anchored({'a':['b'],'b':['a','v']},{'v'},'b')
    assert not anchored({'b':['v','q']},{'v'},'b')
    assert not anchored({'b':[]},{'v'},'b')
    print('anchor',4)


def appendix_B2():
    from itertools import product
    from cmath import exp,pi
    def bridge(n,alphabet):
        passed=0
        for g in product(alphabet,repeat=n):
            assert (min(g)==1)==(sum(x!=1 for x in g)==0)
            passed+=int(min(g)==1)
        assert passed==1
        print('gates',n,len(alphabet)**n,passed)
    bridge(12,(0,1))
    bridge(12,(-1,0,1))
    bridge(15,(0,1))

    B=list(product((0,1),repeat=3))
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))%2
    def form(a,b,m):
        return sum(c*(a[i]*b[j]+a[j]*b[i])
                   for c,(i,j) in zip(m,[(0,1),(0,2),(1,2)]))%2
    z=B[0]
    count=0
    for m,u,v,c in product(B,B,B,(0,1)):
        def F(a,b): return form(a,b,m)^dot(u,a)^dot(v,b)^c
        for a,b in product(B,B):
            assert F(a,b)^F(a,z)^F(z,b)^F(z,z)==form(a,b,m)
            count+=1
    print('06B',count)

    # Spectral data T=diag(lam), in the Fourier basis.
    worst=0
    for n in range(2,9):
        lam=[2*j-n+1 for j in range(n)]
        def R(j,k):
            return sum(t*exp(2j*pi*h*(k-j)/n)
                       for h,t in enumerate(lam))/n
        def H(j,k): return -1j*R(j,k)/(k-j) if k!=j else 0
        for j,k in product(range(n),repeat=2):
            worst=max(worst,abs(1j*H(j,k)*(k-j)-R(j,k)),
                      abs(H(j,k)-H(k,j).conjugate()))
    assert worst<1e-12
    print('commutator',worst)

    def xor_gate(f,x,y): return (x,y^((f>>x)&1))
    for f in range(65536):
        for x in range(16):
            for y in (0,1):
                t,b=xor_gate(f,x,y)
                assert xor_gate(f,t,b)==(x,y)
    print('involution',65536*32)


def appendix_C():
    # Physical basis |s> tensor |b>, s=0,...,255 and b=0,1.
    # W_p : |0> -> sum_s p_s |s> on the syndrome register.
    # The list contains columns of isometries on the code only.
    from itertools import product
    S=range(256)
    basis=[[int(t==s) for t in S] for s in S]
    uniform=[1/16]*256
    phase=[(1j**s)/16 for s in S]
    laws=[[(1,p)] for p in basis+[uniform,phase]]
    laws.append([(0.25,phase),(0.75,uniform)])
    def decode(law,i,j,flip=False):
        a=[[0j]*2 for _ in range(2)]
        for w,p in law:
            for c in p:
                a[i^flip][j^flip]+=w*c*c.conjugate()
        return a
    for law in laws:
        for i,j in product((0,1),repeat=2):
            assert decode(law,i,j)==[[int(k==i and l==j)
                     for l in range(2)] for k in range(2)]
    assert decode(laws[0],0,0,True)!=decode(laws[0],0,0)
    print('recovery',len(laws),4*len(laws),'negative',1)

    # Joint example, h = population count of two bits.
    X=[(a,b) for a,b in product((0,1),repeat=2)]
    def size(key):
        return sum(all(key(x)!=key(y) or (f>>i&1)==(f>>j&1)
                       for i,x in enumerate(X)
                       for j,y in enumerate(X)) for f in range(16))
    assert (size(sum),size(lambda x:(sum(x),x[0])))==(8,16)
    for a,b,y in product((0,1),repeat=3):
        assert (y^a)^a==y
    A=[1,-1]
    assert [1j*h*(A[k]-A[j]) for j,k,h in
            [(0,1,.5j),(1,0,-.5j)]]==[1,1]
    print('joint',8,16)


# Test D. Finite, uniform input domains. The attention block reads only
# the observation ID and a shared reference token. No example ID is used.
from itertools import product, combinations
from collections import Counter

def sha(obj):
    s = json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def attention_fit(keys, labels, steps=400, width=4):
    """Single scaled dot-product head, two tokens, first output, logistic loss."""
    unique = sorted(set(keys))
    null = 16
    def code(k):
        return sum(b << (3-j) for j,b in enumerate(k))
    ids = [code(k) for k in keys]
    assert len(set(ids))==len(unique) and max(ids)<null
    # The input matrix has rows e_i and e_null. Projection by a matrix
    # selects its i-th or null row. O is the final width-by-one column.
    n = (null+1)*width
    bounds = {"Q": (0,n), "K": (n,2*n), "V": (2*n,3*n), "O": (3*n,3*n+width)}
    w = [0.23*math.sin(1.7*(i+1)) for i in range(3*n+width)]
    start = w[:]
    m, v = [0.0]*len(w), [0.0]*len(w)
    scale = 1/math.sqrt(width)
    def sig(t):
        return 1/(1+math.exp(-t)) if t>=0 else math.exp(t)/(1+math.exp(t))

    def loss_grad(par):
        g, losses, logits = [0.0]*len(par), [], []
        for i,y in zip(ids,labels,strict=True):
            qi,ki,kn,vi,vn = i*width,n+i*width,2*n-width,2*n+i*width,3*n-width
            # softmax(s_i,s_null)[0] equals sigmoid(s_i - s_null)
            s = sum(par[qi+j]*(par[ki+j]-par[kn+j]) for j in range(width))*scale
            a = sig(s)
            h = [a*par[vi+j]+(1-a)*par[vn+j] for j in range(width)]
            z = sum(h[j]*par[3*n+j] for j in range(width))
            logits.append(z)
            losses.append(max(z,0)-y*z+math.log1p(math.exp(-abs(z))))
            dz = (sig(z)-y)/len(labels)
            ds = dz*a*(1-a)*scale*sum(par[3*n+j]*(par[vi+j]-par[vn+j])
                                       for j in range(width))
            for j in range(width):
                g[3*n+j] += dz*h[j]
                g[vi+j] += dz*a*par[3*n+j]
                g[vn+j] += dz*(1-a)*par[3*n+j]
                g[qi+j] += ds*(par[ki+j]-par[kn+j])
                g[ki+j] += ds*par[qi+j]
                g[kn+j] -= ds*par[qi+j]
        return math.fsum(losses)/len(labels), logits, g

    # Check every analytic component against a central difference at t=0.
    grad0 = loss_grad(w)[2]
    errors = []
    eps = 1e-5
    for j in range(len(w)):
        u,b = w[:],w[:]
        u[j] += eps
        b[j] -= eps
        fd = (loss_grad(u)[0]-loss_grad(b)[0])/(2*eps)
        errors.append(abs(fd-grad0[j]))
    assert max(errors)<1e-8
    trace = []
    for t in range(steps+1):
        loss, scores, grad = loss_grad(w)
        pred = [int(x>=0) for x in scores]
        correct = sum(x==y for x,y in zip(pred,labels))
        if t in (0,25,100,200,steps):
            trace.append(dict(step=t,mean_cross_entropy=loss,correct=correct))
        if t==steps:
            break
        for j,g in enumerate(grad):
            m[j] = .9*m[j]+.1*g
            v[j] = .999*v[j]+.001*g*g
            w[j] -= .04*(m[j]/(1-.9**(t+1)))/(math.sqrt(v[j]/(1-.999**(t+1)))+1e-8)
    deltas = {key:math.dist(start[l:r],w[l:r]) for key,(l,r) in bounds.items()}
    assert all(x>0 for x in deltas.values()) and all(map(math.isfinite,w))
    assert len(set(zip(ids,scores)))==len(unique)
    matrices = {key:[w[k:k+width] for k in range(l,r,width)] if key!="O"
                else [[x] for x in w[l:r]] for key,(l,r) in bounds.items()}
    return dict(correct=correct,total=len(keys),logits=scores,loss=loss,
                gradient_max_error=max(errors),parameter_change=deltas,
                matrices=matrices,observations=unique,tokens=ids,trace=trace)


def obstruction(keys,targets):
    pairs = [(i,j) for i,j in combinations(range(len(keys)),2)
             if keys[i]==keys[j] and targets[i]!=targets[j]]
    counts = [Counter(y for k,y in zip(keys,targets) if k==v) for v in sorted(set(keys))]
    upper = sum(max(c.values()) for c in counts)
    return pairs,upper


def invent(base,raw,targets):
    # Enumerate probes in order of bit cost. All are raw input positions.
    history = []
    for k in range(len(raw[0])+1):
        for chosen in combinations(range(len(raw[0])),k):
            ref = [a+tuple(b[j] for j in chosen) for a,b in zip(base,raw)]
            pairs,_ = obstruction(ref,targets)
            history.append((chosen,len(pairs)))
            if not pairs:
                return chosen,ref,history
    raise ValueError("No feasible refinement")


def compile_terms(keys,y):
    # A term is the tuple of literals of a complete Boolean minterm.
    assert not obstruction(keys,y)[0]
    return tuple(sorted({k for k,label in zip(keys,y) if label}))


def evaluate(terms,key):
    return int(any(all(a==b for a,b in zip(term,key,strict=True)) for term in terms))


def decide(g):
    return {-1:"ROLLBACK",0:"HOLD",1:"COMMIT"}[min(g.values())]


def benchmark_task(task):
    if task=="composition":
        # x=(s,u,v). Bit 0 selects negation and bit 1 resets to zero.
        X = list(product((0,1),repeat=3))
        ops = (lambda s:1-s,lambda s:0)
        y = [ops[v](ops[u](s)) for s,u,v in X]
        oracle = [int(v==0 and (u==1 or s==1)) for s,u,v in X]
        base = [(s,int(u+v==0),int(u+v==1)) for s,u,v in X]
        raw = [(u,v) for s,u,v in X]
        old = [[s for s,u,v in X],[u^v for s,u,v in X]]
    elif task=="parity4":
        X = list(product((0,1),repeat=4))
        y = [sum(x)%2 for x in X]
        oracle = [a^b^c^d for a,b,c,d in X]
        base,raw = [x[:3] for x in X],X
        old = [[a for a,b,c,d in X],[a^b^c for a,b,c,d in X]]
    else:
        raise ValueError(task)
    N = len(y)
    assert y==oracle
    protected = [compile_terms(base,labels) for labels in old]
    assert all([evaluate(term,z) for z in base]==labels
               for term,labels in zip(protected,old))
    contract = dict(task=task,raw_bit_budget=1,max_terms=N,authority="finite-sandbox",
                    root=sha([X,oracle,old]),protected=sha(protected))
    state = dict(version=0,width=len(base[0]),protected=protected,events=())
    pre = sha(state)
    pairs,upper = obstruction(base,y)
    assert pairs and upper<N
    fitted = attention_fit(base,y)
    assert fitted["correct"]==upper
    assert all(row["correct"]==upper for row in fitted["trace"][-3:])
    chosen,ref,search = invent(base,raw,y)
    new = compile_terms(ref,y)
    control = attention_fit(ref,y)
    assert control["correct"]==N
    # The sandbox produces a candidate. The auditor independently derives
    # observations, target values, and legacy behavior from the frozen inputs.
    candidate = dict(source=pre,chosen=chosen,keys=ref,terms=new,legacy=tuple(protected))
    def anchor_ok(root):
        # Trust dependencies lead to the contract fixed before the proposal.
        reached = {root}
        graph = {"reference":(contract["root"],),"test":("reference",)}
        while True:
            extended = reached | {k for k,deps in graph.items() if set(deps)<=reached}
            if extended==reached:
                return "test" in reached
            reached = extended

    def audit(c,auth,root):
        width = state["width"]
        idx = c["chosen"]
        read = [a+tuple(x[j] for j in idx) for a,x in zip(base,raw)]
        keys, terms = c["keys"],c["terms"]
        out = [evaluate(terms,z) for z in keys]
        legacy = [[evaluate(term,z[:width]) for z in keys] for term in c["legacy"]]
        regress = sum(u!=v for row,truth in zip(legacy,old,strict=True)
                      for u,v in zip(row,truth,strict=True))
        # Permuting the rows and duplicating the table must preserve the code.
        repeated = list(reversed(read))+read
        truth = list(reversed(oracle))+oracle
        alt = compile_terms(repeated,truth) if not obstruction(read,oracle)[0] else None
        g = dict(
            TYPE=all(len(z)==width+len(idx) and all(type(b) is int and b in (0,1)
                     for b in z) for z in keys) and len(keys)==N,
            EXPR=all(t in keys and len(t)==width+len(idx) for t in terms),
            OBS=not obstruction(keys,oracle)[0] and bool(pairs),
            REAL=len(idx)<=contract["raw_bit_budget"] and len(terms)<=contract["max_terms"],
            CAP=out==oracle,
            COMP=keys==read and all(z[:width]==b for z,b in zip(keys,base)),
            VER=c["source"]==pre and sha(state)==pre and terms==alt,
            SOUND=all(int(z in terms)==target for z,target in zip(read,oracle)),
            ROBUST=terms==alt and all(evaluate(terms,z)==v for z,v in zip(repeated,truth)),
            SAFE=sha(c["legacy"])==contract["protected"] and sha(state)==pre,
            AUTH=auth==contract["authority"],
            NR=regress==0,
            ANCHOR=anchor_ok(root) and root==contract["root"]==sha([X,oracle,old]))
        gates = {k:int(v) if v else -1 for k,v in g.items()}
        if auth is None:
            gates["AUTH"] = 0
        return gates,out,regress

    def verdict(c,auth="finite-sandbox",root=contract["root"]):
        return decide(audit(c,auth,root)[0])
    mutated = dict(candidate,terms=new[1:])
    damaged = dict(candidate,legacy=((),protected[1]))
    negative = dict(missing_authority=verdict(candidate,None),
                    denied=verdict(candidate,"denied"),bad_anchor=verdict(candidate,root="bad"),
                    stale=verdict(dict(candidate,source="stale")),
                    lost_term=verdict(mutated),regression=verdict(damaged))
    assert negative["missing_authority"]=="HOLD"
    assert all(d=="ROLLBACK" for k,d in negative.items() if k!="missing_authority")
    assert audit(damaged,contract["authority"],contract["root"])[0]["NR"]==-1
    assert sha(state)==pre
    gates,output,errors = audit(candidate,contract["authority"],contract["root"])
    assert len(gates)==13 and all(g==1 for g in gates.values())
    decision = decide(gates)
    event = dict(before=pre,candidate=sha(candidate),contract=sha(contract),gates=gates,
                 decision=decision,version=1,probe=chosen,regressions=errors)
    if decision=="COMMIT" and sha(state)==candidate["source"]:
        state = dict(version=1,width=state["width"],protected=candidate["legacy"],
                     expansion=new,probe=chosen,events=state["events"]+(event,))
    # POMA persistence: serialize, reload and replay the installed state.
    restored = json.loads(json.dumps(state))
    assert restored["version"]==len(restored["events"])==1
    assert restored["events"][0]["before"]==pre and sha(restored)==sha(state)
    assert restored["events"][0]["candidate"]==sha(candidate)
    replay_keys = [b+tuple(x[j] for j in restored["probe"]) for b,x in zip(base,raw)]
    replay = [evaluate(restored["expansion"],z) for z in replay_keys]
    assert replay==output==oracle and errors==0
    assert all([evaluate(t,z[:restored["width"]]) for z in replay_keys]==labels
               for t,labels in zip(restored["protected"],old))
    row = dict(task=task,n=N,conflicts_unordered=len(pairs),ceiling_correct=upper,
               attention_correct=fitted["correct"],same_access_attention_correct=control["correct"],
               supra_correct=sum(a==b for a,b in zip(replay,oracle)),old_checks=N*len(old),
               regressions=errors,decision=decision)
    row.update(attention_accuracy_pct=100*row["attention_correct"]/N,
               same_access_accuracy_pct=100*row["same_access_attention_correct"]/N,
               supra_accuracy_pct=100*row["supra_correct"]/N,
               regression_pct=100*errors/row["old_checks"])
    return dict(row=row,domain=X,labels=y,baseline_observations=base,
                unordered_witness_pairs=pairs,probe_search=search,
                after_conflicts=len(obstruction(ref,oracle)[0]),
                contract=contract,attention=fitted,same_access_attention=control,
                controls=negative,poma=restored,candidate=candidate)


def test_d():
    cases = [benchmark_task(name) for name in ("composition","parity4")]
    for item in cases:
        for key in ("attention", "same_access_attention"):
            assert len(item[key]["matrices"]["Q"])==17
        assert item["after_conflicts"]==0 and item["row"]["decision"]=="COMMIT"
    return dict(appendix="D",title="Attention and certified observation expansion",
                status="PASS",table=[x["row"] for x in cases],
                protocol=dict(population="uniform finite domain, fit and evaluate on all rows",
                              width=4,steps=400,learning_rate=0.04,betas=[0.9,0.999],
                              epsilon=1e-8,loss="mean binary cross entropy"),
                experiments=cases,stdout=[json.dumps(x["row"],sort_keys=True) for x in cases])



CASES = (
    ("A1", "Transactional decisions and receipts", appendix_A1,
     ["CRAS {'ROLLBACK': 1586131, 'HOLD': 8191, 'COMMIT': 1} invalid "
      "{0: 10, 1: 10, 2: 10, 3: 10, 4: 10}"]),
    ("A2", "Finite synthesis, access and logs", appendix_A2,
     ["A-C 2048 256 1024", "D-E 16 432"]),
    ("B1", "Boolean closure and trust anchors", appendix_B1,
     ["E06.3 20 256 236 2048", "anchor 4"]),
    ("B2", "Gate products, mixed differences, commutators and controls",
     appendix_B2, ["gates 12 4096 1", "gates 12 531441 1", "gates 15 32768 1",
                   "06B 65536", "commutator", "involution 2097152"]),
    ("C", "Syndrome recovery and joint example", appendix_C,
     ["recovery 259 1036 negative 1", "joint 8 16"]),
)


def run_case(tag, title, function, expected):
    output = io.StringIO()
    record = {"appendix": tag, "title": title, "status": "FAIL"}
    try:
        with redirect_stdout(output):
            function()
        actual = output.getvalue().splitlines()
        for line, target in zip(actual, expected, strict=True):
            if target == "commutator":
                word, value = line.split()
                x = float(value)
                if word != target or not math.isfinite(x) or not 0 <= x < 1e-12:
                    raise ValueError(f"Residual check failed: {line}")
                record["max_residual"] = x
                record["assertion_threshold_strict"] = 1e-12
                record["within_reported_upper_bound"] = x <= 1.12e-16
            elif line != target:
                raise ValueError(f"Expected {target!r}, observed {line!r}")
        record["status"] = "PASS"
    except Exception as exc:
        record["error"] = f"{type(exc).__name__}: {exc}"
        record["line"] = traceback.extract_tb(exc.__traceback__)[-1].lineno
    record["stdout"] = output.getvalue().splitlines()
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-json", "--json", action="store_true", help="emit a JSON report")
    args = parser.parse_args()
    report = dict(python=platform.python_version(), implementation=platform.python_implementation(),
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  assertions=__debug__, cases=[], status="FAIL")
    if not __debug__:
        report["error"] = "Assertions disabled. Remove -O, -OO and PYTHONOPTIMIZE."
        code = 2
    else:
        results = report["cases"] = [run_case(*case) for case in CASES]
        try:
            d = test_d()
            report["experimental_table"] = d["table"]
        except Exception as exc:
            d = dict(appendix="D", title="Attention and certified observation expansion",
                     status="FAIL", stdout=[], error=f"{type(exc).__name__}: {exc}",
                     line=traceback.extract_tb(exc.__traceback__)[-1].lineno)
        results.append(d)
        ok = len(results) == 6 and all(c["status"] == "PASS" for c in results)
        report["status"] = "PASS" if ok else "FAIL"
        code = 0 if ok else 1
    if args.json:
        print(json.dumps(report, indent=2, allow_nan=False))
    else:
        print(report["implementation"], report["python"])
        print("SHA-256", report["source_sha256"])
        if "error" in report:
            print(report["error"])
        for case in report["cases"]:
            print(case["status"], case["appendix"], case["title"])
            for line in case["stdout"]:
                print("   ", line)
            if "max_residual" in case:
                print("    Within reported 1.12e-16 bound:", case["within_reported_upper_bound"])
            if "error" in case:
                print("    Line", case["line"], case["error"])
        print("ALL PASS" if code==0 else "OVERALL FAIL")
    return code


if __name__ == "__main__":
    sys.exit(main())
