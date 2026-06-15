from ChessBoard import ChessBoard
from ControlPanel import ControlPanel

# ================= 程序入口 =================
if __name__ == "__main__":
    board = ChessBoard(4)
    panel = ControlPanel(board)
    panel.run()