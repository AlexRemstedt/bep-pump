from pump.pump import PeristalticPump


def main():
    pump = PeristalticPump(450000, 120e-6)
    for number_of_rollers in [2, 3, 4, 5, 6, 7, 8]:
        pump = PeristalticPump(
            pressure_requirement=450000,
            flow_rate_requirement=120e-6,
            number_of_rollers=number_of_rollers,
        )
        print(
            f"| {number_of_rollers} | {pump.required_torque:.2f} Nm | {pump.required_power:.2f} W |"
        )


if __name__ == "__main__":
    main()
