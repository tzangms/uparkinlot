#!/usr/bin/env python3
"""
台北停車場 API 測試腳本
"""
import requests
import json

def get_parking_info(lon, lat, vehicle_type='car', parking_type=1):
    """
    取得停車場資訊

    Args:
        lon: 經度
        lat: 緯度
        vehicle_type: 車輛類型 (car, motor, bus)
        parking_type: 停車場類型
            1 = 地下停車場/立體停車場
            5 = 路邊停車格
    """
    url = f"https://itaipeiparking.pma.gov.taipei/w1/GetParks/{lon}/{lat}/{vehicle_type}/{parking_type}"

    print(f"🔗 API URL: {url}\n")

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        print(f"✅ 成功取得 {len(data)} 個停車場資訊\n")

        # 顯示前 5 個停車場的剩餘車位資訊
        for i, park in enumerate(data[:5], 1):
            print(f"【{i}】{park['parkName']}")
            print(f"    停車場 ID: {park['parkId']}")
            print(f"    地址: {park.get('address', 'N/A')}")
            print(f"    電話: {park.get('tel', 'N/A')}")
            print(f"    營業時間: {park.get('servicetime', 'N/A')}")
            print(f"    📍 座標: ({park['lon']}, {park['lat']})")
            print(f"    🚗 汽車: {park['carRemainderNum']}/{park['carTotalNum']} (剩餘/總數)")
            print(f"    🏍️  機車: {park['motorRemainderNum']}/{park['motorTotalNum']}")
            print(f"    🚌 大客車: {park['busRemainderNum']}/{park['busTotalNum']}")
            print(f"    💰 收費方式: {park.get('payex', 'N/A')}")

            # 計算使用率
            if park['carTotalNum'] > 0:
                usage_rate = ((park['carTotalNum'] - park['carRemainderNum']) / park['carTotalNum']) * 100
                print(f"    📊 使用率: {usage_rate:.1f}%")

            print()

        return data

    except Exception as e:
        print(f"❌ 錯誤: {e}")
        return None

def get_all_regions():
    """取得所有地區/景點資訊"""
    url = "https://itaipeiparking.pma.gov.taipei/w1/GetRegion"

    print(f"🔗 API URL: {url}\n")

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        print(f"✅ 成功取得地區資訊")
        print(f"   景點數量: {len(data.get('attractionsList', []))}")
        print(f"   商圈數量: {len(data.get('businessList', []))}")
        print(f"   行政區數量: {len(data.get('administrativeList', []))}")
        print()

        return data

    except Exception as e:
        print(f"❌ 錯誤: {e}")
        return None

def get_news():
    """取得停車場公告"""
    url = "https://itaipeiparking.pma.gov.taipei/w1/GetNews"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        print(f"📢 停車場公告 ({len(data)} 則):\n")

        for i, news in enumerate(data, 1):
            print(f"【{i}】{news['title']}")
            print(f"    {news['content'][:100]}...")
            print(f"    發布時間: {news['creatTime']}")
            print()

        return data

    except Exception as e:
        print(f"❌ 錯誤: {e}")
        return None

if __name__ == '__main__':
    print("=" * 80)
    print("台北市停車場即時資訊 API 測試")
    print("=" * 80)
    print()

    # 測試：台北市政府附近的地下停車場
    print("🏢 測試 1: 台北市政府附近的地下停車場")
    print("-" * 80)
    data1 = get_parking_info(lon=121.56375, lat=25.03754, vehicle_type='car', parking_type=1)

    print("\n" + "=" * 80 + "\n")

    # 測試：台北市政府附近的路邊停車格
    print("🚗 測試 2: 台北市政府附近的路邊停車格")
    print("-" * 80)
    data2 = get_parking_info(lon=121.56375, lat=25.03754, vehicle_type='car', parking_type=5)

    print("\n" + "=" * 80 + "\n")

    # 測試：取得地區資訊
    print("📍 測試 3: 取得所有地區/景點資訊")
    print("-" * 80)
    regions = get_all_regions()

    print("\n" + "=" * 80 + "\n")

    # 測試：取得公告
    print("📢 測試 4: 取得停車場公告")
    print("-" * 80)
    news = get_news()

    print("\n" + "=" * 80)
    print("✅ API 測試完成！")
    print("=" * 80)
