-----
title: C) Viscosity
tabtitle: Fluid Viscosity for Pump Systems | HI Data Tool 
date: December 1st, 2026
description: Learn definitions for liquid viscosity including dynamic (absolute) and kinematic viscosity. Explore units like centipoise, centistokes, SSU, and blending.
hide_units: true
-----

## Viscosity

The **viscosity** of a fluid (liquid or gas) is that property
which tends to resist a shearing force. Since
motion or flow of a fluid is produced by shearing
forces, viscosity is associated with fluid motion.

There is no relation between the viscosity and the
specific gravity of most liquids. For instance, molasses
having the same specific gravity (1.48) and
the same Brix rating (90) may vary in viscosity
from 128,000 to 303,000 Seconds Saybolt Universal
(SSU). The viscosities of most fluids vary appreciably with changes in temperature, but the influence of change in pressure is usually negligible.

In rotodynamic pumps, fluid viscosity can have a significant impact on performance. 
<a href="https://www.pumps.org/product/ansi-hi-9-6-7-2021-rotodynamic-pumps-guideline-for-effects-of-liquid-viscosity-on-performance/" 
target="_blank">ANSI/HI 9.6.7</a> acts as a guideline that explains these effects.

There are two basic types of viscosity: **dynamic (or *absolute*) viscosity** and **kinematic viscosity**. See the 
<a href="/tools/viscosity.html" target="_blank">Kinematic and Dynamic Viscosity Conversion Tool</a> to perform viscosity conversions.

### Dynamic Viscosity

The dynamic viscosity may be defined with the aid of Fig. 2.C.1 which 
shows two parallel plane surfaces of area (A) separated a distance
(d) and the space between completely filled
with fluid. 


![](./images/IIC-1_Fig-1.png#center "")
<div class="figure-label">Fig. 2.C.1 Parallel plane illustration to aid the following viscosity definition</div>

A constant force (F) is applied to and in the plane of the upper surface, causing it to move with a constant velocity (v) parallel to the lower fixed surface. Due to the no-slip condition between the fluid and the solid surfaces, the fluid within the gap is sheared. For many fluid types, the resulting velocity distribution will be linear over the distance (d) or will approximate the linear if the gap is small. The shear rate is then represented by the slope of the velocity line (v/d). The ratio of the shear stress (τ = F/A) to the shear rate is defined as the dynamic viscosity (μ). The foregoing may be expressed by equations 2.C.1 and 2.C.2.


<div class="equation-label" >(Eq. 2.C.1)</div>
=+=
$$ τ = {F \over A} = μ · {v \over d} $$
=+=

<div class="equation-label" >(Eq. 2.C.2)</div>
=+=
$$ μ = {τ \over {v/d}} $$
=+=

Therefore, the dimensions of the dynamic viscosity
are force-time per square length.

The unit of dynamic viscosity in metric units is the poise (P), which is equivalent to the dyne-second per square centimeter (<script type="math/tex">\large {{dyn \cdot s}\over{cm^2}}</script>), and the gram per centimeter-second (<script type="math/tex">\large {{g}\over{cm \cdot s}}</script>). It is often convenient to express numerical values in centipoise (cP), where 1 cP equals 0.01 P, since room temperature water has a viscosity of approximately 1 cP and serves as a useful reference point.

In US units there are no specific names for the units of dynamic viscosity, and they are expressed based on a combination of units. These are the pound-second per square foot (<script type="math/tex">\large {{lbf \cdot s}\over{ft^2}}</script>) which is numerically identical with the slug per foot-second (<script type="math/tex">\large {{Slug}\over{ft \cdot s}}</script>).


### Kinematic Viscosity

The kinematic viscosity (𝜈) may be obtained by dividing
the dynamic viscosity (μ) by the mass density
(ρ). It is commonly used to characterize the interplay between viscous and inertial forces in fluid flow. 
The mass density is the specific weight (<script type="math/tex">\large \Upsilon</script>)
divided by the acceleration of gravity (g). These
relationships may be expressed by the equation

<div class="equation-label" >(Eq. 2.C.3)</div>
=+=
$$ ν = {μ \over {\Upsilon/g}} = {μ \over ρ} $$
=+=

Therefore, the dimensions of kinematic viscosity
are square length per unit time.

Kinematic viscosity is represented in metric units by the Stoke (St) which is equivalent to one square centimeter per second (<script type="math/tex">{{cm^2}/s}</script>).  More commonly it is represented in centistokes (cSt) such that 1 cSt equals 0.01 St.

When the metric terms centistokes and centipoise are used, the density and specific gravity are essentially equivalent. Therefore, equation 2.C.4 can be used.


<div class="equation-label" >(Eq. 2.C.4)</div>
=+=
$$ ν (cSt) = {{μ(cP)}\over {ρ({g\over{cm^3}})}} = {{μ(cP)}\over{Specific\ Gravity}} $$
=+=

In US units there are no specific names for the units of kinematic viscosity, and are expressed based on the combination of units, which is typically square foot per second (<script type="math/tex">{{ft^2}/s}</script>). To convert from absolute viscosity to kinematic viscosity in the US units, density must be used rather than the specific gravity.

### Useful Dynamic and Kinematic Viscosity Equivalencies

Dynamic viscosity (μ) unit equivalencies

- 1(<script type="math/tex">\large {{dyn \cdot s}\over{cm^2}}</script>) = 1 (<i>P</i>) = 100 (<i>cP</i>) = 100 (<i>mPa · s</i>) = 0.100 (<i>Pa · s</i>)
- 1(<script type="math/tex">\large {{lbf \cdot s}\over{ft^2}}</script>) = 478.801 (<i>P</i>) = 47,880.1 (<i>cP</i>)
- 1(<i>cP</i>) = 1(<i>mPa · s</i>) = 0.01 (<i>P</i>) = 0.000020885(<script type="math/tex">\large {{lbf \cdot s}\over{ft^2}}</script>)

Kinematic viscosity (ν) unit equivalencies

- 1(<script type="math/tex">{{cm^2}/s}</script>) = 1(<i>St</i>) = 100 (<i>cSt</i>)
- 1(<script type="math/tex">{{ft^2}/s}</script>) = 929.0304(<script type="math/tex">{{cm^2}/s}</script>) = 929.0304(<i>St</i>) = 92,903.04(<i>cSt</i>)
- 1(<i>cSt</i>) = 0.01(<i>St</i>) = 0.01(<script type="math/tex">{{cm^2}/s}</script>) = 0.0000107639(<script type="math/tex">{{ft^2}/s}</script>)
    
=^=
title: Rotary Pumps for Nomenclature, Definitions, Application, and Operation
description: This standard offers a basic educational overview on rotary pumps, design and application considerations related to the selection of the right rotary pump for a specific industry use as well as the installation, maintenance and operating procedures.
image: https://www.pumps.org/wp-content/uploads/2021/10/FINAL3135CoverFrontBlackBorder107.jpg
url: https://www.pumps.org/product/ansi-hi-3-1-3-5-2021-rotary-pumps-for-nomenclature-definitions-application-and-operation/
price: 166.00
hide_price: true
=^=

### Classification of fluid viscosity types

Fluids are classified based on the relationship between shear stress and shear rate. A graphical representation of the various fluid types with respect to shear stress and shear rate are shown in Figure 2.C.2. 

The viscosities of many common fluids, such as mineral oil and water, are unaffected by the magnitude and kind of motion to which they may be subjected as long as the temperature remains constant. Thus, the viscosity is a constant for all shear rates, is independent of time, and a zero-shear rate exists only at zero shear stress. Such a fluid is said to be **Newtonian**. Common examples include alcohol, honey and bitumen.

When the viscosity *increases* as the shear rate increases, a fluid is said to be **dilatant** or **shear-thickening**. A mixture of water and cornstarch is a well-known shear-thickening fluid and many videos showing its behavior may be found online. 

When viscosity *decreases* as shear rate increases, a fluid is said to be **pseudo-plastic**, or **shear thinning** and is sometimes called a *power law fluid*.  Common mineral spirits are slightly shear-thinning, as are some laundry detergents.  

When shear occurs only for some shear stress greater than zero (known as the *yield stress*), a fluid is said to be **plastic**. Plastic fluids may be shear thinning (also called a *Herschel-Bulkley fluid*), or shear thickening. For the special case where the shear stress varies linearly with shear rate above the yield stress a fluid is said to be **Bingham plastic**. The slope of this shear stress - shear rate relationship is called the *plastic viscosity*, (see Fig. 2.C.3). Because of its mathematical simplicity, many yield-stress fluids are approximated as Bingham plastics in engineering analyses.  Common toothpaste often exhibits Bingham plastic characteristics, and many examples of shear-thinning plastic fluids are found in everyday life, from paint to ketchup to hair gel. Shear-thickening plastic behavior is sometimes seen with very dense sand-water mixtures (think walking on the beach).

As with Newtonian fluids, the viscosity of many shear-thickening, shear-thinning and plastic fluids will remain constant over time if the shear rate is held constant. However, in some cases the viscosity will change until some limiting *steady-shear* or *fully sheared* value is reached. Fluids which decrease in viscosity with constant shear but recover their original (pre-sheared) viscosity when allowed to rest for some length of time are said to be **thixotropic**. The time required for recovery varies widely but typically falls between a few seconds to a few hours. Some polymer thickened shampoos and laundry soaps exhibit thixotropic properties.  

A permanent reduction in viscosity, usually due to a breakdown in the internal structure of the fluid, is known as **rheomalaxsis**. This behavior is seen in the pumping of fine particle slurries that have been thickened via settling using long-chain polymers (i.e. flocculated).

Fluids which increase in viscosity at constant shear are said to be **rheopectic**.  As with thixotropic fluids, the viscosity may recover to its original value when the fluid is allowed to rest, but in many cases the change is permanent. Gypsum-based wallboard plaster exhibits permanent rheopectic behavior, thickening over time as it is stirred. 

![](./images/shear-rate.png#center "")
<div class="figure-label">Fig. 2.C.2 Shear stress vs. shear rate curves for various fluid viscosity types</div>

In cases where a non-Newtonian fluid will be analyzed at some relatively constant shear rate, the apparent viscosity for that condition is sometimes defined and used with success in models that normally apply to Newtonian fluids (see Fig. 2.C.3). While this can provide reasonable estimates of fluid behavior in some cases, the practice should be approached with caution and supported with experimental data.

![](./images/shear-rate2.png#center "")
<div class="figure-label">Fig. 2.C.3 Graphical representation of the plastic and apparent viscosities</div>

### Viscosity Measurement

Viscosity is measured by an instrument called a **viscometer**. Many different types are in common use with various degrees of accuracy and suitability for different types of fluids. 

The viscosity measurement of Newtonian fluids is simplified by the fact that their viscosity is not dependent upon shear rate or time.  This allows for a range of instruments where a fixed volume of fluid is allowed to flow under the force of gravity through a capillary tube or orifice of specified proportions and the time of efflux noted. The shear rate in such instruments will depend on the instrument geometry and driving head, and is not easily varied, but this is not relevant in the case of a Newtonian fluid. 

Instruments of the capillary type, such as the Ostwald, Bingham, and Ubbelohde viscometers are used primarily for fluids of low viscosity, such as water. Instruments of the orifice type are used commercially for more viscous fluids such as petroleum products, and the time of efflux of the sample is taken as a measure of the kinematic viscosity. 

The Saybolt viscometer is commonly used in the United States, the Saybolt Universal for fluids of medium viscosity and the Saybolt Furol for those of high viscosity. The viscosity is expressed in Seconds Saybolt Universal (SSU) or Seconds Saybolt Furol (SSF). The relationship between Saybolt Universal viscosities and kinematic viscosities in centistokes is given in <a href="https://www.astm.org/Standards/D2161.htm" target="_blank">"ASTM Conversion Tables for Kinematic and Saybolt Universal Viscosities"</a> or by the ASTM Standard, Designation: D446-85a.

Similar information for Saybolt Furol viscosities may be obtained from the ASTM Standard, Designation: D2161-87. The respective British counterparts of the Saybolt Universal and Saybolt Furol viscometers are the Redwood and Redwood Admiralty viscometers. The Engler viscometer is used extensively on the continent of Europe. There are many other viscometers for special purposes, discussion of which is beyond the scope of this document.

Newtonian type viscometers are sometimes used for quality control purposes during the processing of non-Newtonian fluids when the only concern is maintaining a fixed fluid consistency relative to some known benchmark, and the actual viscosity value is not needed. However, since the viscosity of a non-Newtonian fluid varies with the shear rate, and sometimes also with time or shear history, accurate measurement requires an instrument where the shear rate can be numerically determined and varied.  This is often achieved by using a rotary viscometer, where a rotating spindle (or bob) is submerged within a sample of the fluid held within a stationary cup.  Various geometries exist that are designed for various fluid types and a detailed description of rotary viscometers is beyond the scope of this document. However, most are designed to create a layer of sheared fluid between spindle and cup wherein which the shear rate can be accurately determined. By then measuring the torque required to maintain the spindle at a fixed speed, the corresponding shear force can be calculated and the associated viscosity determined. A complete shear stress vs shear rate curve may be constructed by repeating the measurement over a range of spindle rotary speeds. Time effects can also be investigated by measuring the change in torque over time.

For the measurement of yield stress in plastic fluids, radial vanes are placed on the spindle to create a cylindrical boundary within the cup where the fluid must shear when the vanes are rotated.  The yield stress is then determined by measuring the maximum torque achieved as the vanes begin to turn.
Viscosity may also be determined by measuring the friction loss due to flow of the fluid through a length of pipe. This requires more extensive modelling of the fluid rheology and determination of instrument parameters, such as pipe wall roughness. It is also the most expensive and time-consuming option, due to the equipment and logistics required. Nevertheless, it is sometimes used for slurry applications where larger solids are contained within a non-Newtonian carrier, since these solids may not fit within the apparatus of a rotary viscometer, or if made to do so, may settle out during the viscosity measurement resulting in erroneous results. 

### Viscosity Blending and Conversions

A viscosity blending chart for use with oils is also provided in Fig. 2.C.4. To use this blending chart let oil (A) have the higher viscosity and oil (B) the lower viscosity. Mark the viscosity of (A) and (B) on the right- and left-hand scales, respectively, and draw a straight line connecting the marks as shown. The viscosity of any blend of (A) and (B) will be shown by the intersection of the vertical line representing the percentage composition and the line described above.
   
![](./images/IIC-2.png#center "")
<div class="figure-label">Fig. 2.C.4 Viscosity blending chart [1]</div>

=^=
title: ANSI/HI 9.6.7 Rotodynamic Pumps Guideline for Effects of Liquid Viscosity on Performance
description: Learn the calculation methods to adjust the tested flow, head, efficiency and power on water to the viscosity the pump will be handling. Additionally, learn how NPSHR will be affected and considerations for starting torque. 
image: https://www.pumps.org/wp-content/uploads/2021/11/FINAL-9.6.7-CoverFrontBlackBorder-3.22.21-scaled.jpg
url: https://www.pumps.org/product/ansi-hi-9-6-7-2021-rotodynamic-pumps-guideline-for-effects-of-liquid-viscosity-on-performance/
price: 700.00
hide_price: true
=^=

Viscosity conversion tables for use with the above-described viscometers are in tables 2.C.1, and 2.C.2. The tables will give an approximate comparison of various viscosity ratings so that if the viscosity is given in terms other than Saybolt Universal, it can be translated quickly by following horizontally to the Saybolt Universal column. Note that the value of SSU in the table are at 100 °F.

<div class="equation-label" >(Eq. 2.C.5)</div>
=+=
$$ SSU = cSt · 4.635 $$
=+=


=|=
title: Conversions
data: visc-conv-1.csv
fixed-columns: 2
=|=
<div class="table-label">Tbl. 2.C.1 Viscosity Conversion Table to SSU (Values of SSU are at 100 °F)</div>

=|=
data: visc-conv-2.csv
fixed-columns: 2
=|=
<div class="table-label"><a id="tbl2c2">Tbl. 2.C.2 Viscosity Conversion Table to SSU (Values of SSU are at 100 °F)</a></div>

Above the range of tables 2.C.1 and 2.C.2 and within the range of the viscosimeter, Table 2.C.3 provides approximate factors that the viscosimeter value can be multiplied by to convert to SSU.

=|=
title: Conversion Factors
data:SSU-conv.csv
scrolling: false
=|=
<div class="table-label">Tbl. 2.C.3 Viscosimeter conversion factors to multiply by to get SSU</div>

### References
1. Hydraulic Institute, Engineering Data Book, Second Edition, 1990, Figure IIC-2.