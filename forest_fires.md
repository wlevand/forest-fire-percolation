# Forest fires: task and results

## Task

Based on [Exercise 2](https://ethz.ch/content/dam/ethz/special-interest/baug/ifb/ifb-dam/homepage-IfB/Education/bsc_courses/bsc-intro-comphys/documents/ex02.pdf) from the ETH Zurich course "Introduction to Computational Physics" (autumn 2018). In short:

1. Create an N × N grid where each cell contains a tree with probability p.
2. Set the first row on fire. Let the fire spread to neighbouring trees until nothing burns. Check if the fire reached the last row.
3. Repeat with many random forests and different values of p. Measure how often the fire crosses the forest, how fast the fire crosses, and how long the fire lasts. Find the threshold value of p.

## Results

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

![Results for a 100 × 100 forest](original_outputs/L100t10p0.01.jpg)