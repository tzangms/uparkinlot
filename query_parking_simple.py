#!/usr/bin/env python3
"""
Simple wrapper for Claude Desktop usage
用戶可以直接執行這個腳本，並在 Claude Desktop 中討論結果
"""

import sys
from taipei_parking_api import TaipeiParkingAPI

# 常用地點
LOCATIONS = {
    "台北市政府": (121.56375, 25.03754),
    "台北101": (121.5645, 25.0340),
    "西門町": (121.5068, 25.0420),
    "台北車站": (121.5173, 25.0478),
    "士林夜市": (121.5242, 25.0878),
}

def main():
    print("🅿️ 台北停車場查詢工具")
    print("\n可用地點：")
    for i, (name, coords) in enumerate(LOCATIONS.items(), 1):
        print(f"  {i}. {name}")

    print("\n請選擇地點 (1-{}): ".format(len(LOCATIONS)), end="")

    try:
        choice = int(input())
        location_name = list(LOCATIONS.keys())[choice - 1]
        lon, lat = LOCATIONS[location_name]
    except (ValueError, IndexError):
        print("❌ 無效的選擇")
        sys.exit(1)

    print(f"\n🔍 查詢 {location_name} 附近停車場...")

    api = TaipeiParkingAPI()
    results = api.find_nearby_parking(lon, lat, max_distance=1000, vehicle_type='car')

    if not results:
        print("❌ 找不到停車場")
        return

    print(f"\n✅ 找到 {len(results)} 個停車場：\n")

    for i, lot in enumerate(results[:10], 1):
        name = lot.get('parkName', 'N/A')
        available = lot.get('carRemainderNum', -9)
        total = lot.get('carTotalNum', 0)
        address = lot.get('address', 'N/A')

        if available == -9:
            avail_str = "無資料"
        else:
            avail_str = f"{available}/{total}"

        print(f"{i}. {name}")
        print(f"   車位: {avail_str}")
        print(f"   地址: {address}\n")

if __name__ == '__main__':
    main()
