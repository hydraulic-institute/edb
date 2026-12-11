-----
title: D) Other Fluids
tabtitle: Fluid Properties for Pump Systems | HI Data Tool 
date: December 11th, 2026
description: Learn properties or oil and API gravity as well as properties for Sucrose solutions, hydrogen and helium. Units of Baume and Brix are explained.
hide_units: true
-----
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://datatool.pumps.org/fluid-properties-ii/other-fluids"
  },
  "headline": "Fluid Properties for Pump Systems",
  "author": {
    "@type": "Organization",
    "@id": "https://www.pumps.org/#/schema/Organization",
    "name": "Hydraulic Institute",
    "url": "https://www.pumps.org/",
    "logo": {
      "@type": "ImageObject",
      "url": "https://www.pumps.org/wp-content/themes/hydraulic-institute/images/logo.svg"
    }
  },  
  "publisher": {
    "@type": "Organization",
    "@id": "https://www.pumps.org/#/schema/Organization",
    "name": "Hydraulic Institute",
    "url": "https://www.pumps.org/",
    "logo": {
      "@type": "ImageObject",
      "url": "https://www.pumps.org/wp-content/themes/hydraulic-institute/images/logo.svg"
    }
  },
  "datePublished": "2024-07-09",
  "dateModified": "2026-12-09"
}
</script>
# Properties of Other Fluids 

### Degrees A.P.I. vs. Specific Gravity for Oil          

Degrees API is a scale used to measure the relative density of petroleum liquids and oil compared to water, as established by the American Petroleum Institute (API). The scale is calibrated in degrees API, with larger values coresponding to a lower specific gravity. Light crudes generally exceed 38 degrees API and heavy crudes are commonly labeled as all crudes with an API gravity of 22 degrees or below. Intermediate crudes fall in the range of 22 degrees to 38 degrees API gravity.

The relation of Degrees A.P.I. to Specific Gravity (sg) is expressed by the following formula: 

=+=
<span class= equation-label >(Eq. 2.D.1)</span>
$$ {Degrees\,A.P.I. = {141.5 \over sg} - 131.5} $$
=+=

=+=
<span class= equation-label >(Eq. 2.D.2)</span>
$$ {sg = {141.5 \over {131.5 + Degrees\,A.P.I.}}} $$
=+=

The following tables are based on the weight of 1 gallon (U.S.) of oil with a volume of 231 cubic inches at 60°F in air at 760 mmHg pressure 
and 50% humidity. Assumed weight of 1 gallon of water at 60°F in air is 8.32828 pounds.

To determine the resulting specific gravity by mixing oils of different specific gravities:

=+=
<span class= equation-label >(Eq. 2.D.3)</span>
$$ {ρ = {{mρ_{1} + nρ_{2}} \over {m+n}}} $$
=+=

where:

- ρ = density or specific gravity of mixture
- m = proportion of oil of ρ<sub>1</sub> density
- n = proportion of oil of ρ<sub>2</sub> density
- ρ<sub>1</sub> = specific gravity of m oil
- ρ<sub>2</sub> = specific gravity of n oil


=|=
title: Degrees A.P.I. vs. Specific Gravity
data: IIB1-1.csv
=|=
<div class="table-label">Tbl. 2.D.1</div>

=|=
data: IIB1-2.csv
=|=
<div class="table-label">Tbl. 2.D.2</div>

=^=
title: ANSI/HI 9.6.7 Rotodynamic Pumps Guideline for Effects of Liquid Viscosity on Performance 
description: Learn the calculation methods to adjust the tested flow, head, efficiency and power on water to the viscosity the pump will be handling. Additionally, learn how NPSHR will be affected and considerations for starting torque. 
image: ./images/ANSI-9.6.7-viscosity.png
url: https://www.pumps.org/?s=+9.6.7-Rotodynamic+Pumps+Guideline+for+Effects+of+Liquid+Viscosity+on+Performance
price: 130.00
hide_price: true
=^=

### Temperature-Volume Relation for Oil

![](./images/temp-vol-oil.png#center "")
<div class="figure-label">(Fig. 2.D.1)</div>

### Specific Gravities vs. Degrees Baumé

*Calculated from the formula, specific gravity 60°/60° F = 140 / (130 + Deg. Bé)*

=|=
title: Spec. Gravities at 60°/60° F. Corresp. to Deg. Bé for Liquids Lighter than Water
data: IIB2-1.csv
=|=
<div class="table-label">Tbl. 2.D.3</div>

*Calculated from the formula, specific gravity 60°/60° F = 145 / (145 - Deg. Bé)*

=|=
title: Spec. Gravities at 60°/60° F. Corresp. to Deg. Bé for Liquids Heavier than Water
data: IIB2-2.csv
=|=
<div class="table-label">Tbl. 2.D.5</div>

### Brix Viscosities of Sucrose Solutions at Various Temperatures

**Degree Brix** is the measure of concentration of sugar in aqueous solution. Degree Brix is the percentage of sucrose by weight in aqueous solution. 
One-Degree Brix equals 1 gram of sugar into 100 grams of sugar solution. The Degree Brix can be represented in symbolic way as °Bx. This designation of
Degree Brix is only valid for pure sucrose solutions. If the solution contains dissolved solids other than pure sucrose, then the °Bx only approximates the
dissolved solid content.

Sucrose is common sugar. It is a disaccharide, a molecule composed of two monosaccharides: glucose and fructose. Sucrose is produced
naturally in plants, from which table sugar is refined. It has molecular formula C<sub>12</sub>H<sub>22</sub>O<sub>11</sub>. For human consumption, sucrose is extracted from sugarcane or sugar beet. 

The measurement of sugar solution i.e. Degree Brix is required in many food processing industries including sugar production, fruit juice processing, soft drink production
and many other food processing areas where sweeteners are involved.


### Relation of Viscosity of Aqueous Sucrose Solution with Temperature and Degree Brix

The Degree Brix is a concentration of sucrose into aqueous solution. However, the relation between Degree Brix, temperature, specific gravity and viscosity is established [1]. Based on this circular, 
the graphs of viscosity in centipoise versus temperature and Degree Brix are established.  From the graphical representation. it is easier to understand the behavior of sucrose solution against temperature
and value of Degree Brix. The exact value of viscosity can be found by interpolating the adjacent graphs of Degree Brix with respect to temperature.

Viscosity is inversely proportional to temperature and directly proportional to Degree Brix. From the graph, it can be observed that as the temperature increases keeping Brix value constant, the 
corresponding viscosity value is decreasing. On other hand keeping temperature constant, the viscosity increases as Degree Brix increases.

### Measurement of Brix

One traditional method to measure the °Brix is by constant weight hydrometer. The constant weight hydrometer works on the law of buoyancy. The hydrometer is floated in a fluid and the density (specific gravity)
of the fluid is determined by the fluid level on the scale of the stem. A hydrometer measures the density of the solution to determine the °Brix.

**Coriolis Brix principle:** The Coriolis meter’s density measurement works on the principle that the period of oscillation of the flow tubes. Performing the same primary measurement as hydrometer, the Coriolis 
meter determines the °Brix as a function of the specific gravity of the solution. 

### Charts

-	The following charts represent the value of viscosity of sucrose solution in centipoise (cP) at various temperature for various Brix values.
-	[1] All the values are taken from National Bureau of Standards Circular 440 issued on July 31, 1958 United States Department of Commerce by considering viscosity of water at 20°C is 0.010020 poise.
-	On the X-axis temperature is plotted in °C whereas on Y-axis viscosity of sucrose in aqueous solution is plotted in centipoise (cP) and the graph is plotted for various degree Brix values ranging from 20° Brix to 75° Brix.
-	The below graphs represent the exponentially decreasing nature.
-	From the graph it can be seen that, viscosity is directly proportional to degrees of Brix value, and it is inversely proportional to the temperature.

![](./images/Brix2.png#center "")
<div class="figure-label">(Fig. 2.D.2)</div>

![](./images/Brix3.png#center "")
<div class="figure-label">(Fig. 2.D.3)</div>

![](./images/Brix4.png#center "")
<div class="figure-label">(Fig. 2.D.4)</div>

![](./images/Brix5.png#center "")
<div class="figure-label">(Fig. 2.D.5)</div>

![](./images/Brix6.png#center "")
<div class="figure-label">(Fig. 2.D.6)</div>

![](./images/Brix7.png#center "")
<div class="figure-label">(Fig. 2.D.7)</div>

=^=
title: Sealless Rotodynamic Pumps for Nomenclature, Definitions, Application, Operation, and Test
description: ANSI/HI 5.1-5.6 offers a basic educational overview on sealless rotodynamic pumps including design and application considerations related to the selection of the right pump for a specific industry use, pump operating and maintenance procedures as well as different types of tests that can be conducted on pumps to ensure their performance.
image: ./images/ANSI-5.1-5.6-sealless.png
url: https://www.pumps.org/?s=+5.1-5.6-Sealless+Rotodynamic+Pumps+for+Nomenclature%2C+Definitions%2C+Application%2C+Operation%2C+and+Test&post_type=#page-title
price: 90.00
hide_price: true
=^=

### Vapor Pressure of Liquid H<sub>2</sub> [2]

=|=
title: Data Points
data-us: VP-H2.csv
data-metric: VP-H2-met.csv
=|=
<div class="table-label">Tbl. 2.D.6</div>

=/=
title: Liquid Hydrogen Vapor Pressure Plot 
data-us: VP-H2.csv
data-metric: VP-H2-met.csv
x: 1
series: 2
series_title_index: 0
=/=

### Vapor Pressure of Helium [3]

=|=
title: Data Points
data-us: VP-helium.csv
data-metric: VP-helium-met.csv
=|=
<div class="table-label">Tbl. 2.D.7</div>

=/=
title: Helium Vapor Pressure Plot 
data-us: VP-helium.csv
data-metric: VP-helium-met.csv
x: 1
series: 2
series_title_index: 0
=/=

### References
1. <a href="https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular440sup.pdf" target="_blank">J. F. Swindells, C. F. Snyder, R. C. Hardy, and P. E. Golden, Viscosities of Sucrose Solution at Various Temperatures National Bureau of Standards Circular 440, p. 3 (1958).</a>
2. <a href="https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C1333740&Type=SatP&Digits=5&THigh=59&TLow=26&TInc=1&RefState=DEF&TUnit=K&PUnit=MPa&DUnit=mol%2Fl&HUnit=kJ%2Fmol&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm" target="_blank">Eric W. Lemmon, Mark O. McLinden and Daniel G. Friend, "Thermophysical Properties of Fluid Systems" in NIST Chemistry WebBook, NIST Standard Reference Database Number 69, Eds. P.J. Linstrom and W.G. Mallard, National Institute of Standards and Technology, Gaithersburg MD, 20899, https://doi.org/10.18434/T4D303, (retrieved July 31, 2019).</a>
3. <a href="https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7440597&Type=SatP&Digits=5&THigh=9.2&TLow=4&TInc=.2&RefState=DEF&TUnit=K&PUnit=MPa&DUnit=mol%2Fl&HUnit=kJ%2Fmol&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm" target="_blank">Eric W. Lemmon, Mark O. McLinden and Daniel G. Friend, "Thermophysical Properties of Fluid Systems" in NIST Chemistry WebBook, NIST Standard Reference Database Number 69, Eds. P.J. Linstrom and W.G. Mallard, National Institute of Standards and Technology, Gaithersburg MD, 20899, https://doi.org/10.18434/T4D303, (retrieved July 31, 2019).</a>