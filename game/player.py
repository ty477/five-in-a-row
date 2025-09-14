# 五子棋玩家类

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.constants import *

class Player:
    """玩家基类"""
    
    def __init__(self, color, name="Player"):
        """初始化玩家"""
        self.color = color  # BLACK 或 WHITE
        self.name = name
        self.is_human = True
        
    def get_move(self, board):
        """获取玩家的落子位置（由子类实现）"""
        raise NotImplementedError("子类必须实现get_move方法")
        
    def __str__(self):
        color_str = "黑棋" if self.color == BLACK else "白棋"
        return f"{self.name}({color_str})"

class HumanPlayer(Player):
    """人类玩家类"""
    
    def __init__(self, color, name="人类玩家"):
        super().__init__(color, name)
        self.is_human = True
        self.pending_move = None  # 等待GUI输入的落子位置
        
    def set_move(self, row, col):
        """设置玩家的落子位置（由GUI调用）"""
        self.pending_move = (row, col)
        
    def get_move(self, board):
        """获取玩家的落子位置"""
        # 人类玩家的落子由GUI界面处理
        # 这里只是返回已设置的落子位置
        if self.pending_move:
            move = self.pending_move
            self.pending_move = None
            return move
        return None
        
    def has_pending_move(self):
        """检查是否有待处理的落子"""
        return self.pending_move is not None

class AIPlayer(Player):
    """AI玩家类"""
    
    def __init__(self, color, difficulty=AI_MEDIUM, name="AI玩家"):
        super().__init__(color, name)
        self.is_human = False
        self.difficulty = difficulty
        
    def get_move(self, board):
        """获取AI的落子位置"""
        from ai.simple_ai import SimpleAI
        ai = SimpleAI(self.difficulty)
        return ai.get_best_move(board, self.color)
        
    def set_difficulty(self, difficulty):
        """设置AI难度"""
        self.difficulty = difficulty