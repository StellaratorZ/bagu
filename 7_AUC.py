# auc的计算，这里不是二分类，而是一个连续值预测，要怎么计算auc，我写了一个n3次方的方法计算，面试官让我改进为n方的复杂度
# 怎么去用蒙特卡洛模拟计算auc，改进优化复杂度


# N2的话，就是先构造所有pair，然后遍历算预测的和真实的结果一致的次数，相等要特判，加0.5，这样子


# https://blog.csdn.net/u012762410/article/details/127744611

def get_roc_auc(y_true, y_score):
    ranks = enumerate(sorted(zip(y_true, y_score), key=lambda x:x[-1]), start=1)
    pos_ranks = [x[0] for x in ranks if x[1][0]==1]
    M = sum(y_true)
    N = len(y_true)-M
    auc = (sum(pos_ranks)-M*(M+1)/2)/(M*N)
    return auc


y_true  = [0, 0, 1, 1]
y_score = [0.1, 0.4, 0.35, 0.8]

y_true =  [0,   0,   1,   1,   0,   1,   0,   1,   1,   1]
y_score = [0.1, 0.4, 0.6, 0.6, 0.7, 0.7, 0.8, 0.8, 0.9, 0.9]