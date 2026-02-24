class HotelFloor:
    def __init__(self, name, total, occupied = 0):
        self._name = name
        self.total = total
        self.occupied = occupied 

    @property
    def name(self):
        return self._name

    @property
    def total(self):
        return self._total
    
    @total.setter
    def total(self, value):
        if value < 1:
            raise ValueError("Total Rooms must be at least 1")
        self._total = value

    @property
    def occupied(self):
        return self._occupied
    
    @occupied.setter
    def occupied(self, value):
        if value  < 0:
            raise ValueError("Occupied rooms cannot be a negative")
        if value > self.total:
            raise ValueError("Occupied rooms cannot exceed total rooms")
        self._occupied = value

    @property
    def vacant_rooms(self):
        return self.total - self.occupied
    
    @property
    def occupancy_rate(self):
        return round(float((self.occupied/self.total * 100)), 1)
    
    def check_in(self, rooms):
        if rooms <= 0:
            raise ValueError(" Number of rooms must be positive")
        if rooms > (self.total - self.occupied):
            raise ValueError("Not Enough Vacant rooms")
        self.occupied += rooms

    def check_out(self, rooms):
        if rooms <= 0:
            raise ValueError(" Number of rooms must be positive")
        if rooms >  self.occupied:
            raise ValueError("Cannot checkout more than occupied")
        self.occupied -= rooms


f = HotelFloor("Floor 3", 40)
print(f.name, f.vacant_rooms, f.occupancy_rate)

f.check_in(25)
print(f.occupied, f.occupancy_rate)

f.check_out(10)
print(f.vacant_rooms)

try:
    f.check_in(30)
except ValueError as e:
    print(e)

try:
    f.name = "X"
except AttributeError:
    print("Cannot change floor name")


        

