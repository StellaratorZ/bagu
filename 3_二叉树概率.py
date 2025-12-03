# https://www.luogu.com.cn/problem/U299728


# 然后换了一个给三层平衡二叉树剪枝，每一个结点随机选择，让我求把这个树剪完的次数的期望

# https://cn.bing.com/search?q=%E6%B1%82%E6%8A%8A%E8%BF%99%E4%B8%AA%E6%A0%91%E5%89%AA%E5%AE%8C%E7%9A%84%E6%AC%A1%E6%95%B0%E7%9A%84%E6%9C%9F%E6%9C%9B&qs=n&form=QBRE&sp=-1&lq=0&pq=%E6%B1%82%E6%8A%8A%E8%BF%99%E4%B8%AA%E6%A0%91%E5%89%AA%E5%AE%8C%E7%9A%84%E6%AC%A1%E6%95%B0%E7%9A%84%E6%9C%9F%E6%9C%9B&sc=0-13&sk=&cvid=4E75D30A77C44AB58CA74D3E12339C43

# 关键:对于一个节点来说，假如剪到他的概率是p，那么剪掉这个节点次数的期望就是0*（1-p）+1*p=p
# 那么剪掉所有节点的期望就是Σp

# 两个思路：思路1,
# 对于当前节点 node 所在的树：

# 总节点数：total_size = 1 + left_size + right_size

# 每个节点被选中的概率等于它在整棵树中的节点占比。
# 那么
# E(T)=P(选根)⋅1+P(选左)⋅(1+E(右+根))+P(选右)⋅(1+E(左+根))


# 思路2：对于每个节点来说，想贡献 1 次操作的概率，就是他在他的祖先链中被优先选到的概率，即1/depth[i]
# p怎么算：假入想剪这个点，那么这个点的前面的点都没有被剪掉，假设节点深度为depth[i]，那么剪到这个节点的概率就是1/depth[i]


# 思路1：



# 思路2：
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def expected_steps(root: TreeNode) -> float:
    """
    计算删除整棵树的期望步数
    核心公式：期望 = sum(1/depth[i] for each node i)
    """
    total = 0.0

    def dfs(node, depth):
        nonlocal total
        if not node:
            return
        total += 1 / depth  # 当前节点的贡献
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)
    
    dfs(root, 1)  # 根节点深度为1
    return total

# 示例
# 构造二叉树
#       1
#      / \
#     2   3
root = TreeNode(1, TreeNode(2), TreeNode(3))


# # 3. 完全二叉树（深度 2）
# #       1
# #     /   \
# #    2     3
# #   / \   / \
# #  4   5 6   7

# root = TreeNode(1,
#                 TreeNode(2, TreeNode(4), TreeNode(5)),
#                 TreeNode(3, TreeNode(6), TreeNode(7)))

print(expected_steps(root))  # 输出期望步数













# def build_tree(arr: List[Optional[int]]) -> Optional[TreeNode]:
#     """
#     按层序遍历数组构造二叉树
#     空节点用 None 表示
#     例: build_tree([1,2,3,None,4]) 返回
#             1
#            / \
#           2   3
#            \
#             4
#     """
#     if not arr or arr[0] is None:
#         return None
#     root = TreeNode(arr[0])
#     q = deque([root])
#     i = 1
#     while q and i < len(arr):
#         node = q.popleft()
#         # 左孩子
#         if i < len(arr) and arr[i] is not None:
#             node.left = TreeNode(arr[i])
#             q.append(node.left)
#         i += 1
#         # 右孩子
#         if i < len(arr) and arr[i] is not None:
#             node.right = TreeNode(arr[i])
#             q.append(node.right)
#         i += 1
#     return root




# def build_full_tree(depth: int) -> Optional[TreeNode]:
#     """
#     构造深度为 depth 的满二叉树，节点值=层序编号（根为 1）
#     深度 1 只有根节点；深度 d 共有 2^d - 1 个节点
#     """
#     if depth <= 0:
#         return None
#     total = (1 << depth) - 1          # 节点总数 2^d - 1
#     root = TreeNode(1)
#     q = deque([root])
#     idx = 2
#     while idx <= total:
#         node = q.popleft()
#         # 左孩子
#         node.left = TreeNode(idx)
#         q.append(node.left)
#         idx += 1
#         # 右孩子
#         node.right = TreeNode(idx)
#         q.append(node.right)
#         idx += 1
#     return root
