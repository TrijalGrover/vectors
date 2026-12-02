import math

class vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        z = self.z + other.z
        return vector(x, y, z)

    def __sub__(self, other):
        return self + (-1 * other)

    def __str__(self):
        return "({} {} {})".format(self.x, self.y, self.z)

    def __mul__(self, scalar):
        x = self.x * scalar
        y = self.y * scalar
        z = self.z * scalar
        return vector(x, y, z)

    def __rmul__(self, scalar):
        return vector.__mul__(self, scalar)

    def magnitude(self):
        return math.sqrt(self.x * self.x + self.y * self.y + self.z * self.z)

    def unit(self):
        mg = self.magnitude()
        
        if mg == 0:
            print("No unit vector exists for a zero vector, division by zero.")
            return vector(0, 0, 0)
        
        x = self.x / mg
        y = self.y / mg
        z = self.z / mg
        return vector(x, y, z)

    def project(self, other, vectorized = False):
        magnitude_other = other.magnitude()
        if magnitude_other == 0:
            print("No projection exists for this pair of vectors, division by zero.")
            
            if not vectorized:
                return 0
            else:
                return vector(0, 0, 0)
        
        mg = self.dot(other) / magnitude_other
        if vectorized:
            return mg * other.unit()
        return mg

    def dot(self, other):
        return (self.x * other.x) + (self.y * other.y) + (self.z * other.z)

    def cross(self, other):
        x = self.y * other.z - self.z * other.y
        y = self.z * other.x - self.x * other.z
        z = self.x * other.y - self.y * other.x
        return vector(x, y, z)

    def isOrthogonalTo(self, other):
        return self.dot(other) == 0

    def getAngleWith(self, other):
        magnitude_other = other.magnitude()
        magnitude_self = self.magnitude()
        
        if magnitude_self == 0 or magnitude_other == 0:
            print("No angle exists for this pair of vectors, division by zero.")
            return 0
        
        return math.degrees(math.acos(self.dot(other) / (magnitude_self * magnitude_other)))

def fromDirectionCosines(xi, yj, zk, magnitude):
    magnitude = abs(magnitude)
    
    xi = math.radians(xi)
    yj = math.radians(yj)
    zk = math.radians(zk)

    x = math.cos(xi)
    y = math.cos(yj)
    z = math.cos(zk)

    if not math.isclose((x * x) + (y * y) + (z * z), 1):
        print("Invalid direction cosines.")
        return vector(0, 0, 0)
    return magnitude * vector(x, y, z)