import math
from dataclasses import dataclass
from enum import Enum


class ShoreType(Enum):
    A = "A"
    D = "D"


@dataclass
class Tube:
    """Data class representing a roller in contact with a tube.

    Parameters:
    inner_diameter (float): The inner diameter of the tube in mm.
    outer_diameter (float): The outer diameter of the tube in mm.
    """

    inner_diameter: float
    outer_diameter: float
    shore_hardness: float
    shore_type: ShoreType

    @property
    def cross_sectional_area(self) -> float:
        """Calculate the cross-sectional area of the tube in mm2."""
        return math.pi * (self.inner_diameter / 2) ** 2  # mm2

    @property
    def inertia(self) -> float:
        """Calculate the moment of inertia of the tube's cross-section.

        Returns:
        float: The moment of inertia in mm^4.
        """
        r_outer = self.outer_diameter / 2
        r_inner = self.inner_diameter / 2
        inertia = (math.pi / 4) * (r_outer**4 - r_inner**4)
        return inertia

    @property
    def young_modulus(self) -> float:
        """Calculate the Young's modulus of the tube material based on shore hardness and type."""
        S = (
            self.shore_hardness + 50
            if self.shore_type == ShoreType.D
            else self.shore_hardness
        )
        log_10_E = 0.0235 * S - 0.6403  # Empirical formula
        return 10**log_10_E
