def tiep_nhan_benh_nhan():
    print("=== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ===")
    
    ho_ten = input("Nhập Họ và tên bệnh nhân: ").strip()
    ma_bn = input("Nhập Mã bệnh nhân (Ví dụ: BN1024): ").strip()
    khoa_kham = input("Nhập Khoa/Phòng khám chỉ định: ").strip()
    
    if not ho_ten or not ma_bn or not khoa_kham:
        print("\n[Lỗi] Vui lòng nhập đầy đủ thông tin!")
        return

    print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
    print(f"Bệnh nhân: {ho_ten} - Mã số: {ma_bn} - Chuyên khoa: {khoa_kham}")
    print("-" * 32)

if __name__ == "__main__":
    tiep_nhan_benh_nhan()
