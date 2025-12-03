
# 1、 实现多元线性回归+反向传播，不能用tensor，需要自己构造测试用例。
# 2、 手写反向梯度下降，具体求导，首先损失对p求导，然后p对sigmoid求导，然后sigmoid对w参数矩阵求导，数学公式推导一遍🥲

# 3、 手撕算法:推导策略梯度定理PG的梯度关键公式和代码。

# 问交叉熵，手写反向梯度下降，具体求导首先损失对p求导，然后p对sigmoid求导，然后sigmoid对w参数矩阵求导，数学公式推导一遍…

# 注意：不要中途梯度方向写反+构造的数据noise太大差点没收敛，最终还是ac

# https://www.codeleading.com/article/55316607616/

# https://www.cnblogs.com/juheblogs/p/18237026
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tqdm import tqdm
# import matplotlib.pyplot as plt


# ========= 构造自定义数据 =========
np.random.seed(0)
n_samples = 2000     # 数据量
n_features = 8       # 特征数，与原 California Housing 一样
# 随机生成特征
X = np.random.randn(n_samples, n_features)
# 人为指定真实参数（用于生成 Y）
true_w = np.array([1.5, -2.0, 0.7, 0, 3.2, -1.3, 0.5, 2.0])
true_b = 4.0
# 生成标签：线性关系 + 噪声
noise = np.random.randn(n_samples) * 0.5
Y = X.dot(true_w) + true_b + noise

# ========= 标准化 =========
# ① fit：先按列计算每一维特征的均值 μ_j 与标准差 σ_j；
# ② transform：把原始矩阵按列做变换
# X[:,j] = (X[:,j] − μ_j) / σ_j；
# 返回新的已标准化矩阵，并原地赋值给 X。
scaler = StandardScaler()
X = scaler.fit_transform(X)
# 添加 bias 列
ones = np.ones((X.shape[0], 1))
X = np.hstack([X, ones])
# ========= 划分数据 =========
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, shuffle=True
)




# ========== batch 生成 ==========
def get_batch(batchsize, X, Y):
    n = X.shape[0]
    idx = np.random.permutation(n)
    for i in range(0, n, batchsize):
        j = idx[i:i+batchsize]
        yield X[j], Y[j]

# ========== 损失与梯度 ==========
def mse(X, Y, W):
    return 0.5 * np.mean((X @ W - Y)**2)

def diff_mse(X, Y, W):
    return X.T @ (X @ W - Y) / X.shape[0]

# ========== 训练 ==========
def train(num_epochs, batch_size, validate_every, W0, X_train, Y_train, X_test, Y_test):
    W = W0.copy()

    loss_train = []
    loss_val = []

    for epoch in tqdm(range(num_epochs)):
        epoch_loss = 0
        n_total = 0

        for xb, yb in get_batch(batch_size, X_train, Y_train):
            loss = mse(xb, yb, W)
            grad = diff_mse(xb, yb, W)

            W -= lr * grad

            epoch_loss += loss * xb.shape[0]
            n_total += xb.shape[0]

        epoch_loss /= n_total
        loss_train.append(epoch_loss)

        if epoch % validate_every == 0:
            vloss = mse(X_test, Y_test, W)
            loss_val.append(vloss)
            print(f"Epoch {epoch}, train={epoch_loss:.4f}, val={vloss:.4f}")

    # plot_loss(np.array(loss_train), np.array(loss_val), validate_every)
    return W

# ========== 运行 ==========
lr = 0.001
num_epochs = 200
batch_size = 64
validate_every = 5

# 稳定初始化  “把权重向量 W0 初始化成很小的随机数”，以便神经网络或线性模型开始训练。
W0 = np.random.randn(X.shape[1]) * 0.01

W = train(num_epochs, batch_size, validate_every, W0, X_train, Y_train, X_test, Y_test)




# # ========== 绘图函数 ==========
# def plot_loss(train_loss, val_loss, validate_every):
#     plt.figure(figsize=(8,5))
#     plt.plot(train_loss, label="Train Loss")
#     plt.plot(np.arange(0, len(train_loss), validate_every), val_loss, label="Validation Loss")
#     plt.xlabel("Epoch")
#     plt.ylabel("Loss")
#     plt.legend()
#     plt.grid()
#     plt.show()


# # ========== 数据加载 ==========
# X, Y = fetch_california_housing(return_X_y=True)

# # 特征标准化（非常重要！）
# scaler = StandardScaler()
# X = scaler.fit_transform(X)

# # 添加 bias 列
# ones = np.ones((X.shape[0], 1))
# X = np.hstack([X, ones])

# # 划分数据
# X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, shuffle=True)

# import numpy as np