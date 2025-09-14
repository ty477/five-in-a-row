# 简单AI算法实现

import sys
import os
import random
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.constants import *
from game.rules import GameRules

class SimpleAI:
    """简单AI算法类"""
    
    def __init__(self, difficulty=AI_MEDIUM):
        self.difficulty = difficulty
        
    def get_best_move(self, board, player):
        """获取最佳落子位置"""
        opponent = WHITE if player == BLACK else BLACK
        
        # 1. 检查是否能够获胜
        winning_moves = GameRules.get_winning_moves(board, player)
        if winning_moves:
            return random.choice(winning_moves)
            
        # 2. 检查是否需要阻止对手获胜
        opponent_winning_moves = GameRules.get_winning_moves(board, opponent)
        if opponent_winning_moves:
            return random.choice(opponent_winning_moves)
            
        # 3. 根据难度选择策略
        if self.difficulty == AI_EASY:
            return self._get_random_move(board)
        elif self.difficulty == AI_MEDIUM:
            return self._get_strategic_move(board, player)
        else:  # AI_HARD
            return self._get_advanced_move(board, player)
    
    def _get_random_move(self, board):
        """随机落子（简单难度）"""
        empty_cells = board.get_empty_cells()
        if empty_cells:
            return random.choice(empty_cells)
        return None
    
    def _get_strategic_move(self, board, player):
        """策略性落子（中等难度）"""
        best_score = -1
        best_moves = []
        
        # 优先考虑棋盘中心区域
        center = board.size // 2
        search_range = min(7, board.size // 2)  # 搜索范围
        
        for row in range(max(0, center - search_range), 
                        min(board.size, center + search_range + 1)):
            for col in range(max(0, center - search_range), 
                            min(board.size, center + search_range + 1)):
                if board.is_valid_move(row, col):
                    score = self._evaluate_move(board, row, col, player)
                    
                    if score > best_score:
                        best_score = score
                        best_moves = [(row, col)]
                    elif score == best_score:
                        best_moves.append((row, col))
        
        if best_moves:
            return random.choice(best_moves)
        
        # 如果中心区域没有好位置，随机选择
        return self._get_random_move(board)
    
    def _get_advanced_move(self, board, player):
        """高级落子策略（困难难度）"""
        # 使用更深入的搜索和评估
        best_score = -float('inf')
        best_moves = []
        
        # 获取所有可能的落子位置
        candidates = self._get_candidate_moves(board)
        
        for row, col in candidates:
            score = self._minimax(board, row, col, player, depth=2, is_maximizing=True)
            
            if score > best_score:
                best_score = score
                best_moves = [(row, col)]
            elif score == best_score:
                best_moves.append((row, col))
        
        if best_moves:
            return random.choice(best_moves)
        
        return self._get_strategic_move(board, player)
    
    def _evaluate_move(self, board, row, col, player):
        """评估单步落子的价值"""
        opponent = WHITE if player == BLACK else BLACK
        
        # 评估自己的得分
        my_score = GameRules.evaluate_position(board, row, col, player)
        
        # 评估阻止对手的得分
        opponent_score = GameRules.evaluate_position(board, row, col, opponent)
        
        # 位置价值（越靠近中心越好）
        center = board.size // 2
        distance_to_center = abs(row - center) + abs(col - center)
        position_score = max(0, 10 - distance_to_center)
        
        # 综合评分
        total_score = my_score + opponent_score * 0.8 + position_score
        
        return total_score
    
    def _minimax(self, board, row, col, player, depth, is_maximizing):
        """简化的Minimax算法"""
        if depth == 0:
            return self._evaluate_move(board, row, col, player)
        
        # 临时落子
        board.make_move(row, col, player)
        
        # 检查游戏是否结束
        if GameRules.check_winner(board, row, col, player):
            board.undo_move()
            return 100000 if is_maximizing else -100000
        
        opponent = WHITE if player == BLACK else BLACK
        candidates = self._get_candidate_moves(board, limit=5)  # 限制搜索范围
        
        if is_maximizing:
            max_score = -float('inf')
            for r, c in candidates:
                score = self._minimax(board, r, c, opponent, depth - 1, False)
                max_score = max(max_score, score)
            board.undo_move()
            return max_score
        else:
            min_score = float('inf')
            for r, c in candidates:
                score = self._minimax(board, r, c, opponent, depth - 1, True)
                min_score = min(min_score, score)
            board.undo_move()
            return min_score
    
    def _get_candidate_moves(self, board, limit=10):
        """获取候选落子位置"""
        candidates = []
        
        # 获取已有棋子周围的空位
        for row in range(board.size):
            for col in range(board.size):
                if board.get_cell(row, col) != EMPTY:
                    # 检查周围8个方向
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            if dr == 0 and dc == 0:
                                continue
                            nr, nc = row + dr, col + dc
                            if (0 <= nr < board.size and 0 <= nc < board.size and
                                board.is_valid_move(nr, nc) and (nr, nc) not in candidates):
                                candidates.append((nr, nc))
        
        # 如果没有候选位置（空棋盘），选择中心位置
        if not candidates:
            center = board.size // 2
            candidates.append((center, center))
        
        # 限制候选数量以提高性能
        if len(candidates) > limit:
            # 按照到中心的距离排序，优先选择中心附近的位置
            center = board.size // 2
            candidates.sort(key=lambda pos: abs(pos[0] - center) + abs(pos[1] - center))
            candidates = candidates[:limit]
        
        return candidates