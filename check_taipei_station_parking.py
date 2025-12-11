#!/usr/bin/env python3
"""
查詢臺北車站東區地下停車場的即時車位資訊
"""
from taipei_parking_api import TaipeiParkingAPI


def main():
    # 建立 API 客戶端
    api = TaipeiParkingAPI()

    # 台北車站座標
    taipei_station_lon = 121.5173
    taipei_station_lat = 25.0478

    # 取得停車場資訊
    parking_lots = api.get_parking_lots(taipei_station_lon, taipei_station_lat, 'car', 1)

    # 找到東區停車場
    for park in parking_lots:
        if '臺北車站東區地下停車場' in park['parkName']:
            print('\n臺北車站東區地下停車場')
            print('=' * 60)

            # 汽車車位
            car_remainder = park['carRemainderNum']
            car_total = park['carTotalNum']
            print(f'🚗 汽車剩餘: {car_remainder}/{car_total}')

            # 機車車位
            motor_remainder = park['motorRemainderNum']
            motor_total = park['motorTotalNum']
            if motor_remainder != -9:  # -9 表示無資料
                print(f'🛵 機車剩餘: {motor_remainder}/{motor_total}')
            else:
                print(f'🛵 機車剩餘: 無資料/{motor_total}')

            # 特殊車位
            handicap = park['handicap_First']
            pregnancy = park['pregnancy_First']
            if handicap > 0:
                print(f'♿ 身障車位: {handicap} 個')
            if pregnancy > 0:
                print(f'🤰 孕婦/育兒車位: {pregnancy} 個')

            print('=' * 60)
            print()

            # 基本資訊
            print(f"📍 地址: {park['address']}")
            print(f"📞 電話: {park['tel']}")
            print(f"⏰ 營業時間: {park['servicetime']}")
            print(f"💰 收費: {park['payex']}")
            print()

            return

    print('❌ 找不到臺北車站東區地下停車場')


if __name__ == '__main__':
    main()
