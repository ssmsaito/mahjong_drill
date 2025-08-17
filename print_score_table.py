#!/usr/bin/env python3
"""
麻雀点数表のCSV出力
"""

import csv
import argparse
from mahjong.scoring import MahjongScoring

def create_csv_table(filename="mahjong_score_table.csv"):
    """点数表をCSVファイルに出力する"""
    scoring = MahjongScoring()
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # 子のロン
        writer.writerow(["# 子のロン"])
        header = ["符\\翻"] + [f"{han}翻" for han in range(1, 5)] + ["満貫", "跳満", "倍満", "三倍満", "役満"]
        writer.writerow(header)
        
        fu_list = [20, 25, 30, 40, 50, 60, 70, 80, 90, 100, 110]
        
        for fu in fu_list:
            row = [f"{fu}符"]
            for han in range(1, 14):
                # 存在しない組み合わせをチェック
                if (fu == 20) or (fu == 25 and han == 1):  # 20符ロンは存在しない
                    if han <= 4:
                        row.append("-")
                    elif han == 5:
                        row.append("8000")
                    elif han in [6, 7]:
                        if han == 6:
                            row.append("12000")
                    elif han in [8, 9, 10]:
                        if han == 8:
                            row.append("16000")
                    elif han in [11, 12]:
                        if han == 11:
                            row.append("24000")
                    elif han == 13:
                        row.append("32000")
                        break
                else:
                    try:
                        result = scoring.calculate_score(False, fu, han, False)  # 子のロン
                        if han <= 4:
                            row.append(str(result[0]))
                        elif han == 5:
                            row.append("8000")
                        elif han in [6, 7]:
                            if han == 6:
                                row.append("12000")
                        elif han in [8, 9, 10]:
                            if han == 8:
                                row.append("16000")
                        elif han in [11, 12]:
                            if han == 11:
                                row.append("24000")
                        elif han == 13:
                            row.append("32000")
                            break
                    except:
                        row.append("-")
            writer.writerow(row)
        
        writer.writerow([])  # 空行
        
        # 親のロン
        writer.writerow(["# 親のロン"])
        header = ["符\\翻"] + [f"{han}翻" for han in range(1, 5)] + ["満貫", "跳満", "倍満", "三倍満", "役満"]
        writer.writerow(header)
        
        for fu in fu_list:
            row = [f"{fu}符"]
            for han in range(1, 14):
                # 存在しない組み合わせをチェック
                if (fu == 20) or (fu == 25 and han == 1):
                    if han <= 4:
                        row.append("-")
                    elif han == 5:
                        row.append("12000")
                    elif han in [6, 7]:
                        if han == 6:
                            row.append("18000")
                    elif han in [8, 9, 10]:
                        if han == 8:
                            row.append("24000")
                    elif han in [11, 12]:
                        if han == 11:
                            row.append("36000")
                    elif han == 13:
                        row.append("48000")
                        break
                else:
                    try:
                        result = scoring.calculate_score(True, fu, han, False)  # 親のロン
                        if han <= 4:
                            row.append(str(result[0]))
                        elif han == 5:
                            row.append("12000")
                        elif han in [6, 7]:
                            if han == 6:
                                row.append("18000")
                        elif han in [8, 9, 10]:
                            if han == 8:
                                row.append("24000")
                        elif han in [11, 12]:
                            if han == 11:
                                row.append("36000")
                        elif han == 13:
                            row.append("48000")
                            break
                    except:
                        row.append("-")
            writer.writerow(row)
        
        writer.writerow([])  # 空行
        
        # 子のツモ
        writer.writerow(["# 子のツモ（子の支払い/親の支払い）"])
        header = ["符\\翻"] + [f"{han}翻" for han in range(1, 5)] + ["満貫", "跳満", "倍満", "三倍満", "役満"]
        writer.writerow(header)
        
        for fu in fu_list:
            row = [f"{fu}符"]
            for han in range(1, 14):
                # 存在しない組み合わせをチェック
                if (fu == 20 and han == 1) or (fu == 25 and han <= 2):  # 20符1翻ツモと25符1-2翻ツモは存在しない
                    if han <= 4:
                        row.append("-")
                    elif han == 5:
                        row.append("2000/4000")
                    elif han in [6, 7]:
                        if han == 6:
                            row.append("3000/6000")
                    elif han in [8, 9, 10]:
                        if han == 8:
                            row.append("4000/8000")
                    elif han in [11, 12]:
                        if han == 11:
                            row.append("6000/12000")
                    elif han == 13:
                        row.append("8000/16000")
                        break
                else:
                    try:
                        result = scoring.calculate_score(False, fu, han, True)  # 子のツモ
                        if han <= 4:
                            row.append(f"{result[0]}/{result[1]}")
                        elif han == 5:
                            row.append("2000/4000")
                        elif han in [6, 7]:
                            if han == 6:
                                row.append("3000/6000")
                        elif han in [8, 9, 10]:
                            if han == 8:
                                row.append("4000/8000")
                        elif han in [11, 12]:
                            if han == 11:
                                row.append("6000/12000")
                        elif han == 13:
                            row.append("8000/16000")
                            break
                    except:
                        row.append("-")
            writer.writerow(row)
        
        writer.writerow([])  # 空行
        
        # 親のツモ
        writer.writerow(["# 親のツモ（子全員の支払い）"])
        header = ["符\\翻"] + [f"{han}翻" for han in range(1, 5)] + ["満貫", "跳満", "倍満", "三倍満", "役満"]
        writer.writerow(header)
        
        for fu in fu_list:
            row = [f"{fu}符"]
            for han in range(1, 14):
                # 存在しない組み合わせをチェック
                if (fu == 20 and han == 1) or (fu == 25 and han <= 2):  # 20符1翻ツモと25符1-2翻ツモは存在しない
                    if han <= 4:
                        row.append("-")
                    elif han == 5:
                        row.append("4000")
                    elif han in [6, 7]:
                        if han == 6:
                            row.append("6000")
                    elif han in [8, 9, 10]:
                        if han == 8:
                            row.append("8000")
                    elif han in [11, 12]:
                        if han == 11:
                            row.append("12000")
                    elif han == 13:
                        row.append("16000")
                        break
                else:
                    try:
                        result = scoring.calculate_score(True, fu, han, True)  # 親のツモ
                        if han <= 4:
                            row.append(str(result[0]))
                        elif han == 5:
                            row.append("4000")
                        elif han in [6, 7]:
                            if han == 6:
                                row.append("6000")
                        elif han in [8, 9, 10]:
                            if han == 8:
                                row.append("8000")
                        elif han in [11, 12]:
                            if han == 11:
                                row.append("12000")
                        elif han == 13:
                            row.append("16000")
                            break
                    except:
                        row.append("-")
            writer.writerow(row)
    
    print(f"点数表をCSVファイル '{filename}' に出力しました。")

def main():
    parser = argparse.ArgumentParser(description='麻雀点数表をCSVファイルに出力')
    parser.add_argument('-o', '--output', default='mahjong_score_table.csv',
                       help='出力ファイル名 (デフォルト: mahjong_score_table.csv)')
    args = parser.parse_args()
    
    create_csv_table(args.output)

if __name__ == "__main__":
    main()