from dataclasses import dataclass


@dataclass
class Roller:
    """Data class representing a roller in contact with a tube.

    Parameters:
    contact_length (float): The length of the roller in contact with the tube in mm.
    length (float): The total length of the roller in mm.
    compression_depth (float): The depth of compression of the tube by the roller in mm.
    """

    contact_length: float
    length: float
    compression_depth: float
