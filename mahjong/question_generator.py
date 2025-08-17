"""
麻雀点数計算問題の生成
"""

import random
from .scoring import MahjongScoring

class QuestionGenerator:
    def __init__(self, max_fu=110, max_han=13):
        self.scoring = MahjongScoring()
        
        # 出題パターン
        all_fu_options = [20, 25, 30, 40, 50, 60, 70, 80, 90, 100, 110]
        self.fu_options = [fu for fu in all_fu_options if fu <= max_fu]
        
        all_han_options = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
        self.han_options = [han for han in all_han_options if han <= max_han]
    
    def generate_question(self):
        """
        問題を生成する
        
        Returns:
            tuple: (問題文, 正解, 問題データ)
        """
        # ランダムに条件を生成
        is_oya = random.choice([True, False])
        fu = random.choice(self.fu_options)
        han = random.choice(self.han_options)
        is_tsumo = random.choice([True, False])
        
        # 麻雀のルール上存在しない組み合わせを除外
        # - 20符ロン（20符はピンフのみでロンは不可）
        # - 25符1翻ロン（25符は七対子のみで2翻以上）
        # - 25符1翻または2翻ツモ（25符は七対子のみで2翻以上、ツモで+1翻）
        if (fu == 20 and not is_tsumo) or (fu == 25 and han == 1) or (fu == 25 and han <= 2 and is_tsumo):
            # 再生成
            return self.generate_question()
        
        # 問題文を作成
        oya_text = "親" if is_oya else "子"
        win_type = "ツモ" if is_tsumo else "ロン"
        question_text = f"{oya_text} {fu}符{han}翻 {win_type}"
        
        # 正解を計算
        answer = self.scoring.calculate_score(is_oya, fu, han, is_tsumo)
        
        # 正解の文字列表現
        if is_tsumo:
            if is_oya:
                # 親ツモ：子が全員同額
                answer_text = f"{answer[0]}/{answer[1]}"
            else:
                # 子ツモ：子の支払い/親の支払い
                answer_text = f"{answer[0]}/{answer[1]}"
        else:
            # ロン：1つの数値
            answer_text = str(answer[0])
        
        question_data = {
            'is_oya': is_oya,
            'fu': fu,
            'han': han,
            'is_tsumo': is_tsumo,
            'answer': answer,
            'answer_text': answer_text
        }
        
        return question_text, answer_text, question_data