class Apartment: 
    def __init__ (self, location, size, bedrooms, rent): 
        self.location = location.upper()
        self.size = size
        self.bedrooms = bedrooms 
        self.rent = rent 

    def __gt__(self, rhs): 
        if self.location != rhs.location:
            return self.location > rhs.location
        if self.size != rhs.size: 
            return self.size > rhs.size
        if self.bedrooms != rhs.bedrooms: 
            return self.bedrooms > rhs.bedrooms 
        return self.rent >rhs.rent 
    
    def __lt__(self, rhs): 
        if self.location != rhs.location:
            return self.location < rhs.location
        if self.size != rhs.size: 
            return self.size < rhs.size
        if self.bedrooms != rhs.bedrooms: 
            return self.bedrooms < rhs.bedrooms 
        return self.rent < rhs.rent 
    
    def __eq__(self, rhs): 
        if self.location != rhs.location: 
            return False
        if self.size != rhs.size: 
            return False
        if self.bedrooms != rhs.bedrooms: 
            return False
        if self.rent != rhs.rent: 
            return False 
        return True 

    def __str__(self): 
        return f"Location: {self.location}, Size: {self.size} sqft, Bedrooms: {self.bedrooms}, Rent: ${self.rent}"
