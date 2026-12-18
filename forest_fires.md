### Task 1
- Write a program to study percolation on a square lattice of an arbitrary size N × N and occupying probability p. Draw the **square lattice** using a graphical tool. For your convenience, we provide you with a function (in C++) which you can use for this task. It is a simple program which generates an output image of the lattice in ppm format. You can download it from the course web page by clicking on the link latticeview.zip. Of course, feel free to write your own code or use any other visualization tool.
### Task 2 - Forest fires
Write the program for a simple model for forest fires. This can be used to check if a sample contains a spanning cluster (i.e. it percolates):
- For a set of parameters N and p, create a square lattice, like in the previous task (representing the forest). Color the occupied sites with green (representing trees).
- In the first time step burn all the trees in the **first row** (change the color to red).
- In the next time step, burn all the trees neighbouring the burning trees (red ones) and burn out the previously burning trees (change their color to black).
- Repeat the same until the fire stops.
- Could you find a spanning cluster?
- You can now measure the following quantities:
    - **the shortest path**, i.e. the number of time steps that the fire needs to reach the other side (in the case the sample has spanning clusters).
    - **the life time of the fire** defined as the total number of time steps needed before the fire stops.
### Task 3 - Statistics
Use the program of Task 2 to make statistics for the probability to find a spanning cluster (OPTIONAL: the shortest path and the life time of the fire) as described in the following:
- For a given **N and p** make several measurements (e.g. 1000) using different seeds for the random number generator, and compute **the fraction of samples with percolative cluster**, **the average shortest path** (when percolation occurs), and **the time of the fire**.
- Repeat the same for different values of p. Plot the results against p.
- Change N and compare the results. (For each N you should obtain a curve.)
- Find the value of **the threshold probability pc** for which the system changes its behaviour.
Please consider the following points:
    - You should use in principle **a high quality random generator**. However, for your purpose you may use drand48() (in C/C++).
    - Choosing a site to be occupied with probability p can be simply done in the following way: generate a random number between 0 and 1 if it is smaller than p set the site as occupied.
    - Put your results and comments in a brief report (preferably pdf) and submit it as described in the exercise 1.

---

1.Input:
N = 100
p = 0.47
Measurements = 10  

Output:

the fraction of samples with percolative cluster* = 1.0
the average shortest path (when percolation occur) = 4033.222222222222
the time of the fire = 4424.666666666667

*percolative cluster - from top to bottom; when the shortest path ≠ 0

---

2. Input:

N = 100
Measurements = 10  
p = [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35000000000000003, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41000000000000003, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47000000000000003, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.5700000000000001, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.6900000000000001, 0.7000000000000001, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.8200000000000001, 0.8300000000000001, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.9400000000000001, 0.9500000000000001, 0.96, 0.97, 0.98, 0.99]

Output:

L100t10p0.01.jpg
fdata.csv

![alt text](L100t10p0.01.jpg)