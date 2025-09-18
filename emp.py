class employee:
    loc="Bangalore"
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
    def getEmployeename(self):
        print(self.name)
    def getClassVariable(self):
        print(self.loc)
    def updateEmployeename(self,new_name):
        self.name=new_name
    def updateClassVariable(self,new_value):
        self.__class__.loc=new_value
        
emp1=employee('veera',101,3000)
emp1.getEmployeename()
emp2=employee('bhadra',102,4000)
emp1.updateEmployeename('reddy')
emp1.getEmployeename()
emp1.updateClassVariable('Hyderabad')
print(employee.loc)