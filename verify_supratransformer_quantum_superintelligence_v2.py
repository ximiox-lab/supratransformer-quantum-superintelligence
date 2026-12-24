#!/usr/bin/env python3
"""SupraTransformer and Quantum Artificial Superintelligence.
Cristóbal Adolfo Cortés-Monroy Vicencio, XIMIOX LAB (2026).
Version 2.0.0. Public reference listings. Python 3.12.16, standard library only.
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



# E. Continuous two-token, two-layer Transformer. Standard library only.
import math, json, hashlib
from collections import Counter
from itertools import product, combinations


def e_hash(obj):
    b = json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)
    return hashlib.sha256(b.encode("utf-8")).hexdigest()


def e_domain(split):
    # Disjoint magnitudes. The two orderings share the same unsigned delay.
    grid = {"train":(1,5,9,13), "validation":(3,11),
            "test":(2,4,6,8,10,12,14,16)}[split]
    data = []
    for k,a,b,flip in product(grid,(-1,1),(-1,1),(0,1)):
        lo,hi = .16+.007*k,.78+.009*k
        s,t = (a*lo,b*hi) if flip else (a*hi,b*lo)
        for sign in (-1,1):
            r = sign*(.80+.017*k)
            # n(x)=-x and h(x)=x+t. The label is generated by composition.
            n,h = lambda x:-x, lambda x:x+t
            target = h(n(s)) if r>0 else n(h(s))
            assert target != 0
            data.append((s,t,r,int(target>0)))
    return data


def e_dot(a,b):
    return sum(map(float.__mul__,a,b))


def e_mv(W,x):
    return [e_dot(row,x) for row in W]


def e_back(W,x,d,G):
    # Adjoint and parameter derivative of a matrix-vector product.
    for row,u in zip(G,d):
        for i,v in enumerate(x):
            row[i] += u*v
    return [e_dot(col,d) for col in zip(*W)]


def e_init():
    # Common deterministic initialization, including both heads.
    model,seed = {}, 240126
    for d,out in ((0,5),(1,6)):
        for name,m,n in (("q",8,8),("k",8,8),("v",8,8),("o",out,8),
                         ("a",12,8),("b",out,12)):
            model[name+str(d)] = [[0.]*n for _ in range(m)]
    model["read"] = [[0.]*8]
    for W in model.values():
        for row in W:
            for i in range(len(row)):
                seed = (1664525*seed+1013904223) % 2**32
                row[i] = (seed/2**32-.5)*math.sqrt(6/len(row))
    return model


def e_blank(model):
    return {k:[[0.]*len(r) for r in W] for k,W in model.items()}


def e_sig(z):
    return 1/(1+math.exp(-z)) if z>=0 else math.exp(z)/(1+math.exp(z))


def e_layer(M,x,layer):
    suffix = str(layer)
    W = lambda k:M[k+suffix]
    q,k,v = [[e_mv(W(key),r) for r in x] for key in "qkv"]
    weights,mixes,ys,hidden,out = [],[],[],[],[]
    for i in range(2):
        probs, mix = [],[]
        for j in (0,4):
            # Two-way softmax. The head dimension is four.
            score = sum(q[i][l]*(k[0][l]-k[1][l]) for l in range(j,j+4))/2
            p = e_sig(score)
            probs.append(p)
            mix.extend(p*v[0][l]+(1-p)*v[1][l] for l in range(j,j+4))
        y = x[i][:]
        for l,h in enumerate(e_mv(W("o"),mix),2):
            y[l] += h
        u = [math.tanh(z) for z in e_mv(W("a"),y)]
        z = y[:]
        for l,h in enumerate(e_mv(W("b"),u),2):
            z[l] += h
        weights.append(probs)
        mixes.append(mix)
        ys.append(y)
        hidden.append(u)
        out.append(z)
    return out,(x,q,k,v,weights,mixes,ys,hidden)


def e_adjoint(M,cache,dout,layer,G):
    x,q,k,v,weights,mixes,ys,hidden = cache
    start = str(layer)
    def back(key,a,d):
        key += start
        return e_back(M[key],a,d,G[key])
    dq,dk,dv = [[[0.]*8 for _ in range(2)] for _ in range(3)]
    dx = []
    for i in range(2):
        active = slice(2,7+layer)
        du = back("b",hidden[i],dout[i][active])
        h = [a*(1-b*b) for a,b in zip(du,hidden[i])]
        dy = [a+b for a,b in zip(dout[i],back("a",ys[i],h))]
        dx.append(dy)
        dm = back("o",mixes[i],dy[active])
        for j,p in zip((0,4),weights[i]):
            idx = range(j,j+4)
            ds = sum(dm[l]*(v[0][l]-v[1][l]) for l in idx)*p*(1-p)/2
            for l in idx:
                dv[0][l] += p*dm[l]
                dv[1][l] += (1-p)*dm[l]
                dq[i][l] += ds*(k[0][l]-k[1][l])
                dk[0][l] += ds*q[i][l]
                dk[1][l] -= ds*q[i][l]
    for i in range(2):
        for name,grad in zip("qkv",(dq,dk,dv)):
            temp = back(name,x[i],grad[i])
            for l in range(8):
                dx[i][l] += temp[l]
    return dx


def e_probe(row,key):
    return {"none":0.,"unsigned":abs(row[2]),"delay":row[2]}[key]


def e_run(M,row,key,G=None):
    s,t,r,y = row
    x = [[s,t,abs(r),1.,0.,0.,0.,0.],[t,s,abs(r),0.,1.,0.,0.,0.]]
    z,c0 = e_layer(M,x,0)
    assert z[0][7]==z[1][7]==0.
    z[0][7] = e_probe(row,key)
    w,c1 = e_layer(M,z,1)
    logit = e_dot(M["read"][0],w[0])
    loss = max(logit,0)-y*logit+math.log1p(math.exp(-abs(logit)))
    g = None
    if G is not None:
        dw = e_back(M["read"],w[0],[e_sig(logit)-y],G["read"])
        grad_z = e_adjoint(M,c1,[dw,[0.]*8],1,G)
        g = grad_z[0]
        e_adjoint(M,c0,grad_z,0,G)
    return loss,int(logit>=0),z[0],g,w[0][:2],logit


def e_fit(train,turn,key,steps=72,hook=None):
    M = e_init()
    mu,nu = e_blank(M),e_blank(M)
    trace = []
    for step in range(1,steps+1):
        if hook is not None and step==turn+1:
            key = hook(M)
        use = key if step>turn else "none"
        G = e_blank(M)
        items = [e_run(M,row,use,G) for row in train]
        if step in (1,turn+1,steps):
            trace.append([step,use,math.fsum(r[0] for r in items)/len(items)])
        for name,W in M.items():
            m,v = mu[name],nu[name]
            for i,w in enumerate(W):
                for j in range(len(w)):
                    a = G[name][i][j]/len(train)
                    m[i][j] = .9*m[i][j]+.1*a
                    v[i][j] = .999*v[i][j]+.001*a*a
                    w[j] -= .012*(m[i][j]/(1-.9**step))/(
                        math.sqrt(v[i][j]/(1-.999**step))+1e-8)
    return M,trace


def e_detect(M,data,key,tau):
    items = [e_run(M,row,key,e_blank(M)) for row in data]
    pairs = []
    for i,j in combinations(range(len(items)),2):
        dist = math.dist(items[i][2],items[j][2])
        dot = e_dot(items[i][3],items[j][3])
        if dist<tau and dot<0:
            pairs.append((i,j,dist,dot))
    return pairs


def e_gradient_check(M,row):
    # A directional derivative check over every matrix on a refined row.
    G = e_blank(M)
    e_run(M,row,"delay",G)
    errors = {}
    for key,W in M.items():
        direction = [[math.cos(1+i*len(r)+j) for j in range(len(r))]
                     for i,r in enumerate(W)]
        exact = sum(e_dot(a,b) for a,b in zip(G[key],direction))
        def value(h):
            m = dict(M)
            m[key] = [[x+h*u for x,u in zip(a,b)] for a,b in zip(W,direction)]
            return e_run(m,row,"delay")[0]
        fd = (value(1e-5)-value(-1e-5))/2e-5
        errors[key] = abs(fd-exact)
    assert max(errors.values())<1e-7
    return errors


def e_scores(M,data,key):
    rows = [e_run(M,row,key) for row in data]
    return dict(n=len(rows),correct=sum(x[1]==y[3] for x,y in zip(rows,data)),
                loss=math.fsum(x[0] for x in rows)/len(rows),
                margin=min((2*y[3]-1)*x[5] for x,y in zip(rows,data)),
                protected=[r[4] for r in rows],predictions=[r[1] for r in rows])


def test_e():
    train,val = e_domain("train"),e_domain("validation")
    turn,steps,tau = 12,72,.1
    init = e_init()
    params = sum(len(r) for W in init.values() for r in W)
    assert params==804
    grad_errors = e_gradient_check(init,train[0])
    contract = dict(width=8,heads=2,layers=2,parameters=params,steps=steps,
                    train=e_hash(train),validation=e_hash(val),tau=tau,turn=turn,
                    authority="sandbox-E",legacy=["identity_s","identity_t"],
                    grammar=["none","unsigned","delay"],root=e_hash(init))
    anchor = e_hash(contract)
    pre = dict(version=0,events=[],contract=anchor,program="none")
    prior = e_hash(pre)
    obs = {}
    def inspect(M):
        obs["checkpoint"] = e_hash(M)
        return "none"
    base,bt = e_fit(train,turn,"none",steps,inspect)

    def compiler(M):
        assert e_hash(M)==obs["checkpoint"]
        trials = {k:e_detect(M,train,k,tau) for k in contract["grammar"]}
        counts = {k:len(v) for k,v in trials.items()}
        exact = sum(d==0 for _,_,d,_ in trials["none"])
        assert counts["none"]>exact>0
        # Utility = conflicts removed. Choose a single new sensor.
        choice = min(("unsigned","delay"),key=lambda k:counts[k])
        assert counts[choice]==0
        assert all(row[3]!=train[j][3] for i,j,_,_ in trials["none"]
                   for row in [train[i]])
        for row in train:
            a = e_run(M,row,"none")[2]
            b = e_run(M,row,choice)[2]
            assert a[:7]==b[:7] and a[7]==0 and b[7]==e_probe(row,choice)
        obs.update(counts=counts,exact=exact,pairs=trials["none"],choice=choice)
        return choice

    model,mt = e_fit(train,turn,"none",steps,compiler)
    selected = obs["choice"]
    # A third, independently fitted model has the signed sensor from step 1.
    full,ft = e_fit(train,0,"delay",steps)
    assert selected=="delay"
    probe = dict(slot=7,source=selected,version=1,base=prior,weights=e_hash(model))
    witness = e_hash(probe)
    reference = [[r[0],r[1]] for r in val]
    def gates(M,prog,auth,root):
        key = prog["source"]
        q = e_scores(M,val,key)
        clean = all(math.isfinite(x) for W in M.values() for r in W for x in r)
        alt = [int(-a+math.copysign(1.,r)*b>0) for a,b,r,_ in val]
        # Fixed perturbations of the physical delay leave the order invariant.
        robust = all(e_run(M,(a,b,r+dr,y),key)[1]==y
                     for a,b,r,y in val for dr in (-.01,.01))
        conditions = {
          "TYPE":all(len(e_run(M,x,key)[2])==8 for x in val) and clean,
          "EXPR":key in contract["grammar"][1:] and prog["slot"]==7,
          "OBS":obs["counts"][key]==0 and not e_detect(M,val,key,tau),
          "REAL":sum(len(r) for W in M.values() for r in W)==params
                 and mt[-1][0]==steps,
          "CAP":q["correct"]==len(val),
          "COMP":prog["weights"]==e_hash(M) and e_hash(prog)==witness,
          "VER":prog["base"]==e_hash(pre) and prog["version"]==pre["version"]+1,
          "SOUND":alt==q["predictions"] and alt==[x[3] for x in val],
          "ROBUST":robust,
          "SAFE":e_hash(pre)==prior and all(abs(x[2])>.01 for x in val),
          "AUTH":auth==contract["authority"],
          "NR":q["protected"]==reference==e_scores(base,val,"none")["protected"],
          "ANCHOR":root==anchor==e_hash(contract) and contract["root"]==e_hash(e_init())}
        flags = {k:1 if v else -1 for k,v in conditions.items()}
        if auth is None:
            flags["AUTH"] = 0
        return flags,{-1:"ROLLBACK",0:"HOLD",1:"COMMIT"}[min(flags.values())]

    verdicts = [gates(model,op,au,rt)[1] for op,au,rt in
                [(probe,None,anchor),(probe,"denied",anchor),
                 (dict(probe,base="stale"),"sandbox-E",anchor),
                 (probe,"sandbox-E","invalid")]]
    assert verdicts==["HOLD","ROLLBACK","ROLLBACK","ROLLBACK"]
    checks,decision = gates(model,probe,"sandbox-E",anchor)
    assert len(checks)==13 and decision=="COMMIT"
    event = dict(prior=prior,witness=witness,checks=checks,decision=decision)
    assert e_hash(pre)==prior
    state = dict(version=pre["version"]+1,events=pre["events"]+[event],
                 program=probe,weights=model,contract=anchor)
    restored = json.loads(json.dumps(state,allow_nan=False))
    frozen = e_hash(restored)
    assert e_hash(restored["weights"])==probe["weights"]
    assert restored["version"]==len(restored["events"])==1
    assert restored["events"][0]["prior"]==prior
    # First access to test inputs. All model parameters and decisions are fixed.
    test = e_domain("test")
    partitions = [set(x[:3] for x in rows) for rows in (train,val,test)]
    assert all(not (a & b) for a,b in combinations(partitions,2))
    bound = {}
    for s,t,r,y in test:
        bound.setdefault((s,t,abs(r)),Counter())[y]+=1
    ceiling = sum(max(v.values()) for v in bound.values())
    table = []
    before = [[r[0],r[1]] for r in test]
    for tag,m,key in (("coarse",base,"none"),("supplied",full,"delay"),
                      ("adaptive",restored["weights"],restored["program"]["source"])):
        metrics = e_scores(m,test,key)
        reg = sum(a!=b for x,y in zip(before,metrics.pop("protected"))
                  for a,b in zip(x,y))
        assert reg==0
        metrics.update(model=tag,parameters=params,steps=steps,changes=reg,
                       protected_outputs=2*len(test),
                       accuracy_pct=100*metrics["correct"]/len(test))
        table.append(metrics)
    assert table[0]["correct"]==ceiling < table[2]["correct"]
    assert table[1]["correct"]==table[2]["correct"]==len(test)
    assert e_hash(restored)==frozen
    return dict(appendix="E",title="Continuous fiber detection and expansion",
                status="PASS",table=table,contract=contract,cost="full batch",
                test_sha256=e_hash(test),test_ceiling=ceiling,detector=obs,
                gradients=grad_errors,training=[bt,ft,mt],controls=verdicts,
                poma=restored,frozen=frozen,
                stdout=["model      weights  steps  hits    accuracy     loss     changes"]+
                       [f"{q['model']:9} {params:7} {steps:6} "
                        f"{q['correct']:4}/{q['n']} {q['accuracy_pct']:6.2f}% "
                        f"{q['loss']:10.8f}  {q['changes']}/{q['protected_outputs']}"
                        for q in table])



# F. Exact sparse density matrices. The implicit denominator is 2**k.
from itertools import product

F0 = (0,0,0,0)
F1 = (1,0,0,0)
FI = (0,0,1,0)
FR = (0,1,0,0)


def f_add(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a+e,b+f,c+g,d+h


def f_conj(x):
    a,b,c,d=x
    return a,b,-c,-d


def f_scale(x,n):
    a,b,c,d=x
    return n*a,n*b,n*c,n*d


def f_mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e+2*b*f-c*g-2*d*h,a*f+b*e-c*h-d*g,
            a*g+2*b*h+c*e+2*d*f,a*h+b*g+c*f+d*e)


def f_put(A,i,v):
    w = f_add(A.get(i,F0),v)
    if w==F0:
        A.pop(i,None)
    else:
        A[i]=w


def f_same(A,B):
    x,k=A
    y,l=B
    return x.keys()==y.keys() and all(
        f_scale(v,1<<l)==f_scale(y[i],1<<k) for i,v in x.items())


# Gate matrices in row order. First wire in a gate word is most significant.
F_GATES = {
    "H":(((FR,FR),(FR,f_scale(FR,-1))),1),
    "S":(((F1,F0),(F0,FI)),0),
    "T":(((f_scale(F1,2),F0),(F0,(0,1,0,1))),1),
    "CNOT":(((F1,F0,F0,F0),(F0,F1,F0,F0),
             (F0,F0,F0,F1),(F0,F0,F1,F0)),0),
    "X":(((F0,F1),(F1,F0)),0),
    "Y":(((F0,f_conj(FI)),(FI,F0)),0),
    "Z":(((F1,F0),(F0,f_scale(F1,-1))),0)}


def f_circuit(ket,word):
    x,k=ket
    for name,*wires in word:
        U,h=F_GATES[name]
        assert len(U)==1<<len(wires) and len(set(wires))==len(wires)
        masks=[sum(((j>>b)&1)<<q for b,q in enumerate(reversed(wires)))
               for j in range(len(U))]
        y={}
        for i,v in x.items():
            col=masks.index(i & masks[-1])
            for j,row in enumerate(U):
                if row[col]!=F0:
                    f_put(y,i^masks[col]^masks[j],f_mul(row[col],v))
        x,k=y,k+h
    return x,k


def f_basis(i):
    return {i:F1},0


def f_inner(x,y):
    t=F0
    for i,a in x[0].items():
        if i in y[0]:
            t=f_add(t,f_mul(f_conj(a),y[0][i]))
    return t,x[1]+y[1]


def f_encoder():
    # Logical column, three simplex rows, three independent unit columns.
    cols=[127,85,102,120,1,2,8]
    rows=[sum(((v>>j)&1)<<i for i,v in enumerate(cols)) for j in range(7)]
    ops=[]
    def add(i,j):
        rows[j]^=rows[i]
        ops.append(("CNOT",i,j))
    for j in range(7):
        i=next(i for i in range(j,7) if rows[i]>>j & 1)
        if i!=j:
            add(i,j)
            add(j,i)
            add(i,j)
        for i in range(7):
            if i!=j and rows[i]>>j & 1:
                add(j,i)
    assert rows==[1<<i for i in range(7)]
    return [("H",i) for i in (1,2,3)]+ops[::-1]


def f_pauli(s):
    a,b=s
    if a==b and a:
        return [("Y",a-1)]
    return ([("X",a-1)] if a else [])+([("Z",b-1)] if b else [])


def f_push(rho,cols):
    # Sparse multiplication A rho A^dagger, including every coherence.
    data,k=rho
    h=cols[0][1]
    assert all(col[1]==h for col in cols)
    y={}
    for (i,j),v in data.items():
        for a,x in cols[i][0].items():
            t=f_mul(x,v)
            for b,z in cols[j][0].items():
                f_put(y,(a,b),f_mul(t,f_conj(z)))
    return y,k+2*h


def f_ref(cols,stride):
    return [({j+r*stride:v for j,v in x.items()},k)
            for r in (0,1) for x,k in cols]


def f_noise(rho,perms):
    # Uniform Kraus mixture. Each permutation includes its Pauli phases.
    n=len(perms)
    h=n.bit_length()-1
    assert n==1<<h
    x,k=rho
    out={}
    for perm in perms:
        for (i,j),v in x.items():
            a,u=perm[i%128]
            b,w=perm[j%128]
            key=(a+(i & 128),b+(j & 128))
            f_put(out,key,f_mul(f_mul(u,v),f_conj(w)))
    return out,k+h


def f_recover(rho,spaces,admit):
    # Each W_s^dagger is a syndrome instrument output; flags stay separate.
    data,k=rho
    good,bad={},{}
    branches={}
    for s,cols in spaces.items():
        y={}
        for i,(x,h) in enumerate(f_ref(cols,128)):
            for j,(z,l) in enumerate(f_ref(cols,128)):
                for a,u in x.items():
                    for b,v in z.items():
                        t=data.get((a,b))
                        if t:
                            q=f_mul(f_mul(f_conj(u),t),v)
                            f_put(y,(i,j),q)
                assert h==l==3
        if y:
            branches[s]=(y,k+6)
            for key,v in y.items():
                f_put(good if s in admit else bad,key,v)
    return (good,k+6),(bad,k+6),branches


def f_residual(A,B):
    # Max entry magnitude, evaluating only after exact subtraction.
    x,k=A
    y,l=B
    h=max(k,l)
    peak=0.
    for i in x.keys()|y.keys():
        a,b,c,d=f_add(f_scale(x.get(i,F0),1<<(h-k)),
                      f_scale(y.get(i,F0),-(1<<(h-l))))
        peak=max(peak,abs(complex(a+b*2**.5,c+d*2**.5))/(1<<h))
    return peak


def f_trace(A):
    s=F0
    for (i,j),v in A[0].items():
        if i==j:
            s=f_add(s,v)
    assert s==f_scale(F1,1<<A[1])


def f_overlap(A,B):
    s=F0
    for (i,j),v in A[0].items():
        s=f_add(s,f_mul(v,B[0].get((j,i),F0)))
    assert s[1:]==(0,0,0)
    return s[0]/(1<<(A[1]+B[1]))


def f_tensor(x,y):
    return ({i+128*j:f_mul(u,v) for i,u in x[0].items()
             for j,v in y[0].items()},x[1]+y[1])


def test_f():
    for name,(M,k) in F_GATES.items():
        for i,j in product(range(len(M)),repeat=2):
            v=F0
            for row in M:
                v=f_add(v,f_mul(f_conj(row[i]),row[j]))
            assert v==f_scale(F1,(i==j)<<(2*k))
    enc=f_encoder()
    V=[f_circuit(f_basis(i),enc) for i in range(2)]
    for b,(x,k) in enumerate(V):
        expected={b*127 ^ i*85 ^ j*102 ^ l*120: f_scale(FR,2)
                  for i,j,l in product(range(2),repeat=3)}
        assert k==3 and x==expected
        for mask in (85,102,120):
            for op in ("X","Z"):
                word=[(op,i) for i in range(7) if mask>>i & 1]
                assert f_same(f_circuit(V[b],word),V[b])
    syn=list(product(range(8),repeat=2))
    admit=[(a,b) for a,b in syn if a==0 or b==0 or a==b]
    admit += [(a,1+a%7) for a in range(1,8)]+[(a,a+2) for a in (1,2,3)]
    assert len(set(admit))==len(admit)==32
    spaces={s:[f_circuit(x,f_pauli(s)) for x in V] for s in syn}
    basis=[x for pair in spaces.values() for x in pair]
    for i,j in product(range(128),repeat=2):
        v,h=f_inner(basis[i],basis[j])
        assert v==f_scale(F1,(i==j)<<h)
    # Check each physical permutation, hence sum_s E_s^dagger E_s = I.
    perms={}
    for s in syn:
        p=[]
        for i in range(128):
            col,k=f_circuit(f_basis(i),f_pauli(s))
            assert k==0 and len(col)==1
            j,u=next(iter(col.items()))
            assert f_mul(f_conj(u),u)==F1
            p.append((j,u))
        assert len({j for j,_ in p})==128
        perms[s]=p
    mix=[perms[s] for s in admit]
    gates=[("H",0),("S",0),("T",0),("H",0)]
    for word in [[g] for g in gates[:3]]+[gates]:
        U=[f_circuit(f_basis(i),word) for i in range(2)]
        lift=[f_circuit(x,enc[::-1]+word+enc) for x in V]
        for col,x in zip(U,lift):
            assert f_same(f_circuit(col,enc),x)
    # Two encoded blocks, logical control on the first block.
    cnot=[("CNOT",j,j+7) for j in range(7)]
    for a,b in product((0,1),repeat=2):
        x=f_circuit(f_tensor(V[a],V[b]),cnot)
        assert f_same(x,f_tensor(V[a],V[a^b]))
    plus=f_circuit(f_basis(0),[("H",0)])
    bell=f_circuit(f_tensor(f_circuit(plus,enc),V[0]),cnot)
    encoded=[f_tensor(V[i%2],V[i//2]) for i in range(4)]
    B=({(i,j):F1 for i in (0,3) for j in (0,3)},1)
    assert f_same(f_push(({(0,0):F1},0),[bell]),f_push(B,encoded))
    units={f"M{i}{j}":({(i,j):F1},0) for i,j in product(range(2),repeat=2)}
    states={"zero":units["M00"],"one":units["M11"],
            "plus":({(i,j):F1 for i,j in product(range(2),repeat=2)},1),
            "plus_i":({(0,0):F1,(1,1):F1,(1,0):FI,(0,1):f_conj(FI)},1),
            "mixed":({(0,0):F1,(1,1):F1},1),"Bell":B}
    table=[]
    for name,rho in {**units,**states}.items():
        target=f_push(rho,f_ref(U,2))
        physical=f_push(rho,f_ref(lift,128))
        noisy=f_noise(physical,mix)
        good,bad,branches=f_recover(noisy,spaces,admit)
        assert not bad[0] and set(branches)==set(admit)
        assert all(f_same(y,(target[0],target[1]+5)) for y in branches.values())
        assert f_same(good,target)
        residual=f_residual(good,target)
        assert residual<=1e-14
        fidelity=None
        if name in states:
            for obj in (target,physical,noisy,good):
                f_trace(obj)
            fidelity=f_overlap(target,good)
            if name=="mixed":
                assert f_same(target,rho) and f_same(good,rho)
                fidelity=(2*fidelity)  # Both I/2: F=Tr(AB)+2 sqrt(det A det B).
            assert fidelity==1.0
        table.append(dict(input=name,branches=len(branches),residual=residual,
                          fidelity=fidelity,nonzeros=len(noisy[0])))
    # Bell test: each single error, then an undetectable logical X.
    flags=accepted=0
    for s in syn:
        good,bad,branches=f_recover(f_noise(physical,[perms[s]]),spaces,admit)
        assert set(branches)=={s}
        if s in admit:
            assert not bad[0] and f_same(good,target)
            accepted+=1
        else:
            assert not good[0] and f_same(bad,target)
            f_trace(bad)
            flags+=1
    assert flags==accepted==32
    logical=[(i^127,F1) for i in range(128)]
    err,flag,branches=f_recover(f_noise(physical,[logical]),spaces,admit)
    assert not flag[0] and set(branches)=={(0,0)}
    assert not f_same(err,target) and f_overlap(err,target)==0
    return dict(appendix="F",title="Exact stabilizer circuits and recovery",
                status="PASS",ring="Z[sqrt(2),i,1/2]",encoder=enc,logical=gates,
                syndromes=64,gram_entries=128**2,kraus_syndromes=admit,
                accepted=accepted,flagged=flags,logical_X_fidelity=f_overlap(err,target),
                cnot_columns=4,encoded_Bell=True,table=table,
                stdout=["input       branches    fidelity   residual"]+
                [f"{r['input']:10}  {r['branches']:6}      "
                 f"{str(r['fidelity']):>6}      {r['residual']}" for r in table]+
                [f"Bell: {accepted} corrected, {flags} flagged; logical X overlap 0"])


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
        for tag, key, test in [("E","continuous_table",test_e),("F","quantum_table",test_f)]:
            try:
                entry = test()
                report[key] = entry["table"]
            except Exception as exc:
                entry = dict(appendix=tag, title=test.__name__, status="FAIL", stdout=[],
                             error=f"{type(exc).__name__}: {exc}",
                             line=traceback.extract_tb(exc.__traceback__)[-1].lineno)
            results.append(entry)
        report["version"] = "2.0.0"
        report["parent_archive_sha256"] = "632900281960d7ca1f78afb64edae17d38ed465cf75a7fc8b211049aeede47b2"
        ok = len(results) == 8 and all(c["status"] == "PASS" for c in results)
        report["verdict"] = "ALL PASS" if ok else "OVERALL FAIL"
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
