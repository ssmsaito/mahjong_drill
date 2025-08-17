"""
麻雀の点数計算ロジック
"""

class MahjongScoring:
    def __init__(self):
        # 満貫以上の基本点
        self.mangan_points = {
            5: 2000,   # 満貫
            6: 3000,   # 跳満
            7: 3000,   # 跳満
            8: 4000,   # 倍満
            9: 4000,   # 倍満
            10: 4000,  # 倍満
            11: 6000,  # 三倍満
            12: 6000,  # 三倍満
            13: 8000,  # 役満
        }
    
    def calculate_score(self, is_oya, fu, han, is_tsumo):
        """
        点数を計算する
        
        Args:
            is_oya (bool): 親かどうか
            fu (int): 符数
            han (int): 翻数
            is_tsumo (bool): ツモかどうか
            
        Returns:
            tuple: ツモの場合は (子の支払い, 親の支払い)、ロンの場合は (支払い額,)
        """
        # 基本点を計算
        if han >= 13:
            # 役満以上
            base_point = 8000
        elif han >= 5:
            # 満貫以上
            base_point = self.mangan_points[han]
        else:
            # 通常の計算: 符 × 2^(翻+2)
            base_point = fu * (2 ** (han + 2))
            # 満貫との比較（2000点以上は満貫）
            if base_point >= 2000:
                base_point = 2000
        
        if is_tsumo:
            if is_oya:
                # 親のツモ：子全員が基本点×2を支払い
                ko_payment = self._round_up(base_point * 2)
                return (ko_payment, ko_payment)
            else:
                # 子のツモ：子が基本点×1、親が基本点×2を支払い
                ko_payment = self._round_up(base_point)
                oya_payment = self._round_up(base_point * 2)
                return (ko_payment, oya_payment)
        else:
            if is_oya:
                # 親のロン：基本点×6
                payment = self._round_up(base_point * 6)
                return (payment,)
            else:
                # 子のロン：基本点×4
                payment = self._round_up(base_point * 4)
                return (payment,)
    
    def _round_up(self, points):
        """100点単位で切り上げ"""
        return ((points + 99) // 100) * 100
    
    def get_yaku_name(self, han):
        """翻数から役の名前を取得"""
        if han >= 13:
            return "役満"
        elif han >= 11:
            return "三倍満"
        elif han >= 8:
            return "倍満"
        elif han >= 6:
            return "跳満"
        elif han == 5:
            return "満貫"
        else:
            return None