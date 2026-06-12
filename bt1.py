# Giải thích chi tiết tại sao chương trình lại in ra dòng chữ ZeroDivisionError: division by zero?
# vì chia cho 0 nên lỗi in ra dòng chữ ZeroDivisionError

# Nếu chúng ta tạm xóa ShowMaker khỏi danh sách, thì khi xử lý đến Chovy, màn hình Console sẽ in ra thông báo lỗi (Exception) tên là gì? Vì sao?
# lỗi value vì ép kiểu int cho chữ

# Đánh giá về cách đặt tên biến ds, x, n, k, d, a. Theo chuẩn Clean Code, bạn nên đổi tên các biến này thành gì để code tự giải thích được ý nghĩa của nó (Self-documenting code)?
# ds = dât_list, x = item, n = name_player, k = kills, d = deaths, a = assists 

# Việc tách công thức tính KDA ra thành một hàm riêng biệt (ví dụ: calculate_kda(kills, deaths, assists)) mang lại lợi ích gì theo nguyên tắc DRY (Don't Repeat Yourself)?
# tái sử dụng 

# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
player_data_list = [
    ("Faker", "10", "2", "8"),       # Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"),  # Không chết mạng nào (Deaths = 0) -> ZeroDivisionError
    ("Chovy", "12", "ba", "5")       # Lỗi dữ liệu chữ 'ba' -> ValueError
]

def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Hàm chuyên biệt để tính toán chỉ số KDA.
    Công thức: (Kills + Assists) / Deaths
    """
    if deaths == 0:
        raise ZeroDivisionError  # Chủ động ném lỗi nếu deaths bằng 0 để hàm chính xử lý
        
    return (kills + assists) / deaths


def process_player_stats(player_list):
    """
    Hàm chính xử lý danh sách tuyển thủ, ép kiểu dữ liệu và in kết quả.
    Có tích hợp bẫy lỗi để hệ thống không bị sập khi gặp dữ liệu lỗi.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_stats in player_list:
        # Unpack dữ liệu với tên biến rõ nghĩa (Clean Code)
        player_name, kills_str, deaths_str, assists_str = player_stats
        
        try:
            # Ép kiểu dữ liệu sang số nguyên
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            
            # Gọi hàm tính toán (Modular)
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.2f}")
            
        except ZeroDivisionError:
            # Xử lý lỗi khi tuyển thủ không chết mạng nào
            print(f"[{player_name}]: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            # Xử lý lỗi khi dữ liệu đầu vào chứa ký tự chữ không hợp lệ
            print(f"[{player_name}]: Lỗi dữ liệu không hợp lệ!")
            continue

# Chạy hệ thống
process_player_stats(player_data_list)