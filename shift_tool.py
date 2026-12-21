# 班表計算小工具
# 時數薪水核算，時薪200

def calculate_pay(hours, wage=200, holiday_hours=0):
    return hours * wage + holiday_hours * wage

if __name__ == "__main__":
    print(calculate_pay(108.5, 200, 8))
