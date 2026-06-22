class car:
  model = 3
  name = "BMW"

  def __init__(self):
      self.model = 3
      self.name = "BMW"

  def introduction(self):
      print("This is a car") 

  def details(self):
        print("The model of the car is", self.model)
        print("The name of the car is", self.name)

ob = car()
ob.introduction()
ob.details()