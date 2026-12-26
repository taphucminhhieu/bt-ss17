def cheapest_k(prices, k):
    number = 0
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy k lượt Selection sort (không cần xếp hết list): sau k lượt, k giá thấp nhất ở đầu.
    # chekc lỗi k âm
    if k < 0:
        k = 0

    # check số lượng vượt quá ko đc ấy
    if k > len(prices):
        k = len(prices)

    for i in range(k):
        min_index = i
        for j in range(i + 1, len(prices)):
            # đếm k
            number += 1
            if prices[j] < prices[min_index]:
                min_index = j
        # sai tại gì gì đó ở pricé
        # đổi chỗ
        if min_index != i:
            temp = prices[i]
            prices[i] = prices[min_index]
            prices[min_index] = temp
# thêm
    print("Số phép so sánh:", number)
    return prices[:k]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))

# Trường hợp 1: List rỗng
    print("\nTrường hợp 1: List rỗng")
    prices = []
    print("Kết quả:", cheapest_k(prices, 3))

    # Trường hợp 2: k = 0
    print("\nTrường hợp 2: k = 0")
    prices = [259, 99, 149, 389]
    print("Kết quả:", cheapest_k(prices, 0))

    # Trường hợp 3: k âm
    print("\nTrường hợp 3: k âm")
    prices = [259, 99, 149, 389]
    print("Kết quả:", cheapest_k(prices, -2))

    # Trường hợp 4: k lớn hơn số món
    print("\nTrường hợp 4: k lớn hơn số món")
    prices = [120, 80, 95, 60]
    print("Kết quả:", cheapest_k(prices, 10))

    # Trường hợp 5: Giá trùng nhau
    print("\nTrường hợp 5: Giá trùng nhau")
    prices = [100, 50, 100, 50, 80]
    print("Kết quả:", cheapest_k(prices, 3))
