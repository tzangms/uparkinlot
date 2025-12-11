#!/usr/bin/env python3
"""
台北市停車場即時資訊 API 客戶端

完整示範如何取得 CSRF token 並呼叫停車場 API
"""
import requests
from bs4 import BeautifulSoup
import re
import json
from typing import List, Dict, Optional


class TaipeiParkingAPI:
    """台北市停車場 API 客戶端"""

    BASE_URL = "https://itaipeiparking.pma.gov.taipei"

    def __init__(self):
        self.session = requests.Session()
        self.csrf_token = None

    def _get_csrf_token(self) -> str:
        """從首頁取得 CSRF token"""
        print("📝 正在取得 CSRF token...")

        try:
            response = self.session.get(self.BASE_URL, timeout=10)
            response.raise_for_status()

            # 從 HTML 中尋找 CSRF token
            # 通常在 <input name="__RequestVerificationToken"> 或 meta tag 中
            soup = BeautifulSoup(response.text, 'html.parser')

            # 方法 1: 從 input 標籤取得
            token_input = soup.find('input', {'name': '__RequestVerificationToken'})
            if token_input and token_input.get('value'):
                self.csrf_token = token_input['value']
                print(f"✅ CSRF token 已取得: {self.csrf_token[:50]}...")
                return self.csrf_token

            # 方法 2: 從 meta 標籤取得
            meta_token = soup.find('meta', {'name': 'csrf-token'})
            if meta_token and meta_token.get('content'):
                self.csrf_token = meta_token['content']
                print(f"✅ CSRF token 已取得: {self.csrf_token[:50]}...")
                return self.csrf_token

            # 方法 3: 從 JavaScript 變數取得
            script_tags = soup.find_all('script')
            for script in script_tags:
                if script.string:
                    match = re.search(r'csrf[_-]?token["\']?\s*[:=]\s*["\']([^"\']+)', script.string, re.I)
                    if match:
                        self.csrf_token = match.group(1)
                        print(f"✅ CSRF token 已取得: {self.csrf_token[:50]}...")
                        return self.csrf_token

            # 方法 4: 從 cookies 取得
            if 'XSRF-TOKEN' in self.session.cookies:
                self.csrf_token = self.session.cookies['XSRF-TOKEN']
                print(f"✅ CSRF token 已取得 (from cookie): {self.csrf_token[:50]}...")
                return self.csrf_token

            print("⚠️ 無法取得 CSRF token，將嘗試不帶 token 呼叫 API")
            return ""

        except Exception as e:
            print(f"❌ 取得 CSRF token 失敗: {e}")
            return ""

    def _get_headers(self) -> Dict[str, str]:
        """取得 API 請求所需的 headers"""
        if not self.csrf_token:
            self._get_csrf_token()

        headers = {
            'Content-Type': 'application/json',
            'Referer': self.BASE_URL + '/',
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

        if self.csrf_token:
            headers['x-csrf-token'] = self.csrf_token

        return headers

    def get_parking_lots(
        self,
        lon: float,
        lat: float,
        vehicle_type: str = 'car',
        parking_type: int = 1
    ) -> List[Dict]:
        """
        取得停車場資訊

        Args:
            lon: 經度
            lat: 緯度
            vehicle_type: 車輛類型 ('car', 'motor', 'bus')
            parking_type: 停車場類型 (1=地下/立體停車場, 5=路邊停車格)

        Returns:
            停車場資訊列表
        """
        url = f"{self.BASE_URL}/w1/GetParks/{lon}/{lat}/{vehicle_type}/{parking_type}"

        print(f"🔗 呼叫 API: {url}")

        try:
            response = self.session.get(url, headers=self._get_headers(), timeout=10)
            response.raise_for_status()

            data = response.json()
            print(f"✅ 成功取得 {len(data)} 個停車場資訊")

            return data

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 400:
                print("❌ 請求格式錯誤 (400)，可能需要重新取得 CSRF token")
                # 重試一次
                self.csrf_token = None
                self._get_csrf_token()
                response = self.session.get(url, headers=self._get_headers(), timeout=10)
                response.raise_for_status()
                return response.json()
            else:
                print(f"❌ HTTP 錯誤: {e}")
                return []

        except Exception as e:
            print(f"❌ 錯誤: {e}")
            return []

    def get_regions(self) -> Dict:
        """取得所有地區/景點資訊"""
        url = f"{self.BASE_URL}/w1/GetRegion"

        print(f"🔗 呼叫 API: {url}")

        try:
            response = self.session.get(url, headers=self._get_headers(), timeout=10)
            response.raise_for_status()

            data = response.json()
            print(f"✅ 成功取得地區資訊")

            return data

        except Exception as e:
            print(f"❌ 錯誤: {e}")
            return {}

    def get_news(self) -> List[Dict]:
        """取得停車場公告"""
        url = f"{self.BASE_URL}/w1/GetNews"

        print(f"🔗 呼叫 API: {url}")

        try:
            # GetNews 使用 POST 方法
            response = self.session.post(url, headers=self._get_headers(), timeout=10)
            response.raise_for_status()

            data = response.json()
            print(f"✅ 成功取得 {len(data)} 則公告")

            return data

        except Exception as e:
            print(f"❌ 錯誤: {e}")
            return []

    def find_nearby_parking(
        self,
        lon: float,
        lat: float,
        max_distance: float = 0.01,
        vehicle_type: str = 'car'
    ) -> List[Dict]:
        """
        尋找附近有空位的停車場

        Args:
            lon: 經度
            lat: 緯度
            max_distance: 最大距離（度數，約 0.01 度 = 1.1 公里）
            vehicle_type: 車輛類型

        Returns:
            有空位的停車場列表，按剩餘車位數量排序
        """
        print(f"\n🔍 尋找附近有空位的停車場...")
        print(f"   座標: ({lon}, {lat})")
        print(f"   搜尋範圍: 約 {max_distance * 111:.1f} 公里\n")

        # 取得地下停車場
        underground = self.get_parking_lots(lon, lat, vehicle_type, parking_type=1)

        # 取得路邊停車格
        street = self.get_parking_lots(lon, lat, vehicle_type, parking_type=5)

        # 合併結果
        all_parking = underground + street

        # 篩選有空位的停車場
        available = [
            p for p in all_parking
            if p.get('carRemainderNum', 0) > 0
        ]

        # 按剩餘車位數量排序
        available.sort(key=lambda x: x.get('carRemainderNum', 0), reverse=True)

        print(f"\n✅ 找到 {len(available)} 個有空位的停車場")

        return available


def main():
    """主程式"""
    print("=" * 80)
    print("台北市停車場即時資訊 API 測試")
    print("=" * 80)
    print()

    # 建立 API 客戶端
    api = TaipeiParkingAPI()

    # 測試 1: 取得台北市政府附近的停車場
    print("\n🏢 測試 1: 台北市政府附近的停車場")
    print("-" * 80)

    # 台北市政府座標
    city_hall_lon = 121.56375
    city_hall_lat = 25.03754

    parking_lots = api.find_nearby_parking(city_hall_lon, city_hall_lat)

    # 顯示前 5 個最多空位的停車場
    print("\n📊 前 5 個最多空位的停車場:\n")
    for i, park in enumerate(parking_lots[:5], 1):
        print(f"【{i}】{park['parkName']}")
        print(f"    地址: {park.get('address', 'N/A')}")
        print(f"    剩餘車位: {park['carRemainderNum']}/{park['carTotalNum']}")

        # 計算使用率
        if park['carTotalNum'] > 0:
            usage_rate = ((park['carTotalNum'] - park['carRemainderNum']) / park['carTotalNum']) * 100
            print(f"    使用率: {usage_rate:.1f}%")

        # 滿位率等級
        level = park.get('fullRateLevel', 0)
        level_text = {1: '🟢 充裕', 2: '🟡 尚可', 3: '🔴 額滿'}
        print(f"    狀態: {level_text.get(level, '❓ 未知')}")

        print(f"    收費: {park.get('payex', 'N/A')[:50]}...")
        print()

    # 測試 2: 取得公告
    print("\n" + "=" * 80)
    print("\n📢 測試 2: 停車場公告")
    print("-" * 80)

    news_list = api.get_news()
    for i, news in enumerate(news_list[:3], 1):
        print(f"\n【{i}】{news['title']}")
        print(f"    {news['content'][:100]}...")
        print(f"    發布時間: {news['creatTime']}")

    # 測試 3: 取得地區資訊
    print("\n" + "=" * 80)
    print("\n📍 測試 3: 地區/景點資訊")
    print("-" * 80)

    regions = api.get_regions()
    if regions:
        attractions = regions.get('attractionsList', [])
        print(f"\n✅ 景點數量: {len(attractions)}")
        print("\n前 5 個熱門景點:")
        for i, attraction in enumerate(attractions[:5], 1):
            print(f"  {i}. {attraction['name']} ({attraction['Lon']}, {attraction['Lat']})")

    print("\n" + "=" * 80)
    print("✅ 測試完成！")
    print("=" * 80)


if __name__ == '__main__':
    main()
