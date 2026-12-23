# Designer Door Mat

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Mr. Vincent works in a door mat manufacturing company. One day, he designed a new door mat with the following specifications: 

- Mat size must be $N  $X$  M$. ($N$ is an odd natural number, and $M$ is $3$ times $N$.)
- The design should have 'WELCOME' written in the center.
- The design pattern should only use `|`, `.` and `-` characters.

__Sample Designs__

```
    Size: 7 x 21 
    ---------.|.---------
    ------.|..|..|.------
    ---.|..|..|..|..|.---
    -------WELCOME-------
    ---.|..|..|..|..|.---
    ------.|..|..|.------
    ---------.|.---------
    
    Size: 11 x 33
    ---------------.|.---------------
    ------------.|..|..|.------------
    ---------.|..|..|..|..|.---------
    ------.|..|..|..|..|..|..|.------
    ---.|..|..|..|..|..|..|..|..|.---
    -------------WELCOME-------------
    ---.|..|..|..|..|..|..|..|..|.---
    ------.|..|..|..|..|..|..|.------
    ---------.|..|..|..|..|.---------
    ------------.|..|..|.------------
    ---------------.|.---------------
```    



**Input Format**

A single line containing the space separated values of $N$ and $M$.  


**Constraints**

+ $5 < N < 101$
+ $15 < M < 303$

**Output Format**

Output the design pattern.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-23T17:21:58.211Z  

```py
# Enter your code here. Read input from STDIN. Print output to STDOUT
n, m = map(int, input().split())

# Upper part
for i in range(1, n, 2):
    pattern = '.|.' * i
    print(pattern.center(m, '-'))

# Middle part
print('WELCOME'.center(m, '-'))

# Lower part
for i in range(n-2, 0, -2):
    pattern = '.|.' * i
    print(pattern.center(m, '-'))

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/designer-door-mat/problem)