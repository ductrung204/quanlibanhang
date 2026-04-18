import json
import os
from datetime import datetime

# Tạo thư mục data nếu chưa có
if not os.path.exists("data"):
    os.makedirs("data")

# Hàm đọc/ghi file JSON
def read_json(filename):
    filepath = f"data/{filename}"
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def write_json(filename, data):
    filepath = f"data/{filename}"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# ==================== QUẢN LÝ MẶT HÀNG ====================
def them_mat_hang():
    items = read_json("items.json")
    ma = input("Nhập mã mặt hàng: ")
    if any(i["ma"] == ma for i in items):
        print("❌ Mã đã tồn tại!")
        return
    ten = input("Tên mặt hàng: ")
    don_gia = float(input("Đơn giá: "))
    nguon_goc = input("Nguồn gốc: ")
    items.append({"ma": ma, "ten": ten, "don_gia": don_gia, "nguon_goc": nguon_goc})
    write_json("items.json", items)
    print("✅ Thêm thành công!")

def hien_thi_mat_hang():
    items = read_json("items.json")
    if not items:
        print("📭 Danh sách trống")
        return
    print("\n=== DANH SÁCH MẶT HÀNG ===")
    for i in items:
        print(f"{i['ma']} - {i['ten']} - {i['don_gia']:,}đ - {i['nguon_goc']}")

def tim_kiem_mat_hang():
    items = read_json("items.json")
    kw = input("Nhập từ khóa: ").lower()
    result = [i for i in items if kw in i['ma'].lower() or kw in i['ten'].lower() or kw in i['nguon_goc'].lower()]
    if not result:
        print("🔍 Không tìm thấy")
    else:
        for i in result:
            print(f"{i['ma']} - {i['ten']} - {i['don_gia']:,}đ - {i['nguon_goc']}")

def sua_mat_hang():
    items = read_json("items.json")
    ma = input("Nhập mã cần sửa: ")
    for i in items:
        if i["ma"] == ma:
            i['ten'] = input(f"Tên mới ({i['ten']}): ") or i['ten']
            i['don_gia'] = float(input(f"Giá mới ({i['don_gia']}): ") or i['don_gia'])
            i['nguon_goc'] = input(f"Nguồn gốc mới ({i['nguon_goc']}): ") or i['nguon_goc']
            write_json("items.json", items)
            print("✅ Sửa thành công!")
            return
    print("❌ Không tìm thấy")

def xoa_mat_hang():
    items = read_json("items.json")
    ma = input("Nhập mã cần xóa: ")
    new = [i for i in items if i["ma"] != ma]
    if len(new) == len(items):
        print("❌ Không tìm thấy")
    else:
        write_json("items.json", new)
        print("✅ Xóa thành công")

# ==================== QUẢN LÝ KHÁCH HÀNG ====================
def them_khach_hang():
    kh = read_json("customers.json")
    ma = input("Mã khách hàng: ")
    if any(k["ma"] == ma for k in kh):
        print("❌ Mã đã tồn tại")
        return
    ten = input("Tên: ")
    dia_chi = input("Địa chỉ: ")
    sdt = input("Số điện thoại: ")
    kh.append({"ma": ma, "ten": ten, "dia_chi": dia_chi, "so_dien_thoai": sdt})
    write_json("customers.json", kh)
    print("✅ Thêm thành công")

def hien_thi_khach_hang():
    kh = read_json("customers.json")
    if not kh:
        print("📭 Danh sách trống")
        return
    print("\n=== DANH SÁCH KHÁCH HÀNG ===")
    for k in kh:
        print(f"{k['ma']} - {k['ten']} - {k['dia_chi']} - {k['so_dien_thoai']}")

def tim_kiem_khach_hang():
    kh = read_json("customers.json")
    kw = input("Nhập từ khóa: ").lower()
    result = [k for k in kh if kw in k['ma'].lower() or kw in k['ten'].lower() or kw in k['dia_chi'].lower() or kw in k['so_dien_thoai'].lower()]
    if not result:
        print("🔍 Không tìm thấy")
    else:
        for k in result:
            print(f"{k['ma']} - {k['ten']} - {k['dia_chi']} - {k['so_dien_thoai']}")

def sua_khach_hang():
    kh = read_json("customers.json")
    ma = input("Nhập mã cần sửa: ")
    for k in kh:
        if k["ma"] == ma:
            k['ten'] = input(f"Tên mới ({k['ten']}): ") or k['ten']
            k['dia_chi'] = input(f"Địa chỉ mới ({k['dia_chi']}): ") or k['dia_chi']
            k['so_dien_thoai'] = input(f"SĐT mới ({k['so_dien_thoai']}): ") or k['so_dien_thoai']
            write_json("customers.json", kh)
            print("✅ Sửa thành công")
            return
    print("❌ Không tìm thấy")

def xoa_khach_hang():
    kh = read_json("customers.json")
    ma = input("Nhập mã cần xóa: ")
    new = [k for k in kh if k["ma"] != ma]
    if len(new) == len(kh):
        print("❌ Không tìm thấy")
    else:
        write_json("customers.json", new)
        print("✅ Xóa thành công")

# ==================== QUẢN LÝ ĐƠN HÀNG ====================
def tao_ma_dh():
    orders = read_json("orders.json")
    if not orders:
        return "DH001"
    max_num = 0
    for o in orders:
        if o['ma_don_hang'].startswith('DH'):
            try:
                num = int(o['ma_don_hang'][2:])
                if num > max_num:
                    max_num = num
            except:
                pass
    return f"DH{max_num + 1:03d}"

def them_don_hang():
    items = read_json("items.json")
    kh = read_json("customers.json")
    
    if not items:
        print("❌ Chưa có mặt hàng")
        return
    if not kh:
        print("❌ Chưa có khách hàng")
        return
    
    print("\n--- KHÁCH HÀNG ---")
    for k in kh:
        print(f"{k['ma']} - {k['ten']}")
    
    ma_kh = input("Chọn mã khách hàng: ")
    if not any(k['ma'] == ma_kh for k in kh):
        print("❌ Khách hàng không tồn tại")
        return
    
    print("\n--- MẶT HÀNG ---")
    for i in items:
        print(f"{i['ma']} - {i['ten']} - {i['don_gia']:,}đ")
    
    chi_tiet = []
    while True:
        ma_hang = input("Nhập mã hàng (hoặc 'done'): ")
        if ma_hang.lower() == 'done':
            break
        
        hang = None
        for i in items:
            if i['ma'] == ma_hang:
                hang = i
                break
        
        if not hang:
            print("❌ Không có mặt hàng này")
            continue
        
        sl = int(input("Số lượng: "))
        chi_tiet.append({"ma_hang": ma_hang, "so_luong": sl})
        
        tiep = input("Thêm tiếp? (y/n): ")
        if tiep.lower() != 'y':
            break
    
    if not chi_tiet:
        print("❌ Phải có ít nhất 1 mặt hàng")
        return
    
    # Tính tổng tiền
    tong = 0
    for ct in chi_tiet:
        for i in items:
            if i['ma'] == ct['ma_hang']:
                tong += ct['so_luong'] * i['don_gia']
                break
    
    orders = read_json("orders.json")
    orders.append({
        "ma_don_hang": tao_ma_dh(),
        "ma_khach_hang": ma_kh,
        "ngay_tao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "chi_tiet": chi_tiet,
        "tong_tien": tong
    })
    write_json("orders.json", orders)
    print(f"✅ Thêm đơn hàng thành công! Tổng tiền: {tong:,.0f}đ")

def hien_thi_don_hang():
    orders = read_json("orders.json")
    kh = read_json("customers.json")
    if not orders:
        print("📭 Chưa có đơn hàng")
        return
    
    ten_kh = {k['ma']: k['ten'] for k in kh}
    print("\n=== DANH SÁCH ĐƠN HÀNG ===")
    for o in orders:
        print(f"{o['ma_don_hang']} - KH: {ten_kh.get(o['ma_khach_hang'], '???')} - {o['ngay_tao']} - {o['tong_tien']:,.0f}đ")

def xem_chi_tiet_don_hang():
    orders = read_json("orders.json")
    items = read_json("items.json")
    
    ma = input("Nhập mã đơn hàng: ")
    dh = None
    for o in orders:
        if o['ma_don_hang'] == ma:
            dh = o
            break
    
    if not dh:
        print("❌ Không tìm thấy")
        return
    
    print(f"\n=== CHI TIẾT ĐƠN HÀNG {ma} ===")
    gia = {i['ma']: i['don_gia'] for i in items}
    ten = {i['ma']: i['ten'] for i in items}
    
    for ct in dh['chi_tiet']:
        thanh_tien = ct['so_luong'] * gia.get(ct['ma_hang'], 0)
        print(f"{ct['ma_hang']} - {ten.get(ct['ma_hang'], '???')} - SL: {ct['so_luong']} - ĐG: {gia.get(ct['ma_hang'], 0):,}đ - TT: {thanh_tien:,}đ")
    print(f"TỔNG TIỀN: {dh['tong_tien']:,.0f}đ")

def tim_kiem_don_hang():
    orders = read_json("orders.json")
    kw = input("Nhập mã đơn hoặc mã khách: ").lower()
    result = [o for o in orders if kw in o['ma_don_hang'].lower() or kw in o['ma_khach_hang'].lower()]
    if not result:
        print("🔍 Không tìm thấy")
    else:
        kh = read_json("customers.json")
        ten_kh = {k['ma']: k['ten'] for k in kh}
        for o in result:
            print(f"{o['ma_don_hang']} - {ten_kh.get(o['ma_khach_hang'], '???')} - {o['tong_tien']:,.0f}đ")

def xoa_don_hang():
    orders = read_json("orders.json")
    ma = input("Nhập mã đơn cần xóa: ")
    new = [o for o in orders if o['ma_don_hang'] != ma]
    if len(new) == len(orders):
        print("❌ Không tìm thấy")
    else:
        write_json("orders.json", new)
        print("✅ Xóa thành công")

# ==================== MENU ====================
while True:
    print("\n" + "="*40)
    print("1. Quản lý mặt hàng")
    print("2. Quản lý khách hàng")
    print("3. Quản lý đơn hàng")
    print("0. Thoát")
    chon = input("Chọn: ")
    
    if chon == "1":
        while True:
            print("\n--- MẶT HÀNG ---")
            print("1. Xem | 2. Thêm | 3. Sửa | 4. Xóa | 5. Tìm | 0. Back")
            sub = input("Chọn: ")
            if sub == "1": hien_thi_mat_hang()
            elif sub == "2": them_mat_hang()
            elif sub == "3": sua_mat_hang()
            elif sub == "4": xoa_mat_hang()
            elif sub == "5": tim_kiem_mat_hang()
            elif sub == "0": break
            else: print("Chọn sai!")
    
    elif chon == "2":
        while True:
            print("\n--- KHÁCH HÀNG ---")
            print("1. Xem | 2. Thêm | 3. Sửa | 4. Xóa | 5. Tìm | 0. Back")
            sub = input("Chọn: ")
            if sub == "1": hien_thi_khach_hang()
            elif sub == "2": them_khach_hang()
            elif sub == "3": sua_khach_hang()
            elif sub == "4": xoa_khach_hang()
            elif sub == "5": tim_kiem_khach_hang()
            elif sub == "0": break
            else: print("Chọn sai!")
    
    elif chon == "3":
        while True:
            print("\n--- ĐƠN HÀNG ---")
            print("1. Xem đơn hàng")
            print("2. Thêm đơn hàng")
            print("3. Xóa đơn hàng")
            print("4. Tìm đơn hàng")
            print("5. Xem chi tiết đơn hàng")
            print("0. Back")
            sub = input("Chọn: ")
            if sub == "1": hien_thi_don_hang()
            elif sub == "2": them_don_hang()
            elif sub == "3": xoa_don_hang()
            elif sub == "4": tim_kiem_don_hang()
            elif sub == "5": xem_chi_tiet_don_hang()
            elif sub == "0": break
            else: print("Chọn sai!")
    
    elif chon == "0":
        print("👋 Tạm biệt!")
        break
    
    else:
        print("Chọn sai!")