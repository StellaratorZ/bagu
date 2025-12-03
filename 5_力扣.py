# 二分查找 + 旋转数组二分查找
# 字节耻辱性大败，干掉他！！

# 1、画图分情况讨论：2、掌握二分法的公式

####二分查找
def search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (right - left) // 2 + left
        num = nums[mid]
        if num == target:
            return mid
        elif num > target:
            right = mid - 1
        else:
            left = mid + 1
    return -1
# 旋转数组二分查找
# 分情况：mid在左，target在左：小于mid (l,mid-1) 大于mid：(mid+1,r) ;target在右：(mid+1,r)  那么判断条件汇总为：mid在左时，只有target在左且小于mid才为(1,mid-1),其他都是(mid+1,r)
def search( nums, target):
    if not nums:
        return -1
    n = len(nums)
    left,right = 0,n-1
    while left<=right:
        mid = (left+right)//2
        if nums[mid]==target:
            return mid
        if nums[mid]>=nums[0]:
            if (target>=nums[0] and target<nums[mid]):
                right = mid-1
            else:
                left = mid+1
        else:
            if (target<nums[0] and target>nums[mid]):
                left = mid+1
            else:
                right = mid-1
    return -1
                
# 2
# 给定一个整数数组 asteroids，表示在同一行的小行星。对于数组中的每一个元素，其绝对值表示小行星的大小，正负表示小行星的移动方向(正表示向右移动，负表示向左移动)。每一颗小行星以相同的速度移动。
# 找出碰撞后剩下的所有小行星。碰撞规则:两个小行星相互碰撞，较小的小行星会爆炸。如果两颗小行星大小相同，则两颗小行星都会爆炸。两颗移动方向相同的小行星，永远不会发生碰撞。示例 1:
# 输入:asteroids =[5,10,-5]
# 输出:[5,10]
# 解释:10 和-5 碰撞后只剩下10。5 和 10 永远不会发生碰撞,
# 示例 2:
# 输入:asteroids =[8,-8]
# 输出:[]
# 解释:8 和 -8 碰撞后，两者都发生爆炸。

# 3
# 算法，类似于两数之和，
# 输入:array=[1，2，5，2，-1，3，1，2]，sum=4输出:[[1,3],[1,3],[5,-1],[2,2],[2,2],[2,2]]

# 4
# 手撕代码(20min)：顺时针螺旋遍历矩阵。
# 思路：左-右  上-下 右-左 下-上循环
def spiralOrder(matrix):
    if not matrix: return []
    l,r,t,b = 0,len(matrix[0])-1,0,len(matrix)-1  # 注意这里的r和b分别代表右、下边界的索引
    ans = []
    while True:
        for i in range(l,r+1):ans.append(matrix[t][i])
        t+=1
        if t>b: break
        for j in range(t,b+1): ans.append(matrix[j][r])
        r-=1
        if l>r:break
        for i in range(r,l-1,-1):ans.append(matrix[b][i])
        b-=1
        if t>b:break
        for j in range(b,t-1,-1):ans.append(matrix[j][l])
        l+=1
        if l>r:break
    return ans


        

# 5
# 给你一个正整数 n，可以将其分解为多个正整数的和(可以分解为自身)，如下:
# n=1十2十··十k
# 请找出分解出的多个 “;连乘的最大结果是多少，即求解 max’i。
# 如果可以将正整数 ” 分解为多个正数的和，即 ;可以是小数，求解 max 】’i。

# 整数拆分问题：完全背包  dp[j]是整数j的最大拆分乘积
def integerBreak(n):
    dp = [1] * (n + 1)
    for i in range(1, n):
        for j in range(i, n + 1):
            dp[j] = max(dp[j], dp[j - i] * i)
    return dp[n]

# 试图用一个数 i 来组成总和 j，
# 如果 j = (j - i) + i，
# 那么最大乘积可能由 “最大拆分乘积 dp[j-i] 乘以 i” 得到。




# # 6
# 给你一个字符串表达式 s，请你实现一个基本计算器来计算并返回它的值。
# 注意:不允许使用任何将字符串作为数学表达式计算的内置函数，比如
# eval()。
def calculate(s):
    ops = [1]
    sign = 1

    ret = 0
    n = len(s)
    i = 0
    while i < n:
        if s[i] == ' ':
            i += 1
        elif s[i] == '+':
            sign = ops[-1]
            i += 1
        elif s[i] == '-':
            sign = -ops[-1]
            i += 1
        elif s[i] == '(':
            ops.append(sign)
            i += 1
        elif s[i] == ')':
            ops.pop()
            i += 1
        else:
            num = 0
            while i < n and s[i].isdigit():
                num = num * 10 + ord(s[i]) - ord('0')
                i += 1
            ret += num * sign
    return ret



# 7
# 我说都会一些，比较擅长组合计数。但他问了我个DP为什么要有无后效性，凭借自己理解讲了一通，面试官没听懂又让我概括一遍。
# 然后问我，我大体思路和时间复杂度的区别都讲了。接着让我比较一下哪个快我讲了快排退化的特殊情况，说一般用快排，缓存命中率高常数小。问我为什么，我说了个空间局部性，快排访存比较连续。
# 然后就开始拷打我操作系统，问了个按页存储的问题说不清楚。然后换了个问题，问进程和线程的区别，不会99。


# 8
# 翻转二叉树

def invertTree(root):
    if not root:
        return
    stack = [root]
    while stack:
        node = stack.pop()
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
        node.left,node.right = node.right,node.left
    return root




## 堆排序
# 建最大堆（Build Max Heap）
# 将数组转化为最大堆，使得堆顶是最大值。

# 将堆顶（最大值）与末尾元素交换
# 把最大值放到数组末尾。

# 缩小堆的范围，并重新调整堆（Heapify）

# 重复步骤 2 和 3，直到堆大小为 1。
def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # 左子节点
    if left < n and arr[left] > arr[largest]:
        largest = left

    # 右子节点
    if right < n and arr[right] > arr[largest]:
        largest = right

    # 如果根节点不是最大，交换并继续 heapify
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)

    # 1. 建最大堆
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # 2. 逐个取出堆顶元素放到末尾
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)

    return arr

# 示例
arr = [12, 11, 13, 5, 6, 7]
print(heap_sort(arr))



##  快排：

def quick_sort(nums, left, right):
    if left >= right:
        return

    i, j = left, right
    pivot = nums[(left + right) // 2]

    while i <= j:
        while nums[i] < pivot:
            i += 1
        while nums[j] > pivot:
            j -= 1
        if i <= j:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

    quick_sort(nums, left, j)
    quick_sort(nums, i, right)


# 示例
arr = [5, 2, 9, 1, 3]
quick_sort(arr, 0, len(arr) - 1)
print(arr)
