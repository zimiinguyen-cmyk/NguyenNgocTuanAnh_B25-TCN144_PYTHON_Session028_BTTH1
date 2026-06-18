from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, employee_code, full_name):
        self.employee_code = employee_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    def add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.__working_hours += hours

    @staticmethod
    def validate_employee_code(employee_code):
        return employee_code.startswith("RKE") and len(employee_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours


class Lecturer(BaseEmployee):
    def __init__(self, employee_code, full_name):
        super().__init__(employee_code, full_name)
        self.teaching_slots = 0
        self.kpi = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self.add_working_hours(2)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.kpi = progress

    def calculate_salary(self):
        return self.working_hours * self.base_salary_rate + self.teaching_slots * 500000

    def display_info(self):
        print(f"{self.employee_code} | {self.full_name} | Lecturer | "
              f"Hours: {self.working_hours} | Slots: {self.teaching_slots}")


class AdmissionStaff(BaseEmployee):
    def __init__(self, employee_code, full_name):
        super().__init__(employee_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def update_kpi(self, revenue):
        if revenue <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += revenue

    def calculate_salary(self):
        return self.working_hours * self.base_salary_rate + self.revenue_generated * 0.05

    def display_info(self):
        print(f"{self.employee_code} | {self.full_name} | Admission Staff | Hours: {self.working_hours} | Revenue: {self.revenue_generated:,.0f}")

class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, employee_code, full_name):
        super().__init__(employee_code, full_name)
        self.revenue_generated = 0

    def update_kpi(self, revenue):
        if revenue <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += revenue

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
            + self.revenue_generated * 0.05
        )

    def display_info(self):
        print(f"{self.employee_code} | {self.full_name} | Hybrid Manager | "
              f"Hours: {self.working_hours} | Slots: {self.teaching_slots} | "
              f"Revenue: {self.revenue_generated:,.0f}")

class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[VCB] Đã giải ngân {amount:,.0f} VND cho {employee.employee_code}")

class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[TCB] Đã giải ngân {amount:,.0f} VND cho {employee.employee_code}")

def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
        print("Xác thực Duck Typing thành công!")
    except AttributeError:
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ")


employees = []

def recruit_employee():
    print("1. Lecturer")
    print("2. Admission Staff")
    print("3. Hybrid Manager")

    emp_type = input("Chọn loại nhân sự: ")

    employee_code = input("Nhập mã nhân sự: ")

    if not BaseEmployee.validate_employee_code(employee_code):
        print("Mã nhân sự không hợp lệ!")
        return

    full_name = input("Nhập họ tên: ")

    match emp_type:
        case "1":
            employee = Lecturer(employee_code, full_name)
        case "2":
            employee = AdmissionStaff(employee_code, full_name)
        case "3":
            employee = HybridManager(employee_code, full_name)
        case _:
            print("Loại nhân sự không hợp lệ!")
            return

    employees.append(employee)
    print("Tuyển dụng thành công!")

def display_employees():
    print("--- DANH SÁCH NHÂN SỰ ---")
    for employee in employees:
        employee.display_info()

def display_salaries():
    print("--- BẢNG LƯƠNG ---")
    for employee in employees:
        print(f"{employee.employee_code} | {employee.full_name} | "
              f"{employee.calculate_salary():,.0f} VND")


def show_mro():
    if not employees:
        print("Chưa có nhân sự.")
        return

    employee = employees[-1]

    print("MRO:")
    for cls in employee.__class__.mro():
        print(cls.__name__)

def compare_employees():
    if len(employees) < 2:
        print("Cần ít nhất 2 nhân sự.")
        return
    employee1 = employees[0]
    employee2 = employees[1]
    print(f"Tổng giờ làm việc: {employee1 + employee2}")
    if employee1 < employee2:
        print(f"{employee1.full_name} có ít giờ hơn {employee2.full_name}")
    else:
        print(f"{employee1.full_name} có nhiều hoặc bằng giờ {employee2.full_name}")

def payroll():
    if not employees:
        print("Chưa có nhân sự.")
        return
    employee = employees[0]
    amount = employee.calculate_salary()
    print("1. Vietcombank")
    print("2. Techcombank")
    choice = input("Chọn ngân hàng: ")
    match choice:
        case "1":
            service = VietcombankCorporateService()
        case "2":
            service = TechcombankCorporateService()
        case _:
            print("Lựa chọn không hợp lệ!")
            return
    execute_payroll(service, employee, amount)

def main():
    while True:
        choice = input("""
===== RIKKEI EDUCATION HR SIMULATOR =====
1. Tuyển dụng nhân sự
2. Xem danh sách nhân sự
3. Tính lương
4. Kiểm tra MRO
5. Operator Overloading
6. Giải ngân lương
7. Thoát
=========================================
Chọn chức năng: """)

        match choice:
            case "1":
                recruit_employee()
            case "2":
                display_employees()
            case "3":
                display_salaries()
            case "4":
                show_mro()
            case "5":
                compare_employees()
            case "6":
                payroll()
            case "7":
                print("Cảm ơn đã sử dụng chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
if __name__ == "__main__":
    main()