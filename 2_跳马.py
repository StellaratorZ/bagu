# 马走日仿真模拟计算平均步数，4x4的棋盘，(0,0)处有一个马，按照“马走日”的走法，计算首次到达四个角的需要的步数的期望

# https://zhuanlan.zhihu.com/p/9974119825


# 对于非目标格子 𝑖，令 𝐸(𝑖)表示从 𝑖 首次到达目标所需的期望步数。由条件期望可得方程：


import numpy as np

N = 4
moves = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(-1,2),(1,-2),(-1,-2)]

def inside(x,y):
    return 0<=x<N and 0<=y<N
index = {(x,y):x*N+y for x in range(N) for y in range(N)}

target = (3,3)
target_id = index[target]

A = np.zeros((N*N,N*N))
b = np.zeros(N*N)

for x in range(N):
    for y in range(N):
        i = index[(x,y)]

        if (x,y) == target:
            A[i,i] = 1
            b[i]=0
            continue
        
        next_states = []
        for dx,dy in moves:
            nx,ny = x+dx,y+dy
            if inside(nx,ny):
                next_states.append(index[(nx,ny)])
        
        # 在第 i 个方程中，变量 E(j) 的系数是 -1/k           
        k = len(next_states)

        A[i,i] = 1
        for j in next_states:
            A[i,j] -= 1.0/k
        b[i] = 1
E = np.linalg.solve(A,b)
# print(E[index[(0,0)]])
E_board = np.zeros((N,N))
for x in range(N):
    for y in range(N):
        E_board[x,y] = E[index[(x,y)]]
        
np.set_printoptions(precision=5, suppress=True)
print(E_board)




############蒙特卡罗模拟

import random
import numpy as np

N = 4
moves = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
def inside(x,y): return 0<=x<N and 0<=y<N

def simulate_once(start=(0,0), target=(3,3), max_steps=100000):
    x,y = start
    steps = 0
    while (x,y) != target and steps < max_steps:
        nexts = [(x+dx, y+dy) for dx,dy in moves if inside(x+dx, y+dy)]
        x,y = random.choice(nexts)
        steps += 1
    return steps

trials = 20000
results = [simulate_once() for _ in range(trials)]
print("Monte Carlo estimate:", sum(results)/trials)
print("Median:", np.median(results))
