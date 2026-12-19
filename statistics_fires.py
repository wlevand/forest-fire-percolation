# -*- coding: utf-8 -*-
"""
Created on Wed Nov 21 18:08:33 2018

@author: nemo_
"""

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

os.makedirs("output", exist_ok=True)

#L=30 #input L
#N=L*L 

#pp=0.52 #input pp
#times = 1 #num of fires

#generate latice pp - probability of a tree
def gener_forest(L, p):
    lin_forest = [np.random.choice([1, 2], p=[1-p, p]) for k in range(L*L)]
    return lin_forest
#lin_lattice = S2; sq_lattice = ss2
# 1- white(no tree); 2 - green(tree); 3 - red(burning tree); 4 - black(burn out)
#count_trees = lin_lat_start.count(2)


def nbrr(i,L): #Von Neumann neighborhood func
    nbrs = []
    a = (i // L) * L + (i + 1) % L
    b = (i + L) % (L*L)
    c = (i // L) * L + (i - 1) % L
    d = (i - L) % (L*L)
    
    if a>i:
        nbrs.append(a)
    else:
        a=0.5
    if b>i:
        nbrs.append(b)
    else:
        b=0.5
    if c<i:
        nbrs.append(c)
    else:
        c=0.5
    if d<i:
        nbrs.append(d)
    else:
        d=0.5
    return nbrs, [a, b, c, d]


def diagnbr(m, L): #Moore neighborhood func
    ne, di = nbrr(m, L)
    e = nbrr(di[3], L)[1][0]
    f = nbrr(di[1], L)[1][0]
    g = nbrr(di[1], L)[1][2]
    h = nbrr(di[3], L)[1][2]
    if di[0]!=0.5 and di[3]!=0.5:
        ne.append(e)
    if di[0]!=0.5 and di[1]!=0.5:
        ne.append(f)
    if di[2]!=0.5 and di[1]!=0.5:
        ne.append(g)
    if di[2]!=0.5 and di[3]!=0.5:
        ne.append(h)
    return ne

#nbr = {i : nbrr(i) for i in range(N)} #Von Neumann neighborhood
#dnbr = {i : diagnbr(i) for i in range(N)} #Moore neighborhood

#first row
def first_row_burn(lin_l, length):
    for i in range(length):
        if lin_l[i]==2:
            lin_l[i]=3
    #sq_lattice = np.reshape(lin_l, (L,L))
    return lin_l


#random tree from forest
def random_tree_burn(lin_l, length):
    if 2 in lin_l:
        while 3 not in lin_l:
            a = np.random.choice(range(length*length))
            if lin_l[a] == 2:
                lin_l[a]=3
    return lin_l



#fire
def fire(forest, L):
    
    time = 0
    sh_path = 0
    dnbr = {i : diagnbr(i, L) for i in range(L*L)}
    
    while 3 in forest:
        ind = [i for i, x in enumerate(forest) if x == 3] #indices of burning trees
        if (any(e in ind for e in range((L*L-L+1),L*L))) and (sh_path==0):
            sh_path=time
            
        for ii in ind:
            for k in dnbr[ii]: #neighbours of a burning tree
                if forest[k]==2: #for the live trees - burn
                    forest[k]=3
            #furth = max([i for i, x in enumerate(forest) if x == 3])
            forest[ii]=4
            time+=1
        
    return time, sh_path

def gener_burn_fr(L, p):
    forst = gener_forest(L, p)
    ff = first_row_burn(forst, L)
    return ff

def gener_burn_1t(L, p):
    forst = gener_forest(L, p)
    ff = random_tree_burn(forst, L)
    return ff
#count_stop, count_side = fire(lin_lattice)


def stat_fires(L, p, t):
    Ts = []
    Shs = []
    for n in range(1, t): #t - times (fires)
        forst = gener_burn_fr(L,p)
        T, Sh = fire(forst, L)
        Ts.append(T)
        Shs.append(Sh)
    no = Shs.count(0)
    fraction = 1-float(no)/t
    av_tt = np.average(Ts)
    shh = [x for x in Shs if x!=0]
    if shh==[]:
        av_sh = 0
    else:
        av_sh = np.average(shh)
    return av_tt, av_sh, fraction


tt, sh, frac = stat_fires(100, 0.47, 10)
print(tt)
print(sh)
print(frac)



"""
def stat_fires_onetree(L, p, t):
    Ts = []
    Shs = []
    for n in range(1, t): #t - times (fires)
        forst = gener_burn_1t(L,p)
        T, Sh = fire(forst, L)
        Ts.append(T)
        Shs.append(Sh)
    no = Shs.count(0)
    fraction = 1-no/t
    av_tt = np.average(Ts)
    shh = [x for x in Shs if x!=0]
    if shh==[]:
        av_sh = 0
    else:
        av_sh = np.average(shh)
    return av_tt, av_sh, fraction
"""


p = 0.01
ps = np.arange(0, 1.0, p)

#print(ps)

L = 100
t = 10

times = []
shortests = []
fractions = []

for i in ps:
    tim, s, f = stat_fires(L, i, t)
    #print([tim, i])
    times.append(tim)
    shortests.append(s)
    fractions.append(f)

inf = {"times":times, 
       "shortests":shortests, 
       "fractions":fractions}
#print(inf)
#print(times)
#print(shortests)
#print(fractions)

sm = pd.DataFrame.from_dict(inf)
sm.to_csv("output/fdata.csv", sep='\t', encoding='utf-8')

#for x in inf:
 #   plt.plot(ps, inf[x], label=x)
#plt.legend()
#lines = plt.plot(ps, inf["times"], ps, inf["shortests"], ps, inf["fractions"])

plt.figure(1, figsize=[6.4, 15.8])
plt.subplot(311)
plt.plot(ps, inf["times"])
plt.title("av life times")

plt.subplot(312)
plt.plot(ps, inf["shortests"])
plt.title("av length of the shortest path")

plt.subplot(313)
plt.plot(ps, inf["fractions"])
plt.title("av fractions of pc")
plt.subplots_adjust(top=0.95, bottom=0.03, left=0.10, right=0.95, hspace=0.15,wspace=0.35)

#plt.show()
titl = "Size "+str(L)+", times "+str(t)+", probability step "+str(p)
plt.suptitle('{}'.format(titl))
name = "L"+str(L)+"t"+str(t)+"p"+str(p)
#plt.tight_layout()
plt.savefig('output/{}.jpg'.format(name), dpi=200)
