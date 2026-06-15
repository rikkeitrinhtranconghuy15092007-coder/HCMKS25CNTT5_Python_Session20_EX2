# Dữ liệu từ API: (Tên tuyển thủ, Số trận đã chơi, MMR)
player_records = [
    ("Levi", 120, 2500),           # Dữ liệu chuẩn
    ("SofM", 150),                 # Thiếu MMR (tuple chỉ 2 phần tử)
    ("Optimus", 100, "N/A")        # MMR là chữ "N/A"
]


def calculate_bonus(matches: int, mmr) -> float:
    """Tính điểm thưởng RP theo công thức"""
    return (matches * 10) + (int(mmr) * 0.5)


def process_bonus_records(records):
    """Hàm chính xử lý danh sách tính thưởng"""
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        # Lấy thông tin với tên biến rõ ràng
        name = record[0]
        
        try:
            matches = record[1]
            mmr = record[2] if len(record) > 2 else None
            
            # Tính thưởng
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            
        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            
        except Exception as e:  # Bẫy các lỗi bất ngờ khác
            print(f"{name}: Lỗi không xác định - {e}")


# Chạy chương trình
process_bonus_records(player_records)