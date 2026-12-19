import os

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation, colors

os.makedirs("output", exist_ok=True)

#generate latice pp - probability of a tree
def gener_forest(L, p):
    lin_forest = [np.random.choice([1, 2], p=[1-p, p]) for k in range(L*L)]
    return lin_forest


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
"""fire model - returns the life time
and the shortest path (length)
"""
def fire_simple(forest, L):
    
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
            forest[ii]=4
            time+=1
    return time, sh_path


def fire_simple_im(forest, L, neighbourhood, images, cmap, norm):
    time = 0
    sh_path = 0
    while 3 in forest and 2 in forest:
        ind = [i for i, x in enumerate(forest) if x == 3]
        if (any(e in ind for e in range((L*L-L+1),L*L))) and (sh_path==0):
            sh_path=time
        for ii in ind:
            for k in neighbourhood[ii]:
                if forest[k]==2:
                    forest[k]=3
            forest[ii]=4
            time+=1
        s1 = np.reshape(forest, (L,L))
        
        im = plt.imshow(s1, cmap=cmap, norm=norm)
        images.append([im])
    return images, time, sh_path

#generate forest with ignition - 1st row
def gener_burn_fr(L, p):
    forst = gener_forest(L, p)
    ff = first_row_burn(forst, L)
    return ff #fire started in the forest

#generate forest with ignition -1 tree
def gener_burn_1t(L, p):
    forst = gener_forest(L, p)
    ff = random_tree_burn(forst, L)
    return ff


#fire animation
def fire_anim(forest, L):
    #anim settings
    cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    # borders between colors: 1 = white (no tree), 2 = green (tree), 3 = red (burning), 4 = black (burnt)
    # 4 colors need 5 borders
    bounds=[0.5, 1.5, 2.5, 3.5, 4.5]
    norm = colors.BoundaryNorm(bounds, cmap.N)
    
    ims = []
    time = 0
    sh_path = 0
    dnbr = {i : diagnbr(i, L) for i in range(L*L)}
    count_trees = forest.count(2)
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
        s7 = np.reshape(forest, (L,L))
        plt.xticks([])
        plt.yticks([])
        im = plt.imshow(s7, cmap=cmap, norm=norm)
        ims.append([im])
    #print(ims)
    
    return ims, time, sh_path, count_trees



#input
size = 100
prob = 0.47



def animate_fire(size, prob):
    # make a color map of fixed colors
    cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    # borders between colors: 1 = white (no tree), 2 = green (tree), 3 = red (burning), 4 = black (burnt)
    # 4 colors need 5 borders
    bounds=[0.5, 1.5, 2.5, 3.5, 4.5]
    norm = colors.BoundaryNorm(bounds, cmap.N)
    
    #set a figure
    fig = plt.figure()
    ims = []
    
    
    plt.xticks([])
    plt.yticks([])
    
    #neighbours for each element in forest
    dnbr = {i : diagnbr(i, size) for i in range(size*size)}
    
    #starting forest
    S22 = gener_forest(size, prob)
    ss1 = np.reshape(S22, (size,size))
    
    
    #draw start
    #plt.xticks([])
    #plt.yticks([])
    im1 = plt.imshow(ss1, cmap=cmap, norm=norm)
    ims.append([im1])
    
    
    #ignite
    first_row_burn(S22, size)
    ss22 = np.reshape(S22, (size,size))
    
    #draw ignition
    #plt.xticks([])
    #plt.yticks([])
    im2 = plt.imshow(ss22, cmap=cmap, norm=norm)
    ims.append([im2])
    
    #get images
    imgs, t, sh = fire_simple_im(S22, size, dnbr, ims, cmap, norm)
    plt.title("Time {}, the shortest {}".format(t, sh))
    #animation
    ani = animation.ArtistAnimation(fig, imgs, interval=150, blit=True,repeat_delay=1000)
    name = str(str(size)+"_"+str(prob))
    ani.save('output/fire{}.mp4'.format(name), fps=15,dpi=200, extra_args=['-vcodec', 'libx264'])
    ani.save('output/fire{}.gif'.format(name), dpi=200, writer='imagemagick')
    return

animate_fire(size, prob)
"""
ps = np.arange(0, 1.0, 0.1)
for i in ps:
    animate_fire(size, i)
"""

