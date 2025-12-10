from pump.roller import Roller
from pump.tube import Tube, ShoreType
from pump.utils import (
    calculate_force_due_to_pressure,
    calculate_force_due_to_stiffness,
    calculate_volume_per_revolution,
)


class PeristalticPump:
    def __init__(
        self,
        pressure_requirement: float,
        flow_rate_requirement: float,
        number_of_rollers: int = 3,
        tube: Tube | None = None,
        roller: Roller | None = None
        
    ) -> None:
        """Initialize the PeristalticPump with requirements.

        Parameters:
        pressure_requirement (float): The required pressure in Pascals.
        flow_rate_requirement (float): The required flow rate in liters per second.
        number_of_rollers (int): The number of rollers in the pump. Default is 3.
        """
        self.pressure_requirement = pressure_requirement
        self.flow_rate_requirement = flow_rate_requirement
        self.number_of_rollers = number_of_rollers
        if not tube or not roller:
            print("Log: subcomponents are defaults")
            self._initialize_subcomponents()
        else:
            self.tube = tube
            self.roller = roller
        self._calculate_forces()
        self._calculate_angular_velocity()

    def _calculate_forces(self) -> None:
        f_p = calculate_force_due_to_pressure(
            self.roller, self.tube, self.pressure_requirement
        )
        f_s = calculate_force_due_to_stiffness(self.tube, self.roller)
        self.force_per_roller = f_p + f_s

    def _calculate_angular_velocity(self) -> None:
        volume_per_rev = calculate_volume_per_revolution(
            self.number_of_rollers, self.roller, self.tube
        )
        self.angular_velocity = self.flow_rate_requirement / volume_per_rev

    def _initialize_subcomponents(self) -> None:
        self.tube = Tube(4, 6, 52, ShoreType.D)
        self.roller = Roller(12, 40, 2)

    @property
    def required_torque(self) -> float:
        """Calculate the required torque for the pump operation.

        Returns:
        float: The required torque in Newton meters.
        """
        radius = self.roller.length * 1e-3
        torque = self.force_per_roller * radius * self.number_of_rollers
        return torque

    @property
    def required_power(self) -> float:
        """Calculate the required power for the pump operation.

        Returns:
        float: The required power in Watts.
        """
        return self.required_torque * self.angular_velocity

    def __repr__(self) -> str:
        return (
            f"PeristalticPump("
            f"pressure_requirement={self.pressure_requirement}, "
            f"flow_rate_requirement={self.flow_rate_requirement}, "
            f"number_of_rollers={self.number_of_rollers}, "
            f"roller={self.roller}, "
            f"tube={self.tube}, "
            f"force_per_roller={self.force_per_roller}, "
            f"angular_velocity={self.angular_velocity}"
            ")"
        )
