
"""Các chức năng giảm giá cho gian hàng Shopee."""


def discounted_price(price, percent):
    """Tính giá sau giảm, làm tròn xuống nghìn đồng và đảm bảo giá sàn."""
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    # Chỉ dùng phép tính số nguyên, không tạo số thực.
    price_after_discount = price * (100 - percent) // 100

    # Làm tròn xuống đến nghìn đồng.
    price_after_discount = price_after_discount // 1000 * 1000

    # Giá sau giảm không được thấp hơn 1.000 đồng.
    if price_after_discount < 1000:
        price_after_discount = 1000

    return price_after_discount


def apply_discount_in_place(prices, percent):
    """Giảm giá trực tiếp trên list ban đầu, không tạo list mới."""
    # Kiểm tra trước khi sửa list để tránh giảm được một phần rồi mới báo lỗi.
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    # Duyệt và cập nhật trực tiếp từng phần tử.
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)

    # Không có return nên mặc định trả về None.


def discounted_copy(prices, percent):
    """Tạo list mới chứa giá sau giảm, giữ nguyên list ban đầu."""
    result = []

    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    """Tính tổng giá sau giảm mà không tạo list mới."""
    total = 0

    for price in prices:
        total += discounted_price(price, percent)

    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)

    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))

    result = apply_discount_in_place(prices, 15)
    print("Áp dụng tại chỗ trả về:", result)
    print("Giá sau khi áp dụng:", prices)

    empty_prices = []
    apply_discount_in_place(empty_prices, 15)
    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))

    try:
        discounted_price(259000, 95)
    except ValueError as error:
        print("Giảm 95%:", error)