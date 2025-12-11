#!/usr/bin/env python3
"""
Taipei Parking Finder - Skill Helper Script

Queries Taipei City parking API for real-time availability data.
Designed to be called by Claude Code skill.
"""

import sys
import argparse
from pathlib import Path
import math

# Add parent project to path
# Script is at: .claude/skills/taipei-parking/scripts/find_parking.py
# Need to go up 5 levels to reach project root
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

try:
    from taipei_parking_api import TaipeiParkingAPI
except ImportError:
    print("❌ Error: Could not import TaipeiParkingAPI", file=sys.stderr)
    print(f"   Make sure taipei_parking_api.py exists in: {PROJECT_ROOT}", file=sys.stderr)
    sys.exit(1)


def format_status(full_rate_level):
    """Convert fullRateLevel to human-readable status."""
    status_map = {
        1: "充裕 (Available)",
        2: "尚可 (Moderate)",
        3: "額滿 (Full)"
    }
    return status_map.get(full_rate_level, "未知 (Unknown)")


def format_parking_lot(lot, index):
    """Format a single parking lot for display."""
    name = lot.get('parkName', 'N/A')
    available = lot.get('carRemainderNum', -9)
    total = lot.get('carTotalNum', 0)
    status = lot.get('fullRateLevel', 0)
    address = lot.get('address', 'N/A')
    phone = lot.get('tel', 'N/A')
    payment = lot.get('payex', 'N/A')
    distance = lot.get('distance', 0)

    # Handle no-data case
    if available == -9:
        avail_str = "無資料 (No data)"
    else:
        avail_str = f"{available}/{total} spaces"

    # Distance formatting
    if distance < 1000:
        dist_str = f"{int(distance)}m"
    else:
        dist_str = f"{distance/1000:.1f}km"

    return f"""
{index}. {name} ({dist_str})
   📍 Address: {address}
   🚗 Available: {avail_str} - {format_status(status)}
   📞 Phone: {phone}
   💳 Payment: {payment}
"""


def calculate_distance(lon1, lat1, lon2, lat2):
    """Calculate distance in meters using Haversine formula."""
    R = 6371000  # Earth radius in meters

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = (math.sin(delta_phi/2) ** 2 +
         math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda/2) ** 2)
    c = 2 * math.asin(math.sqrt(a))

    return R * c


def query_parking(lon, lat, max_distance, vehicle_type, parking_type):
    """Query parking API and return sorted results."""
    try:
        api = TaipeiParkingAPI()

        # Determine which parking types to query
        if parking_type == 'both':
            types_to_query = [1, 5]  # 1=underground, 5=street
        elif parking_type == 'underground':
            types_to_query = [1]
        elif parking_type == 'street':
            types_to_query = [5]
        else:
            types_to_query = [int(parking_type)]

        # Collect results from all parking types
        all_results = []
        for ptype in types_to_query:
            lots = api.get_parking_lots(lon, lat, vehicle_type, ptype)

            # Add distance calculation for each lot
            for lot in lots:
                lot_lon = lot.get('longitude', lot.get('lon', 0))
                lot_lat = lot.get('latitude', lot.get('lat', 0))

                if lot_lon and lot_lat:
                    dist = calculate_distance(lon, lat, lot_lon, lot_lat)
                    lot['distance'] = dist
                else:
                    lot['distance'] = float('inf')

            all_results.extend(lots)

        # Filter by distance
        nearby = [
            lot for lot in all_results
            if lot.get('distance', float('inf')) <= max_distance
        ]

        # Sort by: 1) availability (desc), 2) distance (asc)
        nearby.sort(
            key=lambda x: (
                -x.get('carRemainderNum', -9),  # More available first
                x.get('distance', float('inf'))  # Closer first
            )
        )

        return nearby

    except Exception as e:
        print(f"❌ Error querying parking API: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Query Taipei parking availability',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Find parking near Taipei City Hall
  %(prog)s --lon 121.56375 --lat 25.03754

  # Find underground parking within 500m
  %(prog)s --lon 121.56375 --lat 25.03754 --distance 500 --type underground

  # Find motorcycle parking
  %(prog)s --lon 121.56375 --lat 25.03754 --vehicle motor
        """
    )

    parser.add_argument('--lon', type=float, required=True,
                        help='Longitude (WGS84, e.g., 121.56375)')
    parser.add_argument('--lat', type=float, required=True,
                        help='Latitude (WGS84, e.g., 25.03754)')
    parser.add_argument('--distance', type=int, default=1000,
                        help='Search radius in meters (default: 1000)')
    parser.add_argument('--vehicle', default='car',
                        choices=['car', 'motor', 'bus'],
                        help='Vehicle type (default: car)')
    parser.add_argument('--type', default='both',
                        choices=['underground', 'street', 'both', '1', '5'],
                        help='Parking type (default: both)')
    parser.add_argument('--limit', type=int, default=15,
                        help='Maximum results to display (default: 15)')

    args = parser.parse_args()

    # Validate coordinates (rough Taipei bounds)
    if not (121.4 <= args.lon <= 121.7 and 24.9 <= args.lat <= 25.2):
        print(f"⚠️  Warning: Coordinates ({args.lon}, {args.lat}) may be outside Taipei City",
              file=sys.stderr)

    # Query parking
    print(f"🔍 Searching for parking near ({args.lon}, {args.lat})...\n", file=sys.stderr)
    results = query_parking(args.lon, args.lat, args.distance, args.vehicle, args.type)

    # Display results
    print(f"🅿️  Parking near ({args.lon}, {args.lat}) within {args.distance}m:")
    print(f"   Vehicle: {args.vehicle} | Type: {args.type}\n")

    if results:
        display_count = min(len(results), args.limit)
        for i, lot in enumerate(results[:display_count], 1):
            print(format_parking_lot(lot, i))

        if len(results) > display_count:
            print(f"\n... and {len(results) - display_count} more results")
            print(f"   (increase --limit to see more)")

        print(f"\n✅ Found {len(results)} parking facilities")
    else:
        print("❌ No parking found in the specified area.")
        print("\nSuggestions:")
        print("  - Increase search distance (try --distance 2000)")
        print("  - Check if coordinates are correct")
        print("  - Try different parking type (--type underground/street)")


if __name__ == '__main__':
    main()
