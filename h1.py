class Student:
    def __init__(self, name: str, student_id: str):
        self.name = name
        self.st_id = student_id
        self.lst = []
        print(f"""\nYangi talaba yararildi:
Name: {self.name}
Id: {self.st_id}
Boshlang'ich baholar ro'yhati bo'sh!""")
        
    def add_score(self, score: int):
        if 0 < score <= 100:
            self.lst.append(score)
            print(f"{score} bahosi qo'shildi!")
        else:
            print("Xato baho!")

    def avg(self):
        self.avg = sum(self.lst) / len(self.lst)
        print(self.avg)
    
    def get_status(self):
        if 90 <= self.avg <= 100:
            print("Alo!")
        elif 80 <= self.avg <= 89:
            print("Yaxshi)")
        elif 70 <= self.avg <=79:
            print("QOniqarli...")
        else:
            print("Qoniqarsiz(")
        
        

st = Student(input("Name: "), input("Id: "))
st.add_score(int(input("\nBaho kiriting: ")))
st.add_score(int(input("Baho kiriting: ")))
st.add_score(int(input("Baho kiriting: ")))
st.avg()
st.get_status()