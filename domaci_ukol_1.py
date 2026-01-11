from dataclasses import dataclass 
from math import ceil 

@dataclass(frozen=True) 
class Locality: 
    name: str
    locality_coefficient: float 

class Property: 
    def __init__(self, locality: Locality) -> None: 
        self.locality = locality 

class Estate(Property): 
    ESTATE_TYPE_COEFFICIENTS = { 
        "land": 0.85, 
        "building site": 9, 
        "forrest": 0.35, 
        "garden": 2, 
    } 

    def __init__(self, locality: Locality, estate_type: str, area: float) -> None: 
        super().__init__(locality) 
        if estate_type not in self.ESTATE_TYPE_COEFFICIENTS: 
            raise ValueError("Neplatný typ pozemku.") 
        if area < 0: 
            raise ValueError("Plocha nemůže být záporná.") 
        self.estate_type = estate_type 
        self.area = area 

    def calculate_tax(self) -> int: 
        tax = ( self.area * self.ESTATE_TYPE_COEFFICIENTS[self.estate_type] * self.locality.locality_coefficient ) 
        return ceil(tax) 

class Residence(Property): 
    def __init__(self, locality: Locality, area: float, commercial: bool) -> None: 
        super().__init__(locality) 
        if area < 0: raise ValueError("Plocha nemůže být záporná.") 
        self.area = area
        self.commercial = commercial

    def calculate_tax(self) -> int:
        tax = self.area * self.locality.locality_coefficient * 15
        if self.commercial:
            tax *= 2
        return ceil(tax)

manetin = Locality("Manětín", 0.8)
brno = Locality("Brno", 3)
estate_land = Estate(manetin, "land", 900)
house = Residence(manetin, 120, False)
office = Residence(brno, 90, True)
print(estate_land.calculate_tax())
print(house.calculate_tax())
print(office.calculate_tax())