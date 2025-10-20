from math import *
def get_centr(clust):
    m=[]
    for i in clust:
        rast=sum(dist(i,y) for y in clust)
        m.append([rast,i])
    return(min(m)[1])

def sdscan(k):
    e=1
    clust=[q for q in data if dist(k,q) < e]
    if clust:
        for q in clust:
            data.remove(q)
        clust1=[sbscan(q) for q in clust]
        clust+= sum(clust1, [])
        print(clust)
    return clust

data=[]
for p in open("27_A.txt"):
    p.replace(",",".")
    x,y = [float(c) for c in p.split()]
    data.append([x,y])

clusters=[]
while data:
    p = data.pop()
    clust = [p] + sbscan(p)
    clusters.append(clust)

clusters1 = [clust for clust in clusters if len(clust) > 100]
centroids=[get_centroid(clust) for clust in clusters1]
px= sum(x for x,y in centroids)/2 *10000
py= sum(y for x,y in centroids)/2 *10000
print(int(px),int(py))
