from logging.config import valid_ident
import numpy as np 
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tqdm import tqdm

# 数据构造
np.random.seed(0)
n_samples = 2000
n_features = 8
X = np.random.randn(n_samples,n_features)

true_w = np.array([1.5,-2.0,0.7,0,3.2,-1.3,0.5,2.0])
true_b = 4.0

noise = np.random.randn(n_samples)*0.5
Y = X.dot(true_w)+true_b+noise

scaler = StandardScaler()
X = scaler.fit_transform(X)

ones = np.ones((X.shape[0],1))
X = np.hstack([X,ones])

X_train,X_test,Y_train,Y_test = train_test_split(X,Y, test_size=0.2,shuffle=True)

def get_batch(batchsize,X,Y):
    n = X.shape[0]
    idx = np.random.permutation(n)
    for i in range(0,n,batchsize):
        j = idx[i:i+batchsize]
        yield X[j], Y[j]
    
def mse(X,Y,W):
    return 0.5*np.mean((X@W - Y)**2)

def diff_mse(X,Y,W):
    return X.T @ (X@W - Y)/X.shape[0]

def train(num_epochs,batch_size,validate_every,W0,X_train,Y_train,X_test,Y_test,lr):
    W = W0.copy()
    loss_train = []
    loss_val = []

    for epoch in tqdm(range(num_epochs)):
        epoch_loss = 0
        n_total = 0
        for xb,yb in get_batch(batch_size,X_train,Y_train):
            loss = mse(xb,yb,W)
            grad = diff_mse(xb,yb,W)

            W -= lr*grad
            
            epoch_loss += loss * xb.shape[0]
            n_total+=xb.shape[0]
        epoch_loss /= n_total
        loss_train.append(epoch_loss)
        
        if epoch % validate_every ==0:
            vloss = mse(X_test,Y_test,W)
            loss_val.append(vloss)
            print(f"epoch {epoch},train={epoch_loss:.4f},val={vloss:.4f}")
    return W
lr = 0.001
num_epochs = 200
batch_size = 64
validate_every = 5



W0 = np.random.randn(X.shape[1])*0.01
W = train(num_epochs,batch_size,validate_every,W0,X_train,Y_train,X_test,Y_test,lr)











# GitHub 创建空仓库

# VS Code

# git init

# git remote add origin ...

# git add .

# git commit -m "first commit"

# git push -u origin main

# 创建 dev 分支

# git checkout -b dev

# 修改

# git add .

# git commit -m ...

# git push -u origin dev

# 下载 main

# git clone -b main 仓库地址