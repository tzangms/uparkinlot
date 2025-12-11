# 台北停車場 API 分析摘要

## 核心發現

✅ **成功找到停車剩餘車位的 JSON API！**

### 主要 API 端點

1. **停車場即時資訊** (最重要！)
   ```
   GET /w1/GetParks/{經度}/{緯度}/{車輛類型}/{停車場類型}
   ```
   - 回傳該座標附近的所有停車場
   - 包含**剩餘車位數量** (`carRemainderNum`)
   - 包含總車位數 (`carTotalNum`)
   - 地下停車場 (type=1): 47 個
   - 路邊停車格 (type=5): 442 個

2. **地區/景點資訊**
   ```
   GET /w1/GetRegion
   ```
   - 回傳台北市所有熱門景點座標

3. **停車場公告**
   ```
   POST /w1/GetNews
   ```
   - 取得最新的停車場相關公告

## 關鍵資料欄位

```json
{
  "parkName": "臺北大巨蛋園區停車場",
  "address": "忠孝東路4段515號地下1、3至5層",
  "carTotalNum": 1908,        // 總車位數
  "carRemainderNum": 904,     // 🎯 剩餘車位數
  "fullRateLevel": 3,         // 滿位率: 1=綠🟢, 2=橘🟡, 3=紅🔴
  "lon": 121.56375,          // 經度
  "lat": 25.03754,           // 緯度
  "tel": "電話號碼",
  "payex": "收費方式說明",
  "servicetime": "24小時"
}
```

## 特殊車位資訊

API 還提供以下特殊車位資訊：
- `pregnancy_First` - 孕婦/育兒車位
- `handicap_First` - 身障車位
- `chargeStation` - 充電樁
- `motorRemainderNum` - 機車剩餘車位

## 重要注意事項

### 1. CSRF Token 必須
所有 API 請求都需要包含以下 header：
```
x-csrf-token: [從首頁取得的 token]
```

### 2. 使用範例
台北市政府附近的停車場查詢結果：
- 總共找到 **44 個有空位**的停車場
- 最多空位：臺北大巨蛋園區停車場 (904/1908 個空位)
- 使用率計算：`(總數 - 剩餘數) / 總數 * 100%`

### 3. 座標系統
使用 **WGS84** 經緯度座標

## 測試檔案

已建立以下測試檔案：

1. ✅ `taipei_parking_api.py` - 完整的 Python API 客戶端
   - 自動取得 CSRF token
   - 封裝所有 API 呼叫
   - 包含搜尋附近停車場功能

2. ✅ `check_parking_requests.py` - Playwright 監聽腳本
   - 監聽網頁載入的所有網絡請求

3. ✅ `inspect_api_details.py` - API 詳細分析腳本
   - 擷取請求 headers 和 body
   - 儲存回應資料

4. ✅ `台北停車場API說明.md` - 完整 API 文件

5. ✅ `api_1.json` - 地下停車場完整資料 (47 個)
6. ✅ `api_5.json` - 路邊停車格完整資料 (442 個)

## 快速開始

```bash
# 執行測試
python3 taipei_parking_api.py

# 或在 Python 中使用
from taipei_parking_api import TaipeiParkingAPI

api = TaipeiParkingAPI()
parking_lots = api.find_nearby_parking(121.56375, 25.03754)
```

## 測試結果

✅ 成功呼叫所有 API
✅ 取得即時停車場資訊
✅ 計算使用率和剩餘車位
✅ 篩選有空位的停車場
✅ 取得公告和地區資訊

---

**結論:** 台北停車場網站確實有提供完整的 JSON API，包含即時的停車剩餘車位資訊！
