bill = int(input('Nhập vào số tiền ban đầu : '))
disconut_bill = 0 
if bill < 0:
    print('Bạn đã nhập sai ,phải nhập số lớn hơn 0')
    exit() 
if bill > 500000 :
    disconut_bill = bill * 0.1

print('--- HOÁ ĐƠN THANH TOÁN RIKKEI STORE ---')
print('Số tiền được giảm giá: ',disconut_bill,'VND')
print('Tổng tiền khách phải trả: ',bill - disconut_bill,'VND')



total_invoice = int(input("nhập số tiền ban đầu: "))
if(total_invoice >= 500000):
    discount_price = total_invoice