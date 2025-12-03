# 手撕了一道基于欧式距离的最近邻查找，要求尽量用矩阵乘法，优化不必要的计算，并且构造样例跑通

from __future__ import print_function, division
import numpy as np
import math
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split  # 切分数据集为训练集和测试集
from sklearn.metrics import accuracy_score  # 计算分类预测的准确率


class KNN():
    """ K Nearest Neighbors classifier.
        k近邻分类器
    输入参数:
    -----------
    k: int
        选择的近邻的个数
    """
    def __init__(self, k=5):
        self.k = k

    def _vote(self, neighbor_labels):
        """ Return the most common class among the neighbor samples """
        counts = np.bincount(neighbor_labels.astype('int'))
        return counts.argmax()

    def euclidean_distance(self, x1, x2):
        """ Calculates the l2 distance between two vectors """
        distance = 0
        # 欧氏距离
        for i in range(len(x1)):
            distance += pow((x1[i] - x2[i]), 2)
        return math.sqrt(distance)

    def predict(self, X_test, X_train, y_train):
        y_pred = np.empty(X_test.shape[0])
        # 为每个样本建立一个分类结果
        for i, test_sample in enumerate(X_test):
            #计算每个测试样本和所有训练集样本的距离，对计算出来的距离进行排序，取出前k个训练样本的索引值
            idx = np.argsort([
                self.euclidean_distance(test_sample, x) for x in X_train
            ])[:self.k]
            #使用前k个训练样本的索引值得到其对应的分类
            k_nearest_neighbors = np.array([y_train[i] for i in idx])
            #将k个里比例最多的类别赋给本样本的类别
            y_pred[i] = self._vote(k_nearest_neighbors)

        return y_pred

#加载数据
iris = load_iris()
X, Y = iris.data, iris.target
#测试集训练集拆分
X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.3)
#模型预测
knn = KNN()
y_pred = knn.predict(X_test, X_train, y_train)
print(y_test)
print(y_pred)
#计算预测精度
accuracy = accuracy_score(y_test, y_pred)
print(accuracy)
