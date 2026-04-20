from car import Car

car1 = Car("red", "4_cylinder", 50, 15000)

car1.drive
gas = car1.get_gas_tank()
ode = car1.get_odometer()

print(gas, ode)