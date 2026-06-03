available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_CAPACITY = 50

def calculate_ticket_price(count, ticket_class):
    if ticket_class == 1:
        unit_price = BASE_PRICE
    else:
        unit_price = BASE_PRICE * 1.5
    
    subtotal = unit_price * count
    service_fee = subtotal * 0.05
    final_total = subtotal + service_fee
    
    return subtotal, service_fee, final_total

def execute_booking(count, total_cost):
    global available_seats, flight_revenue
    
    if count > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống")
        return False
    
    available_seats -= count
    flight_revenue += total_cost
    return True

def process_refund(count):
    global available_seats, flight_revenue
    
    if available_seats + count > MAX_CAPACITY:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra")
        return None
    
    refund_per_ticket = BASE_PRICE * 0.8
    total_refund = refund_per_ticket * count
    
    available_seats += count
    flight_revenue -= total_refund
    
    return total_refund

def show_flight_status():
    booked_seats = MAX_CAPACITY - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_CAPACITY}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")

def is_positive_int(val):
    if val.isdigit():
        if int(val) > 0:
            return True
    return False

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == "1":
            print("--- ĐẶT VÉ MÁY BAY ---")
            qty_str = input("Nhập số lượng vé: ")
            class_str = input("Chọn hạng vé (1: Economy, 2: Business): ")
            
            if is_positive_int(qty_str) and (class_str == "1" or class_str == "2"):
                qty = int(qty_str)
                t_class = int(class_str)
                
                sub, fee, total = calculate_ticket_price(qty, t_class)
                
                if execute_booking(qty, total):
                    class_name = "Economy" if t_class == 1 else "Business"
                    print("-> Xác nhận đặt chỗ:")
                    print(f"Số lượng: {qty} | Hạng: {class_name}")
                    print(f"Tạm tính: ${sub}")
                    print(f"Phí dịch vụ (5%): ${fee}")
                    print(f"Tổng thanh toán: ${total}")
                    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
            else:
                print("Dữ liệu nhập vào không hợp lệ")
                
        elif choice == "2":
            print("--- HỦY VÉ & HOÀN TIỀN ---")
            qty_str = input("Nhập số lượng vé muốn hủy: ")
            if is_positive_int(qty_str):
                qty = int(qty_str)
                refund_amount = process_refund(qty)
                if refund_amount is not None:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount} (80% giá cơ bản)")
                    print(f"Ghế trống hiện tại: {available_seats}")
            else:
                print("Số lượng vé hủy không hợp lệ")
                
        elif choice == "3":
            show_flight_status()
            
        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")

if __name__ == "__main__":
    main()