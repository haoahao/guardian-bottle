# D07【if / elif / else】傾斜分級
# 題目：依傾斜角度把瓶子分成三級。
# 要求：
#   1. 0～30° 印「站好」
#   2. 30～60° 印「傾斜」
#   3. 超過 60° 印「倒下」
#   4. 把 angles 裡每個角度都判斷一次
# 執行後 Shell 應該看到（多一個、少一個空格沒關係）：
#   10 ° 站好
#   45 ° 傾斜
#   80 ° 倒下
#   30 ° 站好
#   61 ° 倒下
# 不用接任何零件，Thonny 右下角選 Local Python 3 就能跑。
# 把這個檔案複製到作業 repo（python-drills）裡作答；做完 D05、D10 各 commit、push 一次（見 drills/README.md）。

angles = [10, 45, 80, 30, 61]
for a in angles:
    # TODO：用 if / elif / else 分三級
    pass
