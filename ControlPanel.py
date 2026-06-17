import tkinter as tk
from tkinter import ttk
import time  # 新增：导入时间模块用于性能统计

import NQGenerator as NQG

# ================= Tkinter 控制面板模块 =================
class ControlPanel:
    def __init__(self, chess_board,max_n = 18):#棋盘默认最大为12,可修改,高于12时性能会严重下降
        self.chess_board = chess_board
        self.solutions = []
        self.current_n = 4
        #设置最大N值
        self.max_n = max_n
        #是否启用树剪枝模式
        
        # 创建主窗口
        self.root = tk.Tk()
        self.root.title(f"Control Panel")
        
        # N值设置区
        frame_top = tk.Frame(self.root, padx=10, pady=5)
        frame_top.pack(fill=tk.X)
        tk.Label(frame_top, text="N Value:").pack(side=tk.LEFT)
        self.n_entry = tk.Entry(frame_top, width=5)
        self.n_entry.insert(0, "4")
        self.n_entry.pack(side=tk.LEFT, padx=5)
        
        calc_btn = tk.Button(frame_top, text="Solve It", command=self.calculate_solutions)
        calc_btn.pack(side=tk.LEFT, padx=5)
        
        # 算法选择区
        frame_algo = tk.Frame(self.root, padx=10, pady=5)
        frame_algo.pack(fill=tk.X)
        tk.Label(frame_algo, text="Algorithm:").pack(side=tk.LEFT)
        
        self.algo_var = tk.IntVar(value=0) # 0: 基础回溯, 1: 树剪枝
        tk.Radiobutton(frame_algo, text="Basic Backtracking", variable=self.algo_var, value=0).pack(side=tk.LEFT)
        tk.Radiobutton(frame_algo, text="Tree Cutting", variable=self.algo_var, value=1).pack(side=tk.LEFT)
        
        # 性能统计展示区 
        self.status_label = tk.Label(self.root, text="Ready to solve...", 
                                     fg="blue", anchor="w", padx=10)
        self.status_label.pack(fill=tk.X, pady=(5, 0))
        
        # 结果显示与选择区
        frame_bottom = tk.Frame(self.root, padx=10, pady=5)
        frame_bottom.pack(fill=tk.X)
        tk.Label(frame_bottom, text="Check Result:").pack(side=tk.LEFT)
        
        self.combo = ttk.Combobox(frame_bottom, state="readonly", width=20)
        self.combo.pack(side=tk.LEFT, padx=5)
        self.combo.bind("<<ComboboxSelected>>", self.on_select_solution)

    def calculate_solutions(self):
        """Press the <Let's Solve It!> button to trigger"""
        try:
            n = int(self.n_entry.get())
            if n < 1 or n > self.max_n: raise ValueError
        except ValueError:
            self.combo['values'] = ["Please input 1 ~ "+str(self.max_n)+"Decimal Numbers"]
            self.combo.current(0)
            return
            
        self.current_n = n
        # 重新生成棋盘大小
        self.chess_board.__init__(n) 
        
        # 选择算法并计算耗时
        algo_name =  (str)({0: "Basic Backtracking", 1: "Tree Cutting"}[self.algo_var.get().numerator])
        self.status_label.config(text=f"Calculating with [{algo_name}]...", fg="orange")
        self.root.update()  # 强制刷新UI，让用户看到“正在计算”的提示
        start_time = time.perf_counter()  # 开始计时
        
        # 计算所有解
        if self.algo_var.get() == 0:
            gen = NQG.n_queens_generator(n)
        elif self.algo_var.get() == 1:
            gen = NQG.n_queens_generator_treeCut(n)
        self.solutions = list(gen)
        
        end_time = time.perf_counter()    # 结束计时
        elapsed_ms = (end_time - start_time) * 1000  # 转换为毫秒
        
        # 更新下拉框选项
        display_values = [f"There is {i+1} / {len(self.solutions)} Results" for i in range(len(self.solutions))]
        if not display_values: display_values = ["No Valid Results"]
        
        self.combo['values'] = display_values
        if display_values[0] != "No Valid Results":
            self.combo.current(0)
            self.chess_board.draw(self.solutions[0])
        else:
            self.combo.current(0)
        
        # 更新性能统计标签
        total_solutions = len(self.solutions)
        self.status_label.config(
            text=f"[{algo_name}] | N={n} | Solutions: {total_solutions} | Time: {elapsed_ms:.2f} ms", 
            fg="green"
        )

    def on_select_solution(self, event):
        """Trigger on the Selection of the ComboBox Result"""
        index = self.combo.current()
        if 0 <= index < len(self.solutions):
            self.chess_board.draw(self.solutions[index])

    def run(self):
        self.calculate_solutions() # 启动时默认计算一次
        self.root.mainloop()