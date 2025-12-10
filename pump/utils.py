import math
from pump.roller import Roller
from pump.tube import Tube


def calculate_force_due_to_pressure(
    roller: Roller,
    tube: Tube,
    pressure_requirement: float,
) -> float:
    """Calculate the force exerted by a fluid in a tube due to a specified pressure requirement.

    Parameters:
    roller (Roller): The roller object containing its contact length.
    tube (Tube): The tube object containing its cross-sectional area.
    pressure_requirement (float): The required pressure in Pascals.

    Returns:
    float: The force in Newtons exerted by the fluid in the tube.
    """
    area = roller.contact_length * tube.inner_diameter
    force = pressure_requirement * area * 1e-6  # Convert mm^2 to m^2
    return force


def calculate_force_due_to_stiffness(tube: Tube, roller: Roller) -> float:
    """Calculate the force exerted by the tube due to its stiffness.

    Paremeters:
    tube (Tube): The tube object containing its Young's modulus and moment of inertia.
    roller (Roller): The roller object containing its contact length.

    returns:
    float: The force in Newtons exerted by the tube due to its stiffness.
    """
    return (
        3
        * tube.young_modulus
        * tube.inertia
        * roller.compression_depth
        / (roller.contact_length**3)
    )


def calculate_volume_per_revolution(
    number_of_rollers: int,
    roller: Roller,
    tube: Tube,
) -> float:
    """Calculate the volume of fluid moved per revolution of the pump.

    Parameters:
    number_of_rollers (int): The number of rollers in the pump.
    roller (Roller): The roller object containing its contact length.
    tube (Tube): The tube object containing its inner diameter.

    Returns:
    float: The volume in liters moved per revolution.
    """
    volume_per_revolution = (
        2 * math.pi * roller.length - number_of_rollers * roller.contact_length
    ) * tube.cross_sectional_area  # mm3
    volume_per_revolution *= 1e-6  # convert mm3 to l
    return volume_per_revolution
