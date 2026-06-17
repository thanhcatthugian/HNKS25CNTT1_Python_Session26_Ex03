from abc import ABC,abstractmethod

class Champion:
    def __init__(self,champion_id,name, base_hp,base_atk ):
        self.champion_id = champion_id
        self.name  = name 
        self.base_hp = base_hp 
        self.base_atk = base_atk 
        pass
    @abstractmethod
    def warrior_type(self):
        pass
    def calculate_skill_damage(self):
        pass
    def __add__(self, other):
        if not isinstance (other,Champion):
            return NotImplemented
        return self.get_combat_power() + other.get_combat_power()
    def __gt__(self, other):
        if not isinstance (other,Champion):
            return NotImplemented
        return self.get_combat_power()  > other.get_combat_power()
    def get_combat_power(self):
        return self.base_hp+(self.calculate_skill_damage()*1.5)
    
class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk,special_count ):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.special_count = special_count 
        self.type = "Warrior"
    def calculate_skill_damage(self):
        return self.base_atk*2+self.special_count
    

class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk,special_count ):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.special_count  = special_count 
        self.type = "Mage"
    def calculate_skill_damage(self):
        return self.base_atk*self.special_count
    

champions = [
    Warrior("WAR01","Rikkei Knight",1200,300,150),
    Warrior("WAR02","Steel Guardian",1500,250,200),
    Mage("MAG01","Rikkei Wizard",800,500,250)
]


def display_towers(champion):
    print("""--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---
Mã     | Tên tướng              | Hệ          | HP       | ATK       | Chỉ số riêng       | Chiến lực
-----------------------------------------------------------------------------------------------------""")
    for i in champion:
        if i.type == "Mage":
            special_stat = "Mana"
        else:
            special_stat = "Armor"
        print(f"{i.champion_id:<5}  | {i.name:<15}        | {i.type:<10}  | {i.base_hp:<7}  | {i.base_atk:<7}   | {special_stat}: {i.special_count:<4}        | {i.get_combat_power()}")

def add_tower(champion):
    print("--- TẠO TƯỚNG WARRIOR ---")
    while True:
        found = False
        new_id = input("Nhập mã tướng: ").strip().upper()
        if new_id == "":
            print("Mã tướng không được để trống")
        elif not (new_id.startswith("WAR") or  new_id.startswith("MAG")):
            print("Mã tướng cần được bắt đầu bằng WAR hoặc MAG")
        else:
            for i in champion:
                if i.champion_id == new_id:
                    found = True
                    print("Mã đã tồn tại")
            if not found:
                break
    while True:
        new_name = input("Nhập tên tướng: ").strip().title()
        if new_name == "":
            print("Không để trống tên")
        else:
            break
    while True:
        try:
            new_hp = int(input("Nhập HP: "))
        except ValueError:
            print("HP cần là một số nguyên dương")
        else:
            if new_hp<=0:
                print("HP cần là một số nguyên dương")
            else:
                break
    while True:
        try:
            new_atk = int(input("Nhập ATK: "))
        except ValueError:
            print("ATK cần là một số nguyên dương")
        else:
            if new_atk<=0:
                print("ATK cần là một số nguyên dương")
            else:
                break
    if new_id.startswith("WAR"):
        while True:
            try:
                new_special_stat = int(input("Nhập Armor: "))
            except ValueError:
                print("Armor cần là một số nguyên dương")
            else:
                if new_special_stat<=0:
                    print("Armor cần là một số nguyên dương")
                else:
                    print("Thêm tướng Warrior thành công!\n")
                    champion.append(Warrior(new_id,new_name,new_hp,new_atk,new_special_stat))
                    print(f"Mã: {champion[-1].champion_id} | Tên: {champion[-1].name} | Chiến lực: {champion[-1].get_combat_power()}")
                    break
    elif new_id.startswith("MAG"):
        while True:
            try:
                new_special_stat = int(input("Nhập Mana: "))
            except ValueError:
                print("Mana cần là một số nguyên dương")
            else:
                if new_special_stat<=0:
                    print("Mana cần là một số nguyên dương")
                else:
                    print("Thêm tướng Mage thành công!\n")
                    champion.append(Mage(new_id,new_name,new_hp,new_atk,new_special_stat))
                    print(f"Mã: {champion[-1].champion_id} | Tên: {champion[-1].name} | Chiến lực: {champion[-1].get_combat_power()}")
                    break
    

def compare_towers(champion):
    while True:
        found = False
        new_id_1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
        if new_id_1 == "":
            print("Mã tướng không được để trống")
        elif not (new_id_1.startswith("WAR") or  new_id_1.startswith("MAG")):
            print("Mã tướng cần được bắt đầu bằng WAR hoặc MAG")
        else:
            for i in champion:
                if i.champion_id == new_id_1:
                    found = True
                    war_info_1 = i
            if not found:
                print("Mã tướng không tồn tại")
            else:
                break
    
    while True:
        found = False
        new_id_2 = input("Nhập mã tướng thứ hai: ").strip().upper()
        if new_id_2 == "":
            print("Mã tướng không được để trống")
        elif not (new_id_2.startswith("WAR") or  new_id_2.startswith("MAG")):
            print("Mã tướng cần được bắt đầu bằng WAR hoặc MAG")
        else:
            for i in champion:
                if i.champion_id == new_id_2:
                    found = True
                    war_info_2 = i
            if not found:
                print("Mã tướng không tồn tại")
            else:
                break
    print("Thông tin so sánh:")
    print(f"{war_info_1.champion_id} - {war_info_1.name} | Hệ: {war_info_1.type} | Chiến lực: {war_info_1.get_combat_power()}")
    print(f"{war_info_2.champion_id} - {war_info_2.name} | Hệ: {war_info_2.type} | Chiến lực: {war_info_2.get_combat_power()}")
    if war_info_2 > war_info_1:
        print(f"Kết quả: {war_info_2.champion_id} - {war_info_2.name} mạnh hơn {war_info_1.champion_id} - {war_info_1.name}.")
    else:
        print(f"Kết quả: {war_info_1.champion_id} - {war_info_1.name} mạnh hơn {war_info_2.champion_id} - {war_info_2.name}.")

def total_cp(champion):
    count=1
    total = 0
    print("--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    while True:
        new_id = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").strip().upper()
        if new_id =="":
            print("Không để trống mã ")
        else:
            compare_id = new_id.split(",")
            for i in champion:
                for j in compare_id:
                    if j not in i.champion_id:
                        continue
                    else:
                        print(f"{count}.{i.champion_id} - {i.name} | Chiến lực: {i.get_combat_power()}")
                        total+=i.get_combat_power()
                        count+=1
            print(f"Tổng chiến lực đội hình: {total }")
            break

while True:
    try:
        decision = int(input("""=== TEAM FIGHT TACTICS ===
1. Xem danh sách quân cờ trong bể tướng 
2. Thêm quân cờ mới
3. So sánh 2 quân cờ
4. Tính tổng chiến lực Đội Hình Ra Sân
5. Thoát chương trình 
================================
Chọn chức năng (1-5): """))
    except ValueError:
        print("Lựa chọn không hợp lê, chỉ chọn 1- 5")
    else:
        match decision:
            case 1:
                display_towers(champions)

            case 2:
                add_tower(champions)
            
            case 3:
                compare_towers(champions)

            case 4:
                total_cp(champions)
            case 5:
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            case _:
                print("Lựa chọn không hợp lê, chỉ chọn 1- 5")



'''

Bẫy 1 — Khởi tạo lớp trừu tượng: Hệ thống phải đảm bảo không thể khởi tạo trực tiếp lớp Champion (Nếu cố tình viết c = Champion(...) sẽ báo lỗi TypeError).
    sử dụng abstract 
Bẫy 2 — Chỉ số âm hoặc bằng 0: Khi nhập base_hp hoặc base_atk, nếu người dùng nhập số 0, hệ thống phải tự động đưa về giá trị mặc định là 100.
    sử dụng if-else để tránh người dùng nhập chỉ số không phải là mốt số nguyên dương nếu như nhập âm hoặc số không thì thông báo để ngươuif dùng nhập lại 
Bẫy 3 — Mã tướng không tồn tại: Khi so sánh hoặc tính điểm đội hình, nếu nhập mã tướng không có trong bể tướng, hệ thống phải thông báo "Mã tướng [Mã] không hợp lệ, bỏ qua!" và tiếp tục chạy chứ không crash.
    sử dụng for kết hợp với if-else để kiểm tra 
Bẫy 4 — Trùng mã tướng: Khi thêm tướng mới, nếu mã đã tồn tại trong champion_pool, yêu cầu từ chối và báo lỗi.
sử dụng for kết hợp với if-else để kiểm tra 
'''