from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta
from utils.file_helper import create_log_dir
from datetime import datetime

shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"},
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"},
]

print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
print(create_log_dir("logs"))

for s in shipments:
    dist = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
    eta = predict_eta(s["depart"], dist)
    
    deadline = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
    status = "🟢 AN TOÀN" if eta <= deadline else "🔴 CẢNH BÁO"
    
    print(f"\n[CHUYẾN XE {s['id']}]")
    print(f" + Khoảng cách: {dist:.2f} km")
    print(f" + ETA: {eta}")
    print(f" + Trạng thái: {status}")