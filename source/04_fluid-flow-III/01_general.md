-----
title:  A) Pipe Frictional Losses
tabtitle: Pipe Frictional Losses | HI Data Tool 
date: December 1st, 2026
description: Calculate pipe friction loss using the Colebrook equation, which uses the Darcy Weisbach friction factor, relative roughness, reynolds number and moody diagram.
-----

## Fluid Flow – Pipe Frictional Losses 

A <a href="/tools/frictional-losses.html" target="_blank">Frictional Loss Calculator</a> is available to determine the pipe frictional losses according to the methodology outlined in this section.

### Pipe Friction (Major Losses)

The resistance to the incompressible flow of any fluid (head loss) in any pipe may be computed from Equation 3.A.1:

<div class="equation-label" >(Eq. 3.A.1)</div>
=+=
$$ h_f = f · {L \over D} · {v^2 \over 2·g} $$ 
=+=

where:

- h<sub>f</sub> = Frictional resistance (head loss) in <units us = "feet of fluid" metric = "meters of fluid"/>
- L = Length of pipe in <units us = "feet" metric = "meters"/>
- D = Average internal diameter of pipe in <units us = "feet" metric = "meters"/>
- v = Average velocity in pipe in <units us = "feet/second" metric = "meters/second"/>
- g = Acceleration due to gravity <units us = "in feet/second/second. Hereafter, the value 32.2 ft/s^2^ for sea level and 45 degrees latitude will be used." metric = "in meters/second/second. Hereafter, the value 9.81 m/s^2^ for sea level and 45 degrees latitude will be used."/>
- *f* = Friction factor

The Colebrook Equation (Eq. 3.A.2) offers a reliable means for computing the **Darcy-Weisbach friction factor (*f*)** to be used in Equation 3.A.1.

<div class="equation-label" >(Eq. 3.A.2)</div>
=+=
$$ {1 \over \sqrt f} = -2 × \log_{10}({\epsilon \over {3.7·D}} + {2.51 \over Re · \sqrt f}) $$
=+=

where:

- ε = absolute roughness, <units us = "ft" metric = "mm"/>
- Re = Reynolds number for fluid flow

Another common form, which can be solved without iteration, is shown in Equation 3.A.3.

<div class="equation-label" >(Eq. 3.A.3)</div>
=+=
$$ {1 \over \sqrt f} = -2 × \log_{10}({\epsilon/D \over 3.7} + {5.74 \over Re^{0.9}}) $$
=+=

### Reynolds Number

The **Reynolds number** (Re) is a non-dimensional ratio of inertial forces to viscous forces and is used to help scale data over a range of pipe sizes,
fluid properties, and flow conditions. It is used as the basis for the Moody Diagram to determine friction factors and pressure/head losses.

The Reynolds number is defined as: 

<div class="equation-label" >(Eq. 3.A.4)</div>
=+=
$$ Re = {ρ·v·D \over μ} = {v·D \over 𝜈} = {Q·D \over {𝜈·A}} $$
=+=

where, for cylindrical pipes:

- ρ is fluid density in <units us = "lbm/ft^3 " metric = "kg/m^3"/>
- v is fluid velocity in <units us = "ft/s" metric = "m/s"/>
- D is pipe inner diameter in <units us = "feet" metric = "meters"/>
- μ is dynamic viscosity in <units us = "lbf·s/ft^2" metric = "kg/(m·s)"/>
- 𝜈 is kinematic viscosity in <units us = "ft^2^/s" metric = "m^2^/s"/>
- Q is volumetric flow rate in <units us = "ft^3^/s" metric = "m^3^/s"/>
- A is pipe cross-sectional area in <units us = "ft^2 " metric = "m^2"/>

At Reynolds numbers less than about 2000, the flow tends to be laminar where it is traveling in a smooth, orderly manner with little mixing. At Reynolds numbers higher than about 4000, the flow is considered turbulent, with eddies forming and irregular motion.

### Pipe Roughness

**Pipe roughness** (ε) varies with pipe material, age, usage, fluid transport and lining. Table 3.A.1 gives example values for some clean materials.

=^=
title: Pump Piping – Practices to Improve Reliability and Operation – Recorded Webinar Series 
description: Learn the requirements for pump piping design per the requirements in ANSI/HI 9.6.6.  Inlet and outlet piping requirements and case studies. Wet well connections, modeling, parallel pump piping, pump station retrofit piping and more. 
image: /images/recordedwebinar.png
url: https://training.pumps.org/products/pump-piping-for-rotodynamic-pumps-2-part-recorded-webinar-series
price: 130.00
hide_price: true
=^=

=|=
title: Roughness Values
data-us: pipe-roughness-ft.csv
data-metric: pipe-roughness-mm.csv
scrolling: false
=|=
<div class="table-label">Tbl. 3.A.1 - Typical absolute roughness values for select materials</div>

Determining the frictional roughness of old pipes is beyond this tutorial. Increases in roughness with age depend on the particular chemical properties of the fluid and the metal with which they are in contact. Prior experience or testing should be used to determine an accurate value. For commercial installations, 15 percent should be added to the values shown above.

### Friction Factor Diagrams

As previously stated, the resistance to the incompressible flow of any fluid (head loss) in any pipe may be computed from equation 3.A.1.

Values of (*f*) may be obtained directly from Fig. 3.A.1 based on the Reynolds Number (Re) and Relative Roughness (ε/D) of the pipe. Values of (ε) may be obtained from the Roughness Values in Table 3.A.1 where the pipe is new clean asphalt-dipped cast iron, new clean commercial steel or wrought iron, or other materials as shown. There will be probable variations in (ε) for these materials.

If the Reynolds Number is less than 2000, the flow is laminar and the friction factor for any fluid in any pipe is given by the equation 3.A.5.

<div class="equation-label" >(Eq. 3.A.5)</div>
=+=
$$ f = {64 \over Re}$$
=+=

### Moody Diagram [1]
If the Reynolds Number is above 4000, the flow will usually be turbulent, and the **Moody Diagram** pictured below can be used to determine the friction factor. The range Re = 2000–4000 is called the critical zone in which the flow may be highly unstable and the friction factor indeterminate.

![](./images/moody-diagram-2.png#center "")
<div class="figure-label">Fig. 3.A.1 - Moody diagram for friction factor as a function of relative roughness and Reynolds number</div>

### Kinematic Viscosity

Values of the kinematic viscosity (*v*) at various temperatures are given in Fig. 3.A.2 for a number of different fluids. The Reynolds Number is calculated using Equation 3.A.4. It is absolutely essential that viscosities obtained from sources be expressed in the correct units, typically cm^2/s (Stokes) or ft^2/s. Kinematic viscosities measured in stokes or centistokes may be converted to viscosity in ft^2/s by equations 3.A.6.

<div class="equation-label" >(Eq. 3.A.6)</div>
=+=
$$v(ft^2/s) = 0.00107639 · stokes = 0.0000107639 · centistokes$$
=+=

Additional information on viscosity can be found <a href="/fluid-properties-II/viscosity.html" target="_blank">here</a>.

![](./images/Kinematic-Viscosity-Fluids.png#center "")
<div class="figure-label">Fig. 3.A.2 – Reynolds number as a function of velocity (ft/s) and pipe inside diameter (inches) for fluids with varying viscosities</div>

### Hazen Williams Equation

In addition to the Darcy Weisbach equation, the Hazen Williams equation is also used to calculate headloss in closed conduits.  The Hazen Williams equation has been used for many years in water supply engineering and became popular because it is an explicit equation providing a direction solution.   It is an easy to use, well documented, explicit equation, based upon field testing of existing pipes in service.  However, it is only applicable to water at standard temperature within a limited diameter and velocity range that generally applies to the transition zone of the Moody diagram.  The original form of the Hazen Williams equation is presented as Equation 3.A.7.

<div class="equation-label" >(Eq. 3.A.7)</div>
=+=
[units = us]
$$ v = 1.318 · C · R^{0.63} · S^{0.54} $$
=+=

=+=
[units = metric]
$$ v = 0.849 · C · R^{0.63} · S^{0.54} $$
=+=

where:

- v is velocity in <units us="ft/s" metric="m/s"/>
- C is the Hazen Williams coefficient
- R is hydraulic radius in <units us="ft" metric="m"/>
- S is friction slope in <units us="ft/ft" metric="m/m"/>

Equation 3.A.7 can be rearranged to solve for head loss (h<sub><i>f</i></sub>) as showin in Equation 3.A.8 considering the following:

- Friction slope (S) is the head loss (h<sub><i>f</i></sub>) divided by length (L).
- The hydraulic radius (R) is the area divided by the wetted perimeter; therefore, R is the diameter (D) divided by four (4) for full circular pipes.
- Flow rate (Q) is velocity (v) times area (A).

<div class="equation-label" >(Eq. 3.A.8)</div>
=+=
[units = us]
$$ h_f = {{4.72 · Q^{1.852} · L} \over {C^{1.852} · D^{4.87}}} $$
=+=

=+=
[units = metric]
$$ h_f = {{10.65 · Q^{1.852} · L} \over {C^{1.852} · D^{4.87}}} $$
=+=

where:

- h<sub><i>f</i></sub> is friction head loss in <units us="ft" metric="m"/>
- Q is flow rate in <units us="ft^3^/s" metric="m^3^/s"/>
- L is pipe length in <units us="ft" metric="m"/>
- D is diameter in <units us="ft" metric="m"/>

Typical Values for C Factors for new pipes conveying clean water are provided in Table 3.A.2.  These values were obtained from fluid mechanics texts and handbooks and are generally provided with no or little guidance or background information as to how to select or apply the C factor.  So, the Engineer assumes that the C Factor is a constant and applicable to all diameters, velocities, and service water.  In addition, literature generally provides numerous values or ranges of C Factors, this variability can lead to calculation errors. 

=|=
title: Typical C Factors for New Pipe with Clean Water
data: c-factors.csv
scrolling: false
=|=
<div class="table-label">Tbl. 3.A.2 – Typical Hazen Williams C Factors for new pipe and clean water with design range for select materials</div>

In addition to Table 3.A.2, AWWA Manual M-11, *Steel Pipe: A Guide for Design and Installation* for cement mortar lined steel pipe design offers a relationship between C Factors and pipe diameters for water service included as Equations 3.A.9 and 3.A.10 for new mortar lined steel pipe and aged pipes respectively.

New mortar lined steel pipe:

<div class="equation-label" >(Eq. 3.A.9)</div>
=+=
[units = us]
$$C = 140 + 0.17 · D$$
=+=

=+=
[units = metric]
$$C = 140 + 0.0066929 · D$$
=+=

where:

- D is diameter in <units us="inches" metric="mm"/>

Aged pipe conditions for long term considerations of lining deterioration, slime buildup, etc.:  

<div class="equation-label" >(Eq. 3.A.10)</div>
=+=
[units = us]
$$ C = 130 + 0.16 · D $$
=+=

=+=
[units = metric]
$$ C = 130 + 0.0062992 · D $$
=+=

where:

- D is diameter in <units us="inches" metric="mm"/>

<units us="Chin demonstrated the Hazen Williams equation is applicable to the flow of water at 61 °F in pipes with diameters between 2 inches and 72 inches, and flow velocities less than 10 ft/s (Chin 1998).  However, most literature indicates that the Hazen Williams equation is most accurate for water at standard temperature of 68 °F, and typical pipe sizes and velocities found in water supply, 24 inch diameter and less with a velocity of 3.3 ft/s, indicating that the formula becomes increasingly inaccurate as Reynolds number deviates from 5x10^5." metric="Chin demonstrated the Hazen Williams equation is applicable to the flow of water at 16 °C in pipes with diameters between 50 mm and 1850 mm, and flow velocities less than 3 m/s (Chin 1998).  However, most literature indicates that the Hazen Williams equation is most accurate for water at standard temperature of 20 °C, and typical pipe sizes and velocities found in water supply, 0.6 m diameter and less with a velocity of 1 m/s, indicating that the formula becomes increasingly inaccurate as Reynolds number deviates from 5x10^5."/> 

Applying the Hazen Williams equation to very cold or hot water, or unusually high or low velocities can result in significant errors.  Field testing has shown that C varies with pipe diameter as well as pipe material type although a single value of C for each pipe material is generally presented in the literature (Table 3.A.2).  Many authors have shown that the Hazen Williams C factor has a strong Reynolds number dependence and is mostly applicable to where the pipe is relatively smooth and in the early part of the transition to rough flow.  

- Jain demonstrated an error of up to 39% can be expected in the evaluation of the velocity by the Hazen Williams equation over a wide range of diameters and friction slopes (head loss) (Jain 1978).   
- Lamont indicated that the Hazen Williams equation should not be applied to the fully turbulent flow region and when C Factors are less than 100 (Lamont 1981).  
- Liou noted importance of understanding limitations and proper use of the Hazen Williams equation since the roughness coefficient (C), is strictly limited to a particular flow condition, pipe size, and water temperature, and application outside this range can lead to significant errors (Liou 1998).  

<units us="Figure 3.A.3 illustrates how the C Factor varies with diameter assuming water at 68 °F and a velocity of 3 ft/s for pipe ranging from 4 to 84 inches in diameter.  As seen in Figure 3.A.3, C Factors increase between 10 and 40% with increasing diameter.  Misapplying the C Factor could therefore provide a significant error in headloss calculations." metric="Figure 3.A.3 illustrates how the C Factor varies with diameter assuming water at 20 °C and a velocity of 0.9 m/s for pipe ranging from 100 to 2100 mm in diameter.  As seen in Figure 3.A.3, C Factors increase between 10 and 40% with increasing diameter.  Misapplying the C Factor could therefore provide a significant error in headloss calculations."/> 


![](./images/c-factor.png#center "")
<div class="figure-label">Fig. 3.A.3 – Comparison of calculated C Factor as a function of diameter and absolute roughness (Ks)</div>

Despite the limitations identified above, the range of applicability falls into the general range of use for most municipal water conveyance systems. 

=^=
title: Pump System Optimization Guidebook (PSO)
description: This guidebook is intended to assist those who need to understand details of pump system optimization coupled with important capital equipment decisions. It presents practical information for those who have not had broad exposure to pumping systems and for those who wish to improve the systems for which they are responsible.
image: https://www.pumps.org/wp-content/uploads/2021/10/PSOHalf.png
url: https://www.pumps.org/product/pump-system-optimization-a-guide-for-improved-energy-efficiency-reliability-and-profitability/
price: 205.00
hide_price: true
=^=

### References
1. L.F. Moody, "Friction factors for Pipe Flow", Trans. A.S.M.E., Vol 66, 1944
2. Chin, D.A., (1999), Water Resources Engineering, Prentice Hall
3. Jain, Akalank K., D. M. Mohan, and P. Khanna. "Modified Hazen-Williams formula." Journal of the Environmental Engineering Division 104.1 (1978): 137-146.
4. Lamont, P. A. (1981). Common pipe flow formulas compared with the theory of roughness. Journal (American Water Works Association), 73(5):274–280, URL: http://www. jstor.org/stable/41271185.
5. Liou, C. (1998)., Limitations and Proper Use of the Hazen-Williams Equation, Journal of Hydraulic Engineering, 124(9), 951–954. 
