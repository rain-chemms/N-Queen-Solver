import sys
import pygame

# ================= Pygame 棋盘绘制模块 =================
class ChessBoard:
    def __init__(self, n, queen_img_path="queen.png"):
        self.n = n
        self.cell_size = 80
        self.width = n * self.cell_size
        self.height = n * self.cell_size
        pygame.font.init() 
        self.font = pygame.font.Font(None, 36) #加载默认字体
        
        pygame.init()
        # 注意：这里只创建绘图区域，标题栏由外部tk控制
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Result ChessBoard")
        
        self.light_color = (240, 217, 181)
        self.dark_color = (181, 136, 99)
        
        try:
            self.queen_img = pygame.image.load(queen_img_path)
            self.queen_img = pygame.transform.scale(self.queen_img, (self.cell_size - 10, self.cell_size - 10))
        except FileNotFoundError:
            print("Error: Not Found 'queen.png'")
            pygame.quit()
            sys.exit()

    def draw(self, board_state):
        if board_state is None: return
        
        has_result = False # 增加一个标志位，用于判断是否有结果
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()

        for row in range(self.n):
            for col in range(self.n):
                color = self.light_color if (row + col) % 2 == 0 else self.dark_color
                rect = pygame.Rect(col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)
                
                if board_state[row] == col:
                    img_rect = self.queen_img.get_rect(center=rect.center)
                    self.screen.blit(self.queen_img, img_rect)
                    has_result = True # 只要画出了皇后，就说明有结果
        
        #无结果显示
        if not has_result:
            # 1. 渲染文字 (True 表示开启抗锯齿使边缘平滑，白色文字)
            text_surface = self.font.render("No Result", True, (255, 0, 0)) 
            # 2. 获取文字的矩形区域，并将其居中到屏幕中央
            text_rect = text_surface.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() // 2))
            # 3. 将文字绘制到屏幕上
            self.screen.blit(text_surface, text_rect)    
        
        pygame.display.flip()