"""Finds parts of a finished mesh that hang free in the air. Run from the repository root:
    python Batch_048/loose_parts.py [text ...]
Triangles are joined to parts by shared points, then by crossing triangles. Every part that is left is linked to its nearest neighbour; gaps over 2.5 mm are listed
as (gap in mm, centre in m, size in mm, material slot). Laid slates, tiles and leaves always lie a few millimetres apart; meshes with more than 400 separate groups are skipped and named."""
import sys, json, os; sys.dont_write_bytecode=True; sys.path[:0]=['tools/A_building_generator']; A=sys.argv[1:]; sys.argv=sys.argv[:1]
import facecheck as FC, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
man=json.load(open('Batch_048/manifest.json'))['assets']
class U:
    def __init__(s,n): s.p=list(range(n))
    def f(s,a):
        while s.p[a]!=a: s.p[a]=s.p[s.p[a]]; a=s.p[a]
        return a
    def u(s,a,b): a,b=s.f(a),s.f(b); s.p[max(a,b)]=min(a,b)
for e in man:
    if A and not any(a in e['name'] for a in A): continue
    V,T,M,N=FC.load('Batch_048/'+e['files']['fbx']); T=np.asarray(T); _,k=np.unique(np.round(V,4),axis=0,return_inverse=True); k=k.ravel(); q=U(k.max()+1)
    for t in k[T]: q.u(t[0],t[1]); q.u(t[1],t[2])
    lab=np.array([q.f(x) for x in k[T][:,0]]); tree=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(map(int,t)) for t in T])
    done=set()
    for a,b in tree.overlap(tree):
        c=(lab[a],lab[b])
        if c[0]!=c[1] and c not in done: done.add(c); q.u(*c)
    g=np.array([q.f(x) for x in lab]); P=V[T]; ar=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)/2; ids=np.unique(g); out=[]
    if len(ids)>1:
        if len(ids)>400: print(e['name'],'groups',len(ids),'skipped'); continue
        big=ids[np.argmax([ar[g==i].sum() for i in ids])]; todo={}
        for i in ids:
            if i==big: continue
            f=np.nonzero(g==i)[0]; n=min(4000,max(300,int(ar[f].sum()*3e4))); r=np.random.default_rng(1); c=r.choice(f,n,p=ar[f]/ar[f].sum()); w=r.dirichlet((.45,.45,.45),n); todo[i]=[1e9,np.vstack([(P[c]*w[:,:,None]).sum(1),V[np.unique(T[f])][:2000]])]
        new=big
        while todo:
            mt=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(map(int,t)) for t in T[g==new]])
            for i,o in todo.items():
                for v in o[1]:
                    if o[0]<=.0005: break
                    h=mt.find_nearest(Vector(v),o[0])
                    if h[3] is not None and h[3]<o[0]: o[0]=h[3]
            new=min(todo,key=lambda i:todo[i][0]); d=todo.pop(new)[0]
            if d>.0025: out.append((new,d))
    print(e['name'],'loose',len(out),[(round(d*1000,1),np.round(P[g==i].reshape(-1,3).mean(0),2).tolist(),(np.ptp(P[g==i].reshape(-1,3),axis=0)*1000).round().astype(int).tolist(),M[np.nonzero(g==i)[0][0]] if len(M) else '') for i,d in sorted(out,key=lambda z:-z[1])[:200]] if out else '',flush=True)
