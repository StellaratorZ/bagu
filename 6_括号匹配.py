# 括号匹配 + 用概率有偏生成器，实现无偏生成器

### 括号匹配：
class Solution:
    def isValid(self, s: str) -> bool:
        dic = ({'(':')','{':'}','[':']','?':'?'})
        stack = ['?']
        for c in s:
            if c in dic:
                stack.append(c)
            elif dic[stack.pop()]!=c:
                return False
        return len(stack)==1


# 用概率有偏生成器，实现无偏生成器：：
import random
from collections import Counter

# ----- 模拟有偏生成器（仅用于演示） -----
def biased_bit(p=0.8):
    """模拟一个返回1的概率为 p 的有偏0/1生成器"""
    return 1 if random.random() < p else 0

# ----- von Neumann 无偏化单次函数 -----
def fair_bit(biased_bit_func):
    """
    用有偏生成器 biased_bit_func 生成一个无偏（公平）的0/1。
    biased_bit_func: 无参函数，返回0或1（有偏）。
    该函数可能会阻塞（不断重试）直到产生一个输出对 01 或 10。
    """
    while True:
        a = biased_bit_func()
        b = biased_bit_func()
        if a == 0 and b == 1:
            return 0
        if a == 1 and b == 0:
            return 1
        # if a==b -> 丢弃，继续循环

# ----- 作为生成器使用（可用作迭代器） -----
def fair_bits_generator(biased_bit_func):
    """
    无限生成无偏比特的生成器（yield）。
    使用: gen = fair_bits_generator(lambda: biased_bit(0.7)); next(gen)
    """
    while True:
        yield fair_bit(biased_bit_func)

# ----- 测试：统计频率，验证无偏性 -----
if __name__ == "__main__":
    random.seed(42)
    p = 0.9  # 有偏生成器返回1的概率（仅用于模拟）
    N = 20000
    gen = fair_bits_generator(lambda: biased_bit(p))  # （1）lambda: biased_bit(p) 是一个“函数”   （2）fair_bits_generator(...) 接收这个函数，返回一个“无偏比特生成器”
    cnt = Counter()
    for _ in range(N):
        bit = next(gen)  # 给我生成这个序列的下一个元素
        cnt[bit] += 1

    print(f"模拟有偏 p={p}, 生成 {N} 个无偏位")
    print(f"0 的数量: {cnt[0]}, 1 的数量: {cnt[1]}")
    print(f"0 的频率: {cnt[0]/N:.4f}, 1 的频率: {cnt[1]/N:.4f}")
