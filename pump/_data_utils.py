import pandas as pd
from pump.pump import PeristalticPump
from pump.tube import Tube
from pump.roller import Roller


def create_pump_df(
    pump_name: str, 
    measured: bool = False,
    tube: Tube | None = None,
    roller: Roller | None = None,
    roller_range: list[int] | None = None, 
    columns: list[str] | None = None,
) -> pd.DataFrame:

    pressure_requirement = 4.5e5  # Pa
    flowrate_requirement = 120e-6  # L/s
    
    if not roller_range:
        roller_range = list(range(2, 9))

    if not columns:
        columns = [
            "n",
            "power",
            "ang_velocity",
            "torque",
            "measured",
            "pump",
        ]
    
    data = []
    for n in roller_range:
        pump = PeristalticPump(
            pressure_requirement=pressure_requirement,
            flow_rate_requirement=flowrate_requirement,
            number_of_rollers=n,
            tube=tube,
            roller=roller
        )
        data.append([n, pump.required_power, pump.angular_velocity, pump.required_torque, measured, pump_name])

    return pd.DataFrame(data, columns=columns)