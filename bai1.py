raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]

def validate_registration_input():
    current = 0
    for register in raw_registers:
        
        error = 'HỢP LỆ'
        start_number = ('03', '05', '07', '08', '09')
        register['name'] = register['name'].strip().title()
        register['email'] = register['email'].strip().lower()
        register['phone'] = register['phone'].strip()
        
        if register['email'].count('@') != 1:
            error = 'KHÔNG HỢP LỆ (Thiếu "@")'
        elif not register['phone'].startswith(start_number):
            error = 'KHÔNG HỢP LỆ (Sai đầu số VN)'
        elif len(register['phone']) != 10:
            error = 'KHÔNG HỢP LỆ (Số lượng số trong phone không hợp lệ)'
        elif not register['phone'].isdigit():
            error = 'KHÔNG HỢP LỆ (Số điện thoại phải toàn số)'
            
        print(f'[{current + 1}] {register['name']} | Email: {register['email']} | SĐT: {register['phone']} -> Trạng thái: {error}')
            
            
validate_registration_input()