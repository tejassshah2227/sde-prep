from enum import Enum


class Orderstatus(Enum):
    PREPARING = "PREPARING"
    PENDING = "PENDING"
    DELIVERED = "DELIVERED"
    CANNOT_DELIVER = "CANNOT_DELIVER"