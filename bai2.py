orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]


def safe_process_invoice():
    print('BÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)')
    for order in orders:
        discount = 0
        vat = 0
        
        try:
            order['total'] = float(order['total'])
            if order['discount_code'] == 'VIP10':
                discount = order['total'] * 10 / 100
            elif order['discount_code'] == 'VIP20':
                discount = order['total'] * 20 / 100
                
            vat = (order['total'] - discount) * 10 / 100
                
            finnal_total = order['total'] - discount + vat
            
            print(f'[{order['id']}] Tiền hàng: {order['total']:,} | CK (VIP10): {discount:,} | VAT 10%: {vat:,} -> Tổng: {finnal_total:,} VNĐ [{'HÓA ĐƠN LỚN (VIP)' if order['is_vip'] else '[HÓA ĐƠN THƯỜNG]'}]')
                
        except ValueError:
            print(f'Xử lý lỗi [{order['id']}]: Số tiền "{order['total']}" không hợp lệ! Bỏ qua đơn hàng.')
            
safe_process_invoice()