#!/usr/bin/env python
# coding: utf-8

# In[ ]:


class Employee:
    def __init__(self, name, year, dependents):
        self.name = name
        self.year = year
        self.dependents = dependents
        self.income_by_month = [0]*12
        self.tax_by_month = [0]*12

# Hằng số miễn trừ
PERSONAL_DEDUCTION = 11000000  # VNĐ/tháng
DEPENDENT_DEDUCTION = 4400000  # VNĐ/người/tháng

# Bảng thuế luỹ tiến
TAX_BRACKETS = [
    (5000000, 0.05),
    (10000000, 0.10),
    (18000000, 0.15),
    (32000000, 0.20),
    (52000000, 0.25),
    (80000000, 0.30),
    (float('inf'), 0.35)
]

def calculate_monthly_tax(income, dependents):
    taxable = max(0, income - PERSONAL_DEDUCTION - DEPENDENT_DEDUCTION * dependents)
    tax = 0
    prev_limit = 0
    for limit, rate in TAX_BRACKETS:
        if taxable > limit:
            tax += (limit - prev_limit) * rate
            prev_limit = limit
        else:
            tax += (taxable - prev_limit) * rate
            break
    return tax

def input_income(emp):
    print("\n=== Nhập thu nhập từng tháng ===")
    for month in range(12):
        try:
            income = float(input(f"Nhập thu nhập tháng {month+1} (VNĐ): "))
        except:
            income = 0
        emp.income_by_month[month] = income
        emp.tax_by_month[month] = calculate_monthly_tax(income, emp.dependents)
    print("Nhập thu nhập xong!")

def print_tax_report(emp):
    print(f"\n=== Bảng quyết toán thuế năm {emp.year} cho {emp.name} ===")
    print(f"Số người phụ thuộc: {emp.dependents}")
    print("-"*40)
    print(f"{'Tháng':<6}{'Thu nhập':>15}{'Thuế TNCN':>15}")
    print("-"*40)

    total_income = 0
    total_tax = 0

    for i in range(12):
        income = emp.income_by_month[i]
        tax = emp.tax_by_month[i]
        print(f"{i+1:<6}{income:>15,.0f}{tax:>15,.0f}")
        total_income += income
        total_tax += tax

    print("-"*40)
    print(f"{'Tổng':<6}{total_income:>15,.0f}{total_tax:>15,.0f}")
    print(f"Thuế tạm nộp: {total_tax:,.0f} VNĐ")
    print(f"Thuế thực tế: {total_tax:,.0f} VNĐ")
    print(f"Tiền thuế nhận lại: 0 VNĐ")

def main():
    emp = None
    while True:
        print("\n=== MENU TÍNH THUẾ TNCN ===")
        print("1. Nhập thông tin người lao động")
        print("2. Nhập thu nhập từng tháng")
        print("3. In báo cáo thuế")
        print("0. Thoát")
        choice = input("Chọn chức năng: ")

        if choice == "1":
            name = input("Nhập tên người lao động: ")
            year = int(input("Nhập năm tính thuế: "))
            dependents = int(input("Nhập số người phụ thuộc: "))
            emp = Employee(name, year, dependents)
            print("Thông tin đã lưu!")

        elif choice == "2":
            if emp is None:
                print("Vui lòng nhập thông tin người lao động trước!")
            else:
                input_income(emp)

        elif choice == "3":
            if emp is None:
                print("Vui lòng nhập thông tin người lao động trước!")
            else:
                print_tax_report(emp)

        elif choice == "0":
            print("Thoát chương trình. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")

if __name__ == "__main__":
    main()


# In[ ]:




