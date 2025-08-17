"""
入力値の検証とフォーマット
"""

import re

class InputValidator:
    def __init__(self):
        # ツモの入力パターン: XXXX/XXXX
        self.tsumo_pattern = re.compile(r'^(\d+)/(\d+)$')
        # ロンの入力パターン: XXXX
        self.ron_pattern = re.compile(r'^(\d+)$')
    
    def validate_input(self, user_input, is_tsumo):
        """
        ユーザー入力を検証する
        
        Args:
            user_input (str): ユーザーの入力
            is_tsumo (bool): ツモかどうか
            
        Returns:
            tuple: (is_valid, parsed_values)
                is_valid: 入力が有効かどうか
                parsed_values: ツモの場合は (値1, 値2)、ロンの場合は (値,)
        """
        user_input = user_input.strip()
        
        # 空文字列（改行のみの入力）の場合は有効だが不正解の値を返す
        if not user_input:
            if is_tsumo:
                return True, (0, 0)  # 確実に不正解になる値
            else:
                return True, (0,)    # 確実に不正解になる値
        
        if is_tsumo:
            # ツモの場合：XXXX/XXXX形式
            match = self.tsumo_pattern.match(user_input)
            if match:
                val1 = int(match.group(1))
                val2 = int(match.group(2))
                return True, (val1, val2)
            else:
                return False, None
        else:
            # ロンの場合：XXXX形式
            match = self.ron_pattern.match(user_input)
            if match:
                val = int(match.group(1))
                return True, (val,)
            else:
                return False, None
    
    def check_answer(self, user_values, correct_answer):
        """
        ユーザーの回答が正しいかチェックする
        
        Args:
            user_values: ユーザーの入力値（タプル）
            correct_answer: 正解（タプル）
            
        Returns:
            bool: 正解かどうか
        """
        return user_values == correct_answer