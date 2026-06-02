# biến total_point được khai báo là biến toàn cục vì đó là biến được khai báo đầu tiên và đứng ở trên cùng và ko nằm trong bất cứ hàm hay vòng lặp nào
#vì trong hàm đang có thêm một biến nữa bị trùng tên với total_point nên hệ thống sẽ hiểu nhầm rằng total_point là biến cục bộ chứ không phải toàn cục ban đầu
#không lỗi
#cách sửa một sử dụng lệnh global total_points nó sẽ hiểu là sửa biến toàn cục chứ không thêm một biến cục bộ mới
# dùng return để trả về tổng điểm đã cộng
# sửa code theo cách 2
# Hàm cộng điểm thưởng
def add_reward_points(Old_total_point,new_point):
    New_total_point = Old_total_point + new_point
    print(f'khách hàng được cộng thêm {new_point} điểm ')
    return New_total_point
# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points(100,50)
# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)