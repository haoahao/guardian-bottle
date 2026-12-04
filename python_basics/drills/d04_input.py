# D04【input、型別轉換】設定撞擊門檻
# 題目：讓使用者從鍵盤輸入門檻，程式回答設定結果。
# 要求：
#   1. 用 input 讀入門檻
#   2. 用 float() 把文字變成數字
#   3. 印出門檻，以及門檻的兩倍
# 執行後 Shell 應該看到（多一個、少一個空格沒關係）：
#   請輸入撞擊門檻（g）：2.5
#   門檻設為 2.5 g，兩倍是 5.0 g
# 不用接任何零件，Thonny 右下角選 Local Python 3 就能跑。
# 把這個檔案複製到作業 repo（python-drills）裡作答；做完 D05、D10 各 commit、push 一次（見 drills/README.md）。

text = input("請輸入撞擊門檻（g）：")
# TODO：把 text 轉成數字 th，再印出結果
# 想一想：直接用 text * 2 會發生什麼事？
