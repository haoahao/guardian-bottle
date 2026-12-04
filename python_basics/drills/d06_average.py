# D06【for 迴圈、累加】自己算平均
# 題目：不准用 sum()，用 for 迴圈一筆一筆加起來，算出平均。
# 要求：
#   1. total 從 0 開始
#   2. for 走過每一筆，加進 total
#   3. 平均 = total ÷ 筆數，取兩位小數
# 執行後 Shell 應該看到（多一個、少一個空格沒關係）：
#   總和 11.6
#   平均 1.29
# 不用接任何零件，Thonny 右下角選 Local Python 3 就能跑。
# 把這個檔案複製到作業 repo（python-drills）裡作答；做完 D05、D10 各 commit、push 一次（見 drills/README.md）。

readings = [1.0, 1.0, 0.9, 0.4, 0.3, 3.8, 2.1, 1.1, 1.0]
total = 0
# TODO：for 迴圈累加，再算平均
