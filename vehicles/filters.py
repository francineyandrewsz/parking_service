from dj_rql.filter_cls import AutoRQLFilterClass

from vehicles.models import vehicleType, Vehicle


class VehicleTypeFilterClass(AutoRQLFilterClass):
    MODEL = vehicleType


class VehicleFilterClass(AutoRQLFilterClass):
    MODEL = Vehicle
    