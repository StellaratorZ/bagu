# 实现矩阵乘法，实现完了会问知道怎么降低时间复杂度吗。这个不会，然后告状可以用分块方法。


def matrix_multiply(A, B):
    # 获取矩阵 A 和 B 的尺寸
    n = len(A)
    m = len(B[0])
    k = len(B)
    
    # 创建结果矩阵 C，尺寸为 (n, m)
    C = [[0] * m for _ in range(n)]
    
    # 执行矩阵乘法
    for i in range(n):
        for j in range(m):
            C[i][j] = sum(A[i][p] * B[p][j] for p in range(k))
    
    return C

# 示例使用
A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8],
    [9, 10],
    [11, 12]
]

result = matrix_multiply(A, B)
for row in result:
    print(row)





####优化：

# 在大矩阵中，传统的三层循环会引发大量缓存未命中。块矩阵方法通过把矩阵分割成小块确保块在 CPU 缓存中循环利用：
# 每个 b×b 子块在被加载到缓存后会被重复使用多次（内部 k 循环变成对块内所有元素的运算），提高缓存重用率；
# 访问模式变得更“连续”（在行主序语言中按行访问，或在列主序时按列访问）；



def block_matrix_multiply(A, B, block_size=64):
    n = len(A)
    m = len(B[0])
    k = len(B)

    C = [[0]*m for _ in range(n)]

    for ii in range(0, n, block_size):
        for jj in range(0, m, block_size):
            for kk in range(0, k, block_size):
                for i in range(ii, min(ii+block_size, n)):
                    A_i = A[i]
                    C_i = C[i]
                    for p in range(kk, min(kk+block_size, k)):
                        Ap = A_i[p]
                        Bp = B[p]
                        for j in range(jj, min(jj+block_size, m)):
                            C_i[j] += Ap * Bp[j]
                            # C[i][j] += A[i][p]*B[p][j]
    return C
# 示例使用
A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8],
    [9, 10],
    [11, 12]
]

result = block_matrix_multiply(A, B)
for row in result:
    print(row)

