teams_list = []
match_schedule = []
def menu():
    """Hiển thị menu"""
    print("\n============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu")
    print("3. Tạo mã trận đấu")
    print("4. Đóng hệ thống")
    print("==============================================")


def input_teams():
    global teams_list

    print("\n--- NHẬP DANH SÁCH ---")
    data = input("Nhập các đội (cách nhau bởi dấu phẩy): ")

    teams = list(map(lambda x: x.strip().upper(), data.split(',')))
    for team in teams:
        if team:
            teams_list.append(team)


    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")




def generate_matches():
    global match_schedule

    if len(teams_list) < 2:
        print(" Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return

    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    match_schedule = []

    for i in range(len(teams_list)):
        for j in range(i + 1, len(teams_list)):  
            match_schedule.append(f"{teams_list[i]} vs {teams_list[j]}")

    for i, match in enumerate(match_schedule, 1):
        print(f"{i}. {match}")

    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")


def generate_match_ids():
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    for i, match in enumerate(match_schedule, 1):
        team_a, team_b = match.split(" vs ")

        code_a = f"{team_a[:3]}"
        code_b = f"{team_b[:3]}"

        match_id = f"M{i}-{code_a}-{code_b}"

        print(f"Trận {i} ({match}) -> ID: {match_id}")


while True:
    menu()
    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case '1':
            input_teams()

        case '2':
            generate_matches()

        case '3':
            generate_match_ids()

        case '4':
            print("Đóng hệ thống. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")