# EVENT 產製流程 (EVENT_SOP)

以下以 BIOS 開發流程為例，說明如何產製 EVENT (HII Event / Setup Event)。請依據專案實際需求調整。

## 1. 準備環境

1. **原始碼版本**：同步最新 BIOS 專案 (git / Perforce)。
2. **工具**：
   - EDK II 編譯環境 (BaseTools、NASM 等)
   - 文字編輯器 / IDE (VS Code / Visual Studio)
   - 事件定義表格或需求文件

## 2. 確認需求

1. 由規格文件或需求單取得事件定義 (Event ID、描述、觸發條件)。
2. 將需求轉換成實際欄位：Category、SubCategory、Severity、String Token 等。
3. 若事件需顯示在 Setup UI，確認對應頁面與語系資源。

## 3. 建立 EVENT 定義

1. **新增 HII 字串**
   - 編輯 `AmdPbsHii.uni` 或專案對應 UNI，加入 `#string STR_EVENT_xxx`。
   - 同步更新翻譯 (各語系) 與 HII INF。
2. **VFR**
   - 在對應 `.vfr` 中加入事件相關控制項（若需 UI）。
3. **C 程式**
   - 在事件來源模組 (如 `AmdPbsDefault.c` 或對應 Feature) 中定義 EVENT 結構。
   - 設定觸發條件：
     ```c
     EFI_STATUS Status = ReportEvent (&EventData);
     ```
   - `EventData` 常包含 `EVENT_ID`、`EVENT_SEVERITY`、`PAYLOAD` 等欄位。

## 4. 編譯與驗證

1. **編譯專案**：
   ```powershell
   build -a X64 -p OemPkg/Oem.dsc -b RELEASE
   ```
2. **檢查輸出**：
   - 確認生成的 HII 資源含新字串。
   - 檢查 Event 模組是否被鏈入 (GUID / INF)。
3. **工具驗證**：
   - 使用 `H2OUVE` 或專案內部工具檢視 HII。
   - 若有模擬器（如 OvmfPkg），可先在模擬環境觸發事件。

## 5. 平台測試

1. 刷寫 BIOS 至測試機。
2. 依需求觸發事件：
   - 例如切換 BIOS 選項、模擬硬體異常。
3. 驗證：
   - 事件是否顯示在 Setup UI / Event Log。
   - AMT / BMC / OS 中是否收到對應 SEL (若有整合)。

## 6. 文件與交付

1. 更新 SOP / User Guide：
   - 事件說明、觸發條件、修復方式。
2. 產出測試報告：
   - 截圖、LOG、事件 ID 列表。
3. 與 QA/SA 溝通確認。

## 7. Check List

- [ ] UNI / HII 字串已更新並翻譯。
- [ ] VFR / UI 視需要新增。
- [ ] C 程式已定義事件並觸發。
- [ ] 可在 Debug Log 中看到事件。
- [ ] 實機測試通過，Log 中有紀錄。
- [ ] 文件與交付項完成。

> 小提醒：
> - EVENT ID 與 GUID 請向系統架構師申請以避免重複。
> - 若 EVENT 需跨模組共享，將定義統一放在共用 Header。
> - 事件相關變更需與安全/資安團隊確認是否涉及客戶資訊。

