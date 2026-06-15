import sys
# ================= 核心算法：N皇后回溯生成器 =================
def n_queens_generator(n):
    """
    使用生成器实现N皇后问题的回溯算法，每次 yield 一个解，
    方便图形界面按需获取并展示，避免一次性计算完导致界面卡顿。
    """
    board = [0] * n  # board[i] = col 表示第 i 行的皇后在第 col 列

    # 检查当前皇后所在的行列是否安全
    #传入新的皇后的位置,并检测之前row-1行的皇后位置判断当前位置是否安全
    def is_safe(row, col):
        for i in range(row):#依次获取每行的皇后位置board[i]
            # 检查列冲突和对角线冲突
            if board[i] == col or abs(i - row) == abs(board[i] - col):#i代表第i行有皇后
                #abs(i - row) == abs(board[i] - col)表示与board[i]位置处的皇后行数和列数之差相等,即在对角线上
                return False
        return True

    #暴力递归算法
    def backtrack(row):
        if row == n: #到达树形结构的最后一行时,代表当前为一个确定的解
            yield board.copy()  # 找到一个解，返回当前状态的副本
            return
        
        for col in range(n):
            if is_safe(row, col):#目前为之是存在安全位置的
                board[row] = col
                yield from backtrack(row + 1)  # 递归进入下一行,产生树形结构
                board[row] = -1  # 回溯撤销操作(虽然会被覆盖，但保持逻辑严谨),将当前皇后的位置置为-1
    yield from backtrack(0)
    
def n_queens_generator_treeCut(n):
    """
    使用解空间树和剪枝技术优化的N皇后生成器
    """
    board = [0] * n
    
    # 剪枝状态标记数组
    # 列占用情况，大小为 n
    cols = [False] * n 
    # 主对角线占用情况 (row - col + n)，范围为 [1, 2n-1]，大小设为 2 * n 即可
    diag1 = [False] * (2 * n) # 依据棋子索引获取主对角线棋盘格是否有其他皇后
    # 副对角线占用情况 (row + col)，范围为 [0, 2n-2]，大小设为 2 * n 即可
    diag2 = [False] * (2 * n) # 同理

    def backtrack(row):
        if row == n:
            yield board.copy()
            return
        
        for col in range(n):
            # O(1) 时间复杂度的可行性剪枝检查
            # 如果当前列、主对角线、副对角线都没有被占用，则安全
            if not cols[col] and not diag1[row - col + n] and not diag2[row + col]:
                # 选择：放置皇后并标记占用状态
                board[row] = col
                cols[col] = True
                diag1[row - col + n] = True
                diag2[row + col] = True
                
                yield from backtrack(row + 1)
                
                # 撤销：回溯并恢复状态
                cols[col] = False
                diag1[row - col + n] = False
                diag2[row + col] = False

    yield from backtrack(0)
