## 目的
本檔為針對本儲存庫（ePy_Basic）提供給 AI 編碼/自動化代理的快速上手說明，重點列出專案的實作慣例、MicroPython / ePy 的限制、重要檔案位置與可參考範例。

## 快速背景（Big picture）
- 本專案為 ePy MicroPython 的教學/範例集合，驅動與實作分散在根目錄與 `lib/`，硬體相關詳見 `MicroPython_API/`。
- 主要用途：將 Python 範例部署到實體 ePy 板上執行（不使用模擬器或複雜 build 流程）。

## 重要檔案與目錄
- `AGENTS.md`：專案的運作與 ePy 限制（首要參考）。
- `led_demo.py`：非阻塞輪詢（utime.ticks_ms）與 LED 控制的範例，強烈推薦作為時間判斷模式的範本。
- `MicroPython_API/`：硬體 API 與 I2C/UART/Timer 等特殊說明，修改硬體程式前必讀。
- `lib/`：擴充驅動（例如 `ssd1306.py`, `htu21d.py`, `mesh_device.py`），已在 sys.path 中可直接 import。
- `backup/`：歷史示例，可當作功能範例參考。

## 專案特有限制與慣例（務必遵守）
- 不使用 f-string；要用 `string.format()`。
- 沒有標準 `time`/`threading`/`json`/`re`：請使用 `utime`/`_thread`/`ujson`/`ure` 等 MicroPython 版本（見 `AGENTS.md`）。
- 程式風格：以 function 為主，不使用 class、decorator、generator、async/await、lambda。
- 不用中斷，採 Polling（以 `utime.ticks_ms()` 做時間判斷）。請參考 `led_demo.py` 的 modulo 時間判斷範式。
- UART 一律以 bytes 處理讀寫（不要以 str 處理）；BLE/mesh 使用 AT command（參考 `MicroPython_API/MESH_Device_ATCMD.md` 與 `lib/mesh_device.py`）。
- 註解以中文撰寫，並遵守 PEP8。程式碼註解應說明目的與硬體假設。

## 常見模式與示例（可直接搜尋）
- 非阻塞時間判斷：使用 `now = utime.ticks_ms()`，再用模除（%）或 ticks 差值決定是否進入「亮燈區間」。見 `led_demo.py`。
- LED 操控：ePy 內建三顆 LED（R/Y/G）；也可用 `machine.LED('LED.RGB')` 控制 RGB 燈帶。
- I2C / OLED / 感測器：`lib/ssd1306.py`、`lib/htu21d.py` 已擴充，直接 import 即可。

## 開發 / 執行工作流程（可被自動化代理使用）
- 無 build 流程：直接把 `.py` 上傳到 ePy 開發板並在 REPL 上 import / 執行。
- 常用上傳工具（人類開發者使用）：Thonny、mpremote、ampy 等；代理則可使用相同方式或透過設備的檔案介面將檔案複製到裝置。
- 修改驅動後務必在實機上測試，專案不建立模擬或 CI 測試。

## 合入/修改原則（AI 代理應遵守）
- 保留中文註解風格與 PEP8 排版。避免新增 class/decorator/generator 等語法。
- 若引入新外部依賴，請先確認能在 MicroPython 上運行，並將說明寫入 `README.md` 或 `AGENTS.md`。
- 修改硬體相關代碼前，先檢查 `MicroPython_API/` 中的對應文件（I2C.md / UART.md / TIMER.md）。

## 在本專案推坑時的檢查清單（Agent 預設步驟）
1. 讀 `AGENTS.md` 與 `MicroPython_API/*`，理解硬體 API 限制。
2. 檢查 `lib/` 是否已有可重用模組，避免重寫驅動。
3. 使用 `led_demo.py` 的 ticks_ms 模式作時間控制範本。
4. 上傳並在開發板 REPL 驗證；若需要持續測試，建議自動化上傳 + 自動執行腳本（但不在 repo 中放模擬器）。

## 要求回饋
若你希望我加入具體上傳命令範例（Thonny / mpremote / ampy），或自動化上傳腳本範本，請告訴我你的首選工具與作業系統（你目前為 Windows），我會補入具體範例。

--
參考：`AGENTS.md`、`MicroPython_API/`、`led_demo.py`、`lib/`。
