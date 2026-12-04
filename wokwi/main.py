# Wokwi 測試程式：一次檢查 LED、蜂鳴器、MPU6050 三個零件在模擬器裡能不能動
# 需要同一個專案裡另外新增兩個檔案：mpu6050.py、guardian.py（內容從 repo 的 micropython/ 複製）
from machine import Pin, PWM, I2C
import time
from mpu6050 import MPU6050
from guardian import magnitude

print("① LED 閃 3 下")
led = Pin(15, Pin.OUT)
for i in range(3):
    led.on(); time.sleep(0.3)
    led.off(); time.sleep(0.3)

print("② 蜂鳴器 叮咚")
bz = PWM(Pin(14))
for f in (659, 523):
    bz.freq(f); bz.duty_u16(20000); time.sleep(0.4)
bz.duty_u16(0)

print("③ MPU6050：點一下模擬器裡的 MPU6050，拉動 accelZ，看姿勢有沒有變")
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
print("I2C 掃描：", [hex(a) for a in i2c.scan()])   # 應該看到 ['0x68']
mpu = MPU6050(i2c, g_range=8)
while True:
    ax, ay, az = mpu.accel()
    if az > 0.8:
        pose = "平放"
    elif az < -0.8:
        pose = "翻面"
    else:
        pose = "立著"
    print("X %+.2f Y %+.2f Z %+.2f |a| %.2f → %s" % (ax, ay, az, magnitude((ax, ay, az)), pose))
    time.sleep(0.5)
