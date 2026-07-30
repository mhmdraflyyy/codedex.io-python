class City:
  def __init__(self,name,country,population,landmarks):
    self.name = name
    self.country = country
    self.population = population
    self.landmarks = landmarks

jakarta = City('Jakarta','Indonesia', 10000000, 'Monas')

print(vars(jakarta))