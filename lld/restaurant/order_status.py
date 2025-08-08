from enum import Enum

class Orderstatus(Enum):
    PENDING = "PENDING"
    PREPARING = "PREPARING"
    DELIVERED = "DELIVERED"
    CANNOT_PROCESS = "CANNOT_PROCESS"