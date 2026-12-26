# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

| Lượt | min_index | List sau lượt |
| ------ | --------- | --------------- |
| 0      | 75        | 99              |
| 1      | 99        | 99              |
| 2      | 99        | 99              |

## 2. Lỗi đổi list gốc

hình như là đoạn 


prices[i], prices[min_index] = prices[min_index], prices[i]

làm cho code gốc bị sai hiện nó đổi sai price nên sửa lại thì luồng sẽ là :
check xem min_index có khác gì không nếu không thì bắt đầu đặt biến temp cho là vị trí cần mini , nêu mini đó bằng với 1 số gì đó thì cần thay đổi vị trí cho nhau và cái số gì gì đó sẽ lên đầu còn mini chạy ra chỗ của số đó 

## 3. Lỗi với k âm

do

`    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))`

sửa lại là check trước khi chạy vòng

## 4. Lỗi khi k lớn hơn số món

lỗi k > số món là do 

```python
print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
```

nó ghi 10 và trước đó chưa có đoạn để số lượng có quá hay không .
đã sửa lại trước khi chạy vòng lặp

## 5. Số phép so sánh của k lượt

đặt thêm biến đếm number = 0 trước vòng lặp for i . sau để number đếm mỗi lần chạy qua nó trong vòng lặp j

## 6. Khi nào chạy k lượt

khi gọi hàm với k thì vòng lặp i sẽ chạy k lượt đó 

## 7. Bộ nhớ phụ

bộ nhớ phụ hiện tại là không gian nó đếm bn bộ nhớ nên o(1) 

min_index : o 1 hiện nó chỉ phụ trách lưu vị trí nhỏ nhất

vòng lặp i , j :  o 1 chỉ đếm vòng lặp 

number o(1) : 0 1 do đếm phép ss 


## 8. Bộ dữ liệu thử

| Dữ liệu   | Kết quả mong đợi | Kết quả sau khi sửa |
| ----------- | -------------------- | ---------------------- |
| list rỗng  | 0                    | []                     |
| k = 0       | 0                    | []                     |
| k âm       | 0                    | []                     |
| k > số mon | 6                    | [60, 80, 95, 120]      |
| giá trùng | 9                    | [50, 50, 80]           |
