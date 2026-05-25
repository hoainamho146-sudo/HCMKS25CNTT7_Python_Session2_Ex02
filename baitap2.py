# Phân tích lỗi
# Do cần so sánh 2 điều kiện đồng thời mà đoạn code trên đề lại dùng toán tử so sánh or(chỉ cần 1 điều kiện đúng sẽ chạy khối lệnh đó) thì không phù hợp
# Nên dùng and ở đoạn code này
# Sự khác biệt giữa toán tử and và or
# and: tất cả điều kiện đều đúng
# or: chỉ cần một điều kiện đúng

# Sửa lỗi
print("--- BLOOD DONOR SCREENING SYSTEM ---")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE - Donor meets all requirements.")
else:
    print("Result: NOT ELIGIBLE")
    if donor_age < 18:
        print("- Reason: Donor is under 18 years old.")
    if donor_weight < 50:
        print("- Reason: Donor weight is below 50 kg.")