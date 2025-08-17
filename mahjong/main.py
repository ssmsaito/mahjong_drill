#!/usr/bin/env python3
"""
麻雀点数計算ドリルアプリケーション
"""

import signal
import sys
import argparse
from .question_generator import QuestionGenerator
from .input_validator import InputValidator

class MahjongDrill:
    def __init__(self, max_fu=110, max_han=13):
        self.question_generator = QuestionGenerator(max_fu=max_fu, max_han=max_han)
        self.input_validator = InputValidator()
        self.max_fu = max_fu
        self.max_han = max_han
        self.setup_signal_handler()
    
    def setup_signal_handler(self):
        """Ctrl+Cでの終了処理を設定"""
        signal.signal(signal.SIGINT, self.signal_handler)
    
    def signal_handler(self, sig, frame):
        """シグナルハンドラ"""
        print("\nアプリケーションを終了します。")
        sys.exit(0)
    
    def run(self):
        """メインループ"""
        mode_texts = []
        if self.max_fu < 110:
            mode_texts.append(f"{self.max_fu}符まで")
        if self.max_han < 13:
            mode_texts.append(f"{self.max_han}翻まで")
        
        mode_text = f"（{', '.join(mode_texts)}）" if mode_texts else ""
        print(f"麻雀点数計算ドリルを開始します{mode_text}。Ctrl+Cで終了します。\n")
        
        question_number = 1
        
        while True:
            try:
                # 問題を生成
                question_text, correct_answer_text, question_data = self.question_generator.generate_question()
                
                print(f"問題{question_number}: {question_text}")
                
                while True:
                    # ユーザー入力を受け取る
                    try:
                        user_input = input("回答: ").strip()
                    except EOFError:
                        # Ctrl+Dが押された場合
                        print("\nアプリケーションを終了します。")
                        sys.exit(0)
                    
                    # 入力を検証
                    is_valid, user_values = self.input_validator.validate_input(
                        user_input, question_data['is_tsumo']
                    )
                    
                    if not is_valid:
                        # 無効な入力
                        if question_data['is_tsumo']:
                            print("無効な入力です。ツモの場合はXXXX/XXXX形式で入力してください。")
                        else:
                            print("無効な入力です。ロンの場合はXXXX形式で入力してください。")
                        continue
                    
                    # 正解チェック
                    is_correct = self.input_validator.check_answer(user_values, question_data['answer'])
                    
                    # 満貫以上の場合は役名を表示
                    yaku_name = self.question_generator.scoring.get_yaku_name(question_data['han'])
                    
                    if is_correct:
                        if yaku_name:
                            print(f"正解（{yaku_name}）")
                        else:
                            print("正解")
                    else:
                        yaku_text = f"（{yaku_name}）" if yaku_name else ""
                        print(f"不正解。正解は: {correct_answer_text}{yaku_text}")
                    
                    print()  # 改行
                    break
                
                question_number += 1
                
            except KeyboardInterrupt:
                # Ctrl+Cが押された場合（signal_handlerでも処理するが念のため）
                print("\nアプリケーションを終了します。")
                sys.exit(0)
            except Exception as e:
                print(f"エラーが発生しました: {e}")
                continue

def main():
    """エントリーポイント"""
    parser = argparse.ArgumentParser(description='麻雀点数計算ドリル')
    parser.add_argument('--max-fu', type=int, default=110, metavar='N',
                       help='符の上限（デフォルト: 110）')
    parser.add_argument('--max-han', type=int, default=13, metavar='N',
                       help='翻の上限（デフォルト: 13）')
    args = parser.parse_args()
    
    # 入力値の検証
    if args.max_fu < 20 or args.max_fu > 110:
        print("エラー: --max-fuは20から110の間で指定してください")
        sys.exit(1)
    if args.max_han < 1 or args.max_han > 13:
        print("エラー: --max-hanは1から13の間で指定してください")
        sys.exit(1)
    
    drill = MahjongDrill(max_fu=args.max_fu, max_han=args.max_han)
    drill.run()

if __name__ == "__main__":
    main()