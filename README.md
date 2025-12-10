# Motor requirements calculation

To order a motor, sufficient for the peristaltic pump, we need to know the Power
and the torque requirements.
This document displays a calculation for these requirements.

## Calculation

### Predefined terms

The calculation starts with the requirements, set out in the PoA.

| Requirement | Value |
|---|---|
| Pressure | 4.5 bar |
| Flow rate | 120 $\mu$L/s |

Furthermore, we thought it to be preferred to make use of the current tubing
system due to UV and other mechanical requirements. This is the [Festo
PUN-6x1-BL](https://www.festo.com/us/en/a/159664/?tab=SUPPORT_PORTAL&documentTypeGroup=SOFTWARE&documentTypes=&supportPortalQ=).
The technical data shows this tubing to have a Shore Hardness D52 +/- 3.

### Determining necessary torque

The force exerted on to the tube by one pump arm is assumed to be composed due
to two factors; pressure and stiffness. Here the pressure is the amount of
pressure in the tube (i.e. 4.5 bar). The stiffness is the stiffness of the
tubing. First we will determine the force due to the pressure ($F_p$), then the
force due to the stiffness ($F_s$), to finally result in the total force
required ($F$).

#### Force due to pressure

The force due to the pressure is calculated as follows:

$$
F_p = p \cdot A_{contact}
$$

Where:

- $p :=$ pressure
- $A_{contact} :=$ The contact area

The contact area is calculated as follows. We assume the contact length $l_c$ is 12
mm, and the width is the tube inner radius $r_{t,i}$. This gives us
$$A_{contact} = l_c \cdot r_{t,i}$$

Plugging this into the formula for $F_p$, results in:

\begin{align}
F_p & = p \cdot A_{contact} \\
&= p \cdot l_c \cdot r_{t,i} \\
&= 0.45 \rm MPa \cdot 12 \rm mm \cdot 4 mm \\
&= 21.6 \rm N
\end{align}

#### Force due to stiffness

The force due to the stiffness of the tubing will be approached by modeling the
tube as a beam. The force required to compress a tube can be determined by the
following equation.

$$
F_s = \frac{3 EI \delta}{l_c^3}
$$

Where:

- $E :=$ is the Young's Modulus for the tube.
- $I :=$ is the second moment of area of the tube wall.
- $\delta :=$ is the deflection, aka the compression depth (= 2mm).
- $l_c :=$ is the contact length between the roller and the tube (same as
  before)

We estimate E based on the tube's Shore Hardness. [The wikipedia page](https://en.wikipedia.org/wiki/Shore_durometer#cite_note-Qi-10)
displays a formula which correlates the Shore hardness ($D$) to the young's Modulus:
$$
\log_{10} E = 0.0235 S - 0.6403, \quad
 S = \begin{cases}
  S_\text{A} & \text{for}~20 < S_A < 80, \\
  S_\text{D} + 50 & \text{for}~30 < S_D < 85,
 \end{cases}
$$
If we fill in $S_D = 52$ for this equation, we get $E=57.11 \rm MPa$

The second moment of area for a tube is calculated can be found by:
$$
I = \frac{\pi \cdot (d_o^4 - d_i^4)}{64} \approx 51 \rm mm^4
$$

This results in the following for the total force due to stiffness:

$$
F_s = \frac{3 \cdot 57.11 \rm MPa \cdot 51 \rm mm^4 \cdot 2 \rm mm}{(12 \rm
mm)^3} \approx 10.1 \rm N
$$

#### Total Force

The total force required per roller is now simply the sum of the two forces:

$$
F = F_p + F_s = 21.6 \rm N + 10.1 \rm N = 31.7 \rm N
$$

#### Torque per arm calculation

Now that we know the force required per roller, we can calculate the torque
easily by multiplying the force by the radius of the roller.

$$
T_{roller} = F \cdot r_{roller} = 31.7 \rm N \cdot 40 \rm mm = 1.268 Nm
$$

### Required power

Now we will calculate the required power. The power is calculated by multiplying
the total torque by the angular velocity. The angular velocity depends on the flow rate
as described above.

\begin{align}
P &= T_{total} \cdot \omega \\
P &= n T_{roller} \cdot \omega
\end{align}

#### Volume per rotation per roller

The volume displaced per roller
($V_{roller}$) is
$$
V_{roller} = \left(\frac{s_{roller}}{n} - l_c\right) \cdot A_{tube}
$$

Where:

- $s_{roller} :=$ the path length of one roller in meters.
- $n :=$ number of rollers.
- $A_{tube} = \pi r_{tube}^2 :=$ cross sectional area of the tube in $\rm m^2$.

The path length of one roller, assuming a full rotation is a full circle, is
$s_{roller}=2 \pi r_{roller}$.

This results in the total volume per rotation ($V_{rot}$) being:

\begin{align}
V_{rot} &= n V_{roller}\\
 &= \left(s_{roller} - n l_c \right) \cdot A_{tube}\\
 &= \left(2 \pi r_{roller} - n l_c \right) \cdot A_{tube}
\end{align}

#### Angular velocity calculation

Now to calculate the angular velocity based on the flow rate ($Q$), we do:
\begin{align}
\omega &= \frac{Q}{V_{rot}} \\
 &= \frac{Q}{\left(2 \pi r_{roller} - n l_c \right) \cdot A_{tube}}
\end{align}

Filling the parameters gives us the following power requirement for 3 rollers:
$$
\omega = \frac{120 \rm \mu L / s}{(\it \pi  \rm 0.04 m - 3 \cdot 0.012 \rm m) \cdot \pi 0.002^2 \rm m^2} \approx 0.042 \rm rad/s
$$

This results in the following power requirement:

$$
P = n T \cdot \omega = 3 \cdot 1.268 \rm Nm \cdot 0.042 \rm rad/s \approx 0.17 W
$$

## Results per number of rollers
It is also interesting to see how the number of rollers affects the total torque
and power

|Number of rollers|Total Torque (Nm)|Power (W)|
|---|---|---|
| 2 | 2.54 Nm | 0.11 W |
| 3 | 3.81 Nm | 0.17 W |
| 4 | 5.08 Nm | 0.24 W |
| 5 | 6.34 Nm | 0.32 W |
| 6 | 7.61 Nm | 0.41 W |

