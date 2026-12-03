# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3)

| Tầng (years) | Giá trị trả về | Lãi được tính trên |
|---|---|---|
| 1 | `10600000` | `principal` (`10.000.000`) |
| 2 | `11200000` | `principal` (`10.000.000`) |
| 3 | `11800000` | `principal` (`10.000.000`) |

Lãi mỗi năm đang bị tính cố định trên số tiền gốc `principal` ban đầu (thành lãi đơn `600.000đ`/năm) thay vì tính trên số dư đầu năm đó.

Vì sao năm 1 vẫn đúng: Ở năm đầu tiên, chưa có tiền lãi của năm trước cộng dồn vào nên số dư đầu năm chính bằng `principal` (`10.000.000đ`).

## 2. Phần ghép đúng

```python
prev = balance_after(principal, rate, years - 1)
return prev + prev * rate // 100
```

Kiểm tra lại với `10.000.000đ`, lãi `6%/năm`, 3 năm:
- Năm 1: `10.000.000 + 10.000.000 * 6 // 100 = 10.600.000`
- Năm 2: `10.600.000 + 10.600.000 * 6 // 100 = 11.236.000`
- Năm 3: `11.236.000 + 11.236.000 * 6 // 100 = 11.910.160`

## 3. years = 0 và cơ sở đúng

Khi gọi với `years = 0`, điều kiện `years == 1` sai nên hàm gọi tiếp `balance_after(principal, rate, -1)`, rồi cứ lùi mãi sang `-2, -3...` cho tới khi tràn call stack và báo `RecursionError`.

Đầu vào hợp lệ nhỏ nhất là `0` năm, nên sửa cơ sở thành `if years == 0: return principal`.

## 4. Chạy tay history(10000000, 6, 2)

- Tầng `years = 0`: chạm cơ sở, trả về `[10000000]`.
- Tầng `years = 1`: lấy `[10000000].append(10600000)`. Vì `list.append()` sửa list tại chỗ và luôn trả về `None`, nên tầng `years = 1` trả về `None`.
- Tầng `years = 2`: nhận `None` từ tầng `1` rồi gọi `None.append(...)`, làm phát sinh lỗi `AttributeError: 'NoneType' object has no attribute 'append'`.

## 5. history sau khi sửa; số lời gọi

```python
def history(principal, rate, years):
    if years == 0:
        return [principal]
    prev = history(principal, rate, years - 1)
    last = prev[-1]
    prev.append(last + last * rate // 100)
    return prev
```

Bản sửa trên không gọi lại `balance_after` ở mỗi tầng, mà lấy luôn số dư năm trước ở cuối danh sách (`prev[-1]`) để tính số dư năm kế tiếp. Nhờ vậy với `years = n`, hàm chỉ cần `n` bước gọi đệ quy (tổng `n + 1` lời gọi `history` tính cả cơ sở `years = 0`). Nếu ở mỗi tầng lại gọi `balance_after(principal, rate, years)` thì sẽ tốn thêm `2 + 3 + ... + (n + 1) = n(n + 3) // 2` lời gọi `balance_after` nữa (tổng số lời gọi tăng lên bậc `O(n^2)`).

## 6. Làm tròn từng năm và làm tròn ở cuối

Theo quy định tự tái tục, cuối mỗi năm ngân hàng chốt lãi đã làm tròn xuống tới đồng rồi mới nhập vào gốc; phần lẻ chưa tới 1 đồng đã bị cắt bỏ nên không được sinh lãi ở năm sau. Nếu để cuối kỳ mới làm tròn một lần thì các phần lẻ của từng năm cộng dồn lại sẽ làm lệch số dư.

| Số tiền | Lãi suất | Số năm | Làm tròn từng năm | Làm tròn ở cuối |
|---|---|---|---|---|
| `10010` | `5%` | `2` | `11035` | `11036` |
