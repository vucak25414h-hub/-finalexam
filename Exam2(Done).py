''' === Phân tích hiệu quả đầu tư === '''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Mã màu ANSI
RESET = "\033[0m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
MAGENTA = "\033[95m"
BLUE = "\033[94m"

# Hàm nhập số thực
def nhap_so(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("❌ Vui lòng nhập số hợp lệ. Nhập lại.")

# Nhập dữ liệu
n = int(input("Nhập số lượng cổ phiếu trong danh mục: "))
danh_muc = []

for i in range(1, n+1):
    print(f"\n--- Cổ phiếu {i} ---")
    ma_cp = input("Mã cổ phiếu: ").strip()
    weight = nhap_so("Tỷ trọng trong danh mục (0-1): ")
    ret = nhap_so("Lợi nhuận thực tế (%): ")
    beta = nhap_so("Beta (rủi ro): ")

    danh_muc.append({
        "ma_cp": ma_cp,
        "weight": weight,
        "return": ret,
        "beta": beta
    })

# Chuyển sang DataFrame
df = pd.DataFrame(danh_muc)

# Tính toán danh mục
portfolio_return = np.sum(df["weight"] * df["return"])
portfolio_beta = np.sum(df["weight"] * df["beta"])
total_weight = np.sum(df["weight"])

# Cài đặt độ rộng cột
col_weight = 10
col_return = 15
col_beta = 10
line_len = col_ma_cp + col_weight + col_return + col_beta + 9
line = "=" * line_len

# In bảng
print("\n" + line)
print(f"{CYAN}{'Mã CP':<{col_ma_cp}} | {'Tỷ trọng':>{col_weight}} | "
      f"{'Lợi nhuận (%)':>{col_return}} | {'Beta':>{col_beta}}{RESET}")
print(line)

for _, stock in df.iterrows():
    print(
        f"{CYAN}{stock['ma_cp']:<{col_ma_cp}}{RESET} | "
        f"{YELLOW}{stock['weight']:>{col_weight}.2f}{RESET} | "
        f"{GREEN}{stock['return']:>{col_return}.2f}{RESET} | "
        f"{MAGENTA}{stock['beta']:>{col_beta}.2f}{RESET}"
    )
    print("-" * line_len)

print(
    f"{BLUE}{'TỔNG DANH MỤC':<{col_ma_cp}}{RESET} | "
    f"{YELLOW}{total_weight:>{col_weight}.2f}{RESET} | "
    f"{GREEN}{portfolio_return:>{col_return}.2f}{RESET} | "
    f"{MAGENTA}{portfolio_beta:>{col_beta}.2f}{RESET}"
)
print(line)

# Đánh giá rủi ro
if portfolio_beta > 1.2:
    print(f"\nĐánh giá rủi ro: 📈 {MAGENTA}Danh mục tăng trưởng mạnh{RESET}")
else:
    print(f"\nĐánh giá rủi ro: 📊 {GREEN}Danh mục ổn định{RESET}")


# === BIỂU ĐỒ TỶ TRỌNG ===

plt.figure(figsize=(7, 7))
plt.pie(
    df["weight"], labels=df["ma_cp"],
    autopct="%1.1f%%"
)
plt.title("Tỷ trọng danh mục")
plt.show()


# === BIỂU ĐỒ BETA ===

plt.figure(figsize=(10, 5))
plt.bar(df["ma_cp"], df["beta"])
plt.axhline(1.0, linestyle="--")      # Beta thị trường
plt.axhline(portfolio_beta, color="red", linestyle="--")
plt.text(-0.2, portfolio_beta + 0.05, f"Beta danh mục = {portfolio_beta:.2f}")

plt.title("Rủi ro (Beta) của các cổ phiếu trong danh mục")
plt.ylabel("Beta")
plt.show()
