import logging

# Cấu hình logging
logging.basicConfig(
    filename='fantasy_league.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def find_player_by_id(players: list, player_id: str) -> int:
    """Helper: Tìm index của tuyển thủ theo ID (chuẩn hóa input)."""
    target_id = player_id.upper().strip()
    for index, p in enumerate(players):
        if p.get("player_id") == target_id:
            return index
    return -1

def display_market(players: list) -> None:
    """Chức năng 1: Xem sàn giao dịch."""
    print("\n--- SÀN GIAO DỊCH TUYỂN THỦ ---")
    if not players:
        print("Sàn giao dịch hiện chưa có tuyển thủ nào.")
        return
    
    # In tiêu đề bảng...
    for p in players:
        tokens = p.get("fan_tokens", 0)
        if tokens == 0: status = "Chưa có người đầu tư"
        elif tokens <= 1000: status = "Đang thu hút"
        else: status = "Tuyển thủ Hot"
        # In dòng dữ liệu...
    logging.info("User viewed the player market.")

def invest_tokens(players: list) -> None:
    """Chức năng 2: Đầu tư Fan Token với bẫy lỗi."""
    p_id = input("Nhập mã tuyển thủ: ")
    idx = find_player_by_id(players, p_id)
    
    if idx == -1:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Invest failed - Player {p_id.upper()} not found")
        return

    try:
        amount = int(input("Nhập số token muốn đầu tư: "))
        if amount <= 0: raise ValueError
        players[idx]["fan_tokens"] += amount
        print(f"Thành công: Đã đầu tư {amount} token vào {players[idx]['name']}.")
        logging.info(f"Invested {amount} tokens into {players[idx]['player_id']}")
    except ValueError:
        print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
        logging.warning("Invalid token input while investing")

# ... Các hàm withdraw_tokens, update_form, calculate_match_points tương tự ...

def main():
    # Khởi tạo dữ liệu...
    while True:
        # Menu chức năng...
        choice = input("Chọn chức năng (1-6): ")
        if choice == '1': display_market(players)
        # ... xử lý các lựa chọn ...
        elif choice == '6':
            print("Đóng hệ thống Rikkei Esports Fantasy.")
            logging.info("System exited.")
            break

if __name__ == "__main__":
    main()
