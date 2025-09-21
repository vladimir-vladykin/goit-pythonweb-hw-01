from abc import ABC, abstractmethod
import logging


class Vehicle(ABC):

    @abstractmethod
    def start_engine(self):
        pass


class Car(Vehicle):
    def __init__(self, make: str, model: str, spec: str):
        self.make = make
        self.model = model
        self.spec = spec

    def start_engine(self):
        logging.info(f"{self.make} {self.model} {self.spec}: Двигун запущено")


class Motorcycle(Vehicle):
    def __init__(self, make: str, model: str, spec: str):
        self.make = make
        self.model = model
        self.spec = spec

    def start_engine(self):
        logging.info(f"{self.make} {self.model} {self.spec}: Мотор заведено")


class VehicleFactory(ABC):

    @abstractmethod
    def create_car(self, make: str, model: str) -> Car:
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        pass


class USVehicleFactory(VehicleFactory):

    SPEC = "US Spec"

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, USVehicleFactory.SPEC)

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, USVehicleFactory.SPEC)


class EUVehicleFactory(VehicleFactory):

    SPEC = "EU Spec"

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, EUVehicleFactory.SPEC)

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, EUVehicleFactory.SPEC)


def main():
    logging.basicConfig(format="%(asctime)s %(message)s", level=logging.INFO)

    vehicle1 = USVehicleFactory().create_car("Toyota", "Corolla")
    vehicle1.start_engine()

    vehicle2 = EUVehicleFactory().create_motorcycle("Harley-Davidson", "Sportster")
    vehicle2.start_engine()


if __name__ == "__main__":
    main()
