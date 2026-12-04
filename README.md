# 守護瓶任務｜樹莓派 AIoT 實作

臺北市立西松高中 115 學年度週六微課程。用 Raspberry Pi Pico W 加上 MPU6050 加速度感測器，做一個「瓶子跌倒會警報」的守護瓶：第一週人寫規則，第二週錄資料訓練 AI，第三週規則和 AI 比賽。

這個 repo 是公開的，不用登入、不用加入協作者，就能瀏覽和下載。

## 三週進度

| 日期 | 主題 | 會用到的資料夾 |
| --- | --- | --- |
| 11/21 | 人寫規則：Python 基礎、GitHub、接線、看感測器數字 | `python_basics/`、`micropython/` |
| 12/5 | 讓 AI 學：隨堂練習、裝進感測器艙、錄資料、Edge Impulse 訓練 | `python_basics/drills/`、`python_practice/`、`micropython/collect.py` |
| 12/12 | 規則 vs AI：接上 OLED、燒錄 AI 韌體、比較漏報和誤報 | `micropython/`、`groups/` |

## 上課同學：第一次使用

### 1. 把教材下載到電腦（每台電腦只要做一次）

1. 打開 GitHub Desktop → **File → Clone repository**
2. 切到 **URL** 分頁，貼上 `https://github.com/haoahao/guardian-bottle`
3. Local path 用預設的 `C:\Users\user\Documents\GitHub\guardian-bottle`，按 **Clone**
4. 看到 `groups`、`micropython`、`python_basics`、`python_practice`、`wokwi` 五個資料夾就成功了

**以後每次上課前更新：** GitHub Desktop 左上角選 **guardian-bottle** → 按 **Fetch origin** → 出現 **Pull origin** 就按下去。

**沒有 GitHub Desktop 或 Clone 失敗：** 按本頁綠色的 **Code → Download ZIP**，解壓縮後一樣是最新版。

### 2. 交 Python 隨堂練習（D01～D10）

作業寫在**自己的 `python-drills` 作業 repo**，不要直接改這個 repo 裡的檔案。

1. 還沒有 `python-drills` 的同學：GitHub Desktop → **File → New repository**，名稱 `python-drills` → **Publish repository**，記得**取消勾選 Keep this code private**
2. 從 `guardian-bottle\python_basics\drills` 把題目檔複製到 `python-drills` 資料夾
3. 用 Thonny 打開 **`python-drills` 裡的檔案**，把 `# TODO` 寫完，按 F5 對照結果，Ctrl+S 存檔
4. GitHub Desktop：Summary 寫「完成 D01-D05」→ **Commit to main** → **Push origin**
5. **Repository → View on GitHub**，複製網址交到 Google Classroom

完整步驟見 [python_basics/drills/README.md](python_basics/drills/README.md)。

> 只按 Commit 沒按 Push，GitHub 網頁上看不到，老師也看不到。

## 檔案在哪裡

| 資料夾／檔案 | 內容 | 哪一週用 |
| --- | --- | --- |
| `python_basics/` | 5 個 Python 小程式：print、迴圈、LED、蜂鳴器、if、讀感測器 | 第一週 |
| `python_basics/drills/` | 隨堂練習 D01～D10（複製到自己的 `python-drills` 作答） | 第一、二週 |
| `python_practice/` | 範例 E01～E10、課堂測驗 Q01～Q10 | 第二週起 |
| `wokwi/` | 在家用 Wokwi 模擬器做練習的範本 | 回家作業 |
| `micropython/main.py` | 守護瓶主程式：`STEP = 1` 看數字、`STEP = 2` 規則判斷 | 第一週起 |
| `micropython/guardian.py` | 共用工具：總加速度、傾斜角、站立校準 | 第一週起 |
| `micropython/mpu6050.py`、`ssd1306.py` | 感測器和 OLED 的驅動程式 | 第一週起 |
| `micropython/collect.py` | 錄資料用（存成 CSV） | 第二週 |
| `groups/g1`～`g9` | 各組的成果資料夾 | 每一週 |
| `thresholds.md` | 各組定出的門檻紀錄 | 每一週 |

## 怎麼存進 Pico W

1. Pico W 用 USB 接電腦，打開 Thonny，右下角選 **MicroPython (Raspberry Pi Pico)**。
2. 打開 `micropython/` 裡的每一個 `.py` 檔，按 **檔案 → 另存新檔 → Raspberry Pi Pico**，檔名不要改。
3. 5 個檔都存好後，在板子上打開 `main.py` 按 F5 執行。

`python_basics/` 的前 4 個程式不用存進板子，在 Thonny 打開直接按 F5 就能跑。

## 接線

| 元件 | 接到 Pico W |
| --- | --- |
| MPU6050 | VCC→3V3、GND→GND、SDA→GP4、SCL→GP5（用 40 cm 公對母杜邦線） |
| OLED（0.96 吋 Keyes 紅色板，第三週才接） | SCL→GP5、SDA→GP4、VCC→3V3、GND→GND（板上腳位由左到右 SCL、SDA、VCC、GND；和 MPU6050 共用 I2C；排針已焊好，位址 0x3C） |
| LED | GP15 → 220Ω → LED 長腳，短腳→GND |
| 無源蜂鳴器模組（Keyes，3 支腳） | S→GP14、VCC→3V3、GND→GND（VCC 一定要接，板上電晶體靠它推喇叭） |

還沒接 OLED 時，I2C 掃描看到 `0x68`（MPU6050）就成功；第三週接上 OLED 後會看到 `0x3c` 和 `0x68`。沒接 OLED 時 `main.py` 照常執行，數字只顯示在 Shell。

### 3D 接線圖與傾倒模擬

- [`docs/wiring.html`](docs/wiring.html)：3D 接線圖，可以旋轉、只看某一組線，下面有接線對照表。
- [`docs/simulation.html`](docs/simulation.html)：瓶子和感測器艙組裝圖，可以模擬「推倒、用力放下、差點倒、拿著走、慢慢放倒」，看規則會不會叫。

在 GitHub 上點開只會看到程式碼。Clone 下來後，在 `docs` 資料夾裡對檔案按兩下，用瀏覽器打開（要有網路）。也可以直接開線上版：
[接線圖](https://raw.githack.com/haoahao/guardian-bottle/main/docs/wiring.html)、[傾倒模擬](https://raw.githack.com/haoahao/guardian-bottle/main/docs/simulation.html)。

## 什麼是 commit

每一次修改檔案並按下「Commit」，GitHub 就會留下一筆紀錄：誰、什麼時候、改了哪幾行。點檔案右上角的時鐘圖示可以看到所有歷史，就像遊戲的存檔點，隨時可以回頭比較。
