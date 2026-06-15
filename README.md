# N-Queen-Solver
The is a Small Python project to Solve the Calssical Problem N-Queen

## How To Run It ?

Open this Folder With VS Code then
Install the Python Extension

```power shell
pip install -r requirements.txt
```

then run the main.py file
```power shell
python main.py
```

## How to Add Yourself's Function?
### Part1:Add Yourself Function
Add your function in the NQGenerator.py
Just like this:
```python
    # You need Add a funciton Have a parameter N
    def n_queens_generator_sample(n):
        #Your Logic
        pass
```

### Part2:Set the UI Parameter to Display

Fix the file ControlPanel.py
Add algorithm name and function name in the __init__ function:
Just like this:
```python
    # Find the Code Part
    '''
    self.algo_var = tk.IntVar(value=0) # 0: 基础回溯, 1: 树剪枝
    tk.Radiobutton(frame_algo, text="Basic Backtracking", variable=self.algo_var, value=0).pack(side=tk.LEFT)
    tk.Radiobutton(frame_algo, text="Tree Cutting", variable=self.algo_var, value=1).pack(side=tk.LEFT)
    '''
    # Append your function name
    tk.Radiobutton(frame_algo, text="Your Function Name", variable=self.algo_var, value = LASTINDEX + 1).pack(side=tk.LEFT)
```

Then Add the algorithm Calls:
Just like this:
```python
    # Find Code Path
    # 计算所有解
    if self.algo_var.get() == 0:
        gen = NQG.n_queens_generator(n)
    elif self.algo_var.get() == 1:
        gen = NQG.n_queens_generator_treeCut(n)
    self.solutions = list(gen)
    # Add YourFunction Call
    elif self.algo_var.get() = LASTINDEX + 1:
        #Use NQG.fuc(n) to Add Funciton Call
        gen = NQG.n_queens_generator_sample(n)# This is YourNewFunction Name,Don't Forget to Change the Name
```
Okay,Congratuate! You Have Add YouSelf's Function.

## Preview of Program
![PreView1](./Preview/Preview1.png)
![PreView2](./Preview/Preview2.png)
By the way,If there is no valid solution or some error,you will see this:A Black Screen
![PreView3](./Preview/Preview3.png)
