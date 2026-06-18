from abc import ABC, abstractmethod
from tabulate import tabulate

class Equipment(ABC):
    @abstractmethod 
    def calculate_total_damage(self):
        pass
    
class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level = 0 ):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level
        
    def calculate_total_damage(self):
        return  self.base_damage + (self.upgrade_level * 10)
    
    def __gt__(self, other):
        if self.calculate_total_damage() > other.calculate_total_damage():
            return True
        return False
    
    def __add__(self, other):

        new_name = self.name
        base_damage = self.base_damage + other.base_damage 
        upgrade_level = self.upgrade_level + other.upgrade_level 
        
        return Weapon(new_name, base_damage, upgrade_level)
    
class MagicMixin:
    def __init__(self, magic_power ):
        self.magic_power = magic_power 
        
    def cast_glow(self):
        print("Kiếm đang phát sáng")
        
class MagicSword(Weapon, MagicMixin):
    def __init__(self, name, base_damage, magic_power, upgrade_level=0):
        Weapon.__init__(self,name, base_damage, upgrade_level )
        MagicMixin.__init__(self,magic_power )
        
    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10) + self.magic_power
    

def display_equi(list_equi):
    print("--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    table = []
    for i, equi in enumerate(list_equi, start=1):
        list = [i, equi.name, equi.__class__.__name__, equi.upgrade_level, equi.calculate_total_damage()]
        table.append(list)
    print("--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not table:
        print('''
Kho vũ khí hiện đang trống.
Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.''')
        return
    print(tabulate(table, headers=['STT', 'Tên vũ khí', 'Loại', 'Cấp', 'Sát thương tổng'], tablefmt='github'))
    
def get_valid_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
            else:
                return value
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")

    
def forge_weapon(inventory):
    print("--- RÈN VŨ KHÍ VẬT LÝ ---")
    name = input("Nhập tên vũ khí: ").title()
    base_damage = get_valid_input("Nhập sát thương gốc: ")
    upgrade_level = get_valid_input("Nhập cấp cường hóa: ")
    
    new_weapon = Weapon(name, base_damage, upgrade_level)
    inventory.append(new_weapon)
    print(f">> Rèn thành công! {new_weapon.name} có tổng sát thương là {new_weapon.calculate_total_damage()}")

def forge_magic_sword(inventory):
    print("--- RÈN KIẾM MA THUẬT ---")
    name = input("Nhập tên kiếm ma thuật: ").title()
    base_damage = get_valid_input("Nhập sát thương gốc: ")
    magic_power = get_valid_input("Nhập sức mạnh phép thuật: ")
    upgrade_level = get_valid_input("Nhập cấp cường hóa: ")
    
    new_sword = MagicSword(name, base_damage, magic_power, upgrade_level)
    inventory.append(new_sword)
    print(f"\n>> Rèn thành công! {new_sword.name} có tổng sát thương là {new_sword.calculate_total_damage()}")

def appraise_weapons(inventory):
    print("--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return
        
    w1, w2 = inventory[0], inventory[1]
    print(f"Vũ khí 1: {w1.name} (Sát thương: {w1.calculate_total_damage()})")
    print(f"Vũ khí 2: {w2.name} (Sát thương: {w2.calculate_total_damage()})")
    
    if w1 > w2:
        print(f"-> Kết quả: {w1.name} mạnh hơn {w2.name}.")
    elif w2 > w1:
        print(f"-> Kết quả: {w2.name} mạnh hơn {w1.name}.")
    else:
        print("-> Kết quả: Hai vũ khí có sức mạnh ngang nhau.")

def fuse_weapons(inventory):
    print("--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return
        
    w1, w2 = inventory[0], inventory[1]
    try:
        new_weapon = w1 + w2 
        
        inventory.pop(0)
        inventory.pop(0)
        inventory.append(new_weapon)
        
        print(f">> Dung hợp thành công! Vũ khí mới: {new_weapon.name}")
        print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")
    except TypeError as e:
        print(f"Lỗi hệ thống: {e}")    
    
def main():
    inventory = [
        Weapon("Iron Sword", 100, 2),
        MagicSword("Flame Saber", 100, 180, 3)
    ]
    while True:
        choice = input('''
===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================
1. Xem kho vũ khí & Sát thương tổng
2. Rèn Vũ khí Vật lý (Tạo Weapon)
3. Rèn Kiếm Ma Thuật (Tạo MagicSword)
4. Thẩm định vũ khí (So sánh lớn hơn)
5. Dung hợp vũ khí (Cộng dồn cấp độ)
6. Thoát game
====================================================== 
Chọn chức năng (1-6): ''').strip()
        
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Vui lòng nhập số nguyên")
            continue
        match choice:
            case 1:
                display_equi(inventory)
            case 2:
                forge_weapon(inventory)
            case 3:
                forge_magic_sword(inventory)
            case 4:
                appraise_weapons(inventory)
            case 5:
                fuse_weapons(inventory)
            case 6:
                print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng! ")
                break
        
        
if __name__ == "__main__":
    main()           