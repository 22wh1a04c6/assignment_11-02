class Patient:
    hospitalname="rainbow"
    consultation=300
    room_charge=2000
    def __init__(self,name,age,disease,admitteddays):
        self.name=name
        self.age=age
        self.disease=disease
        self.admitteddays=admitteddays
        self.is_admitted=False
    def admit(self):
        if not self.is_admitted:
            self.is_admitted=True
            print("admitted successfully")
        else:
            print("already admitted")
    def discharge(self):
        if self.is_admitted:
            self.is_admitted=False
            print("Patient discharged")
        else:
            print("patient not admitted")
    def bill(self):
        if self.is_admitted:
            total_bill=(Patient.room_charge*self.admitteddays)+Patient.consultation
            print("Total bill:" ,total_bill)
        else:
            print("no bill")
    @classmethod
    def update_consultation(cls,new_consultation):
        if new_consultation>0:
            cls.consultation=new_consultation
            print("consultation fee updated")
        else:
            print("Invalid fee")
p1=Patient("sushma",21,"malaria",5)
p2=Patient("sunitha",30,"fever",10)

p1.admit()
p1.bill()
p1.discharge()
Patient.update_consultation(500)

p2.admit()
p2.bill()
