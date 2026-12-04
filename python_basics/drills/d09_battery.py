# D09【while 迴圈】電池還能撐多久？
# 題目：守護瓶的電池剩 100%，每小時用掉 7%。電量低於 20% 就要提醒充電。
# 要求：
#   1. 用 while 一直扣電量，直到低於 20%
#   2. 每小時印出剩餘電量
#   3. 最後印出撐了幾小時
# 執行後 Shell 應該看到（多一個、少一個空格沒關係）：
#   第 1 小時：93 %
#   …（中間省略）
#   第 12 小時：16 %
#   撐了 12 小時就要充電
# 不用接任何零件，Thonny 右下角選 Local Python 3 就能跑。
# 把這個檔案複製到作業 repo（python-drills）裡作答；做完 D05、D10 各 commit、push 一次（見 drills/README.md）。

battery = 100
hours = 0
# TODO：while battery >= 20: ...
