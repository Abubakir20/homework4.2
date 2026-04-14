class Employee:
    def __init__(self, name: str, id: str, hours_rate: int = 20):
        self.name = name
        self.id = id
        self.h_r = hours_rate
        self.hours = []
        print(f"""Yangi ishchi qo'shildi:
Name: {self.name}
Id: {self.id}
Hours rate: ${self.h_r}
Ish saoti 0 ga teng""")
        
    def log_hours(self, hour: int):
        if 0 < hour <= 24:
            self.hours.append(hour)
            return True
        return False
        
    def total_hours(self):
        return sum(self.hours)

    def calculate_salary(self):
        return self.total_hours() * self.h_r
    
    def clear(self):
        self.hours = []
        print("\nTozalandi!")
    

e1 = Employee(input("Name: "), input("Id: "))
print(e1.log_hours(int(input("\nBugun necha soat ishladingiz: "))))
print(e1.log_hours(int(input("\nBugun necha soat ishladingiz: "))))
print(e1.log_hours(int(input("\nBugun necha soat ishladingiz: "))))
print(e1.log_hours(int(input("\nBugun necha soat ishladingiz: "))))
print("\nHours:",e1.total_hours())
print("Salary: $",e1.calculate_salary(), sep = "")
e1.clear()
print("\nHours:",e1.total_hours())
print("Salary: $",e1.calculate_salary(), sep = "")