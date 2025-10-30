"""
簡單的 LED 週期示例

功能：交替閃爍紅燈與綠燈
- 紅燈亮 2 秒（基準）
- 綠燈亮 3 秒

實作細節：使用非阻塞的 utime.ticks_ms() 與 modulo 判斷，遵守專案慣例（使用 function、中文註解）。
"""

import utime
from machine import LED, Pin


# 建立 LED 物件（依照 ePy MicroPython 約定）
led_r = LED('ledr')
led_g = LED('ledg')


# 基本時間常數（毫秒）
# 將紅燈基準時間改為 2000 ms = 2 秒
BASE_ON_R = 2000  # 紅燈基準亮 2 秒

# 速度因子：實際亮燈時間 = BASE_ON_R / speed_factor
# 按上鍵：speed_factor 乘以 2（加快，時間減半）
# 按下鍵：speed_factor 除以 2（變慢，時間倍增）
speed_factor = 1.0

# 限制速度範圍，避免太快或太慢
MIN_SPEED_FACTOR = 0.25  # 最慢（時間為 base * 4）
MAX_SPEED_FACTOR = 8.0   # 最快（時間為 base / 8）


def _led_set(led_obj, should_on):
    """將 LED 物件設定為開或關"""
    if should_on:
        led_obj.on()
    else:
        led_obj.off()


def init_buttons():
    """初始化上下鍵（上=P24， 下=P8），使用內部上拉，按下時為 Low"""
    btn_up = Pin(Pin.epy.P24, Pin.IN, Pin.PULL_UP)
    btn_down = Pin(Pin.epy.P8, Pin.IN, Pin.PULL_UP)
    return btn_up, btn_down


def read_button_pressed(btn):
    """回傳是否按下（active low）"""
    return btn.value() == 0


def clamp_speed(f):
    """限制 speed_factor 範圍"""
    if f < MIN_SPEED_FACTOR:
        return MIN_SPEED_FACTOR
    if f > MAX_SPEED_FACTOR:
        return MAX_SPEED_FACTOR
    return f


def main():
    """主程式：僅控制紅燈，使用按鍵調整速度（非阻塞、Polling）"""
    global speed_factor

    btn_up, btn_down = init_buttons()

    start = utime.ticks_ms()

    while True:
        # 計算實際紅燈亮燈時間
        on_r = int(BASE_ON_R / speed_factor)

        now = utime.ticks_ms()
        elapsed = now - start

        # 以單一週期：紅燈亮 on_r，接著滅 on_r（或保持滅直到下一次）
        phase = elapsed % (on_r * 2)
        r_on = phase < on_r

        # 只控制紅燈（綠燈保持關閉）
        _led_set(led_r, r_on)
        _led_set(led_g, False)

        # 讀按鍵：如果按下則調整 speed_factor，並加防彈跳延遲
        if read_button_pressed(btn_up):
            # 加快 2 倍（時間變為原先的一半）
            speed_factor = clamp_speed(speed_factor * 2.0)
            print("speed_factor={}".format(speed_factor))
            utime.sleep_ms(200)  # 防彈跳

        if read_button_pressed(btn_down):
            # 變慢 1/2（時間變為原先的兩倍）
            speed_factor = clamp_speed(speed_factor / 2.0)
            print("speed_factor={}".format(speed_factor))
            utime.sleep_ms(200)  # 防彈跳

        utime.sleep_ms(50)


if __name__ == '__main__':
    main()
