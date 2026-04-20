from student import Student


student1 = Student("Theo", "Musilli", "02493429", 20)
print(student1)

student1.greeting()

energy_level = student1.get_energy_level()
student1.take_exam()
energy_level = student1.get_energy_level()
print(energy_level)