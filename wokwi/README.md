# 用 Wokwi 在家做作業（不用實體 Pico W）

Wokwi 是網頁上的電路模擬器，可以在瀏覽器裡接 Pico W、LED、蜂鳴器、MPU6050，直接跑 MicroPython。

## 第一次建立專案（約 5 分鐘）

1. 打開 https://wokwi.com/projects/new/micropython-pi-pico-w （要存檔就先用 Google 帳號登入）
2. 點左邊的 **diagram.json** 分頁，全部刪掉，貼上這個資料夾的 `diagram.json`
3. 點 **main.py**，全部刪掉，貼上這個資料夾的 `main.py`
4. 在檔案分頁旁按 **▾ → New file**，新增 `mpu6050.py`，貼上 `micropython/mpu6050.py`
5. 再新增 `guardian.py`，貼上 `micropython/guardian.py`
6. 按綠色 ▶ 開始模擬：LED 閃 3 下 → 蜂鳴器叮咚 → 下方視窗一直印出三軸數值
7. 模擬執行中點一下 MPU6050，拖動 accelZ，Shell 的姿勢會從「平放」變成「立著」「翻面」
8. 按 **Save** 存檔，之後每一題只要換掉 main.py

## 哪些題目能在 Wokwi 做

| 可以 | 不適合 |
| --- | --- |
| E01–E05、E07–E09、Q01–Q05、Q07–Q10 | E06、E10、Q06（Wokwi 的晶片溫度永遠讀 0） |

注意：
- Wokwi 的蜂鳴器只有 2 支腳（正接 GP14、負接 GND），和教室的 3 腳模組不同，程式一樣寫。
- 搖晃、跌倒這類「很快的動作」在模擬器只能用拖動 accelX/Y/Z 來模擬，門檻要回教室用實機再確認。
