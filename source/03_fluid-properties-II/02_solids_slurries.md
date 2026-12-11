-----
title: B) Solids and Slurries
tabtitle: Slurry Properties for Pump Systems | HI Data Tool 
date: December 10th, 2026
description: Explains the calculation of specific gravity of slurry mixutures and consideratiosn for slurry pumping and abrasive wear.
-----

## Solids and Slurries 

Slurries are liquid-solid mixtures whose properties must be understood before selecting and sizing a slurry pump system. This page explains the relationship between slurry specific gravity, solids concentration by weigh and volume, and dry-solids production on a volume and mass basis. Additional useful information is provided on particle characteristics that affect pump selection and wear. Solid size, hardness, shape, concentration, and mixture corrosivity and abrasivity influence the appropriate pump type, materials of construction, and expected component life. 

### Definition of a Slurry

=atag=
Slurry Definition
=atag=
A slurry is a mixture of solids, with a specific gravity greater than 1, in a carrier fluid, typically water. The solid particle size may vary from a few microns to hundreds of millimeters. Depending on the size and chemical properties of the particles, they may settle out of the carrier fluid at different transport velocities.  

### What is a Slurry Pump?

A slurry pump is designed for pumping liquid containing suspended particles of sufficient concentration and/or abrasivity to result in substantial wear to the pump components. Slurry pumps vary in construction depending on the properties of the slurry being pumped. They are usually more robust than pumps used in clean-liquid service and often have replaceable parts that are in contact with the slurry. These parts are typically made of wear resistant alloys or elastomers. More information about rotodynamic centrifugal slurry pumps can be found in the <a href="https://www.pumps.org/product/ansi-hi-12-1-12-6-rotodynamic-centrifugal-slurry-pumps-for-nomenclature-definitions-application-and-operation/" target="_blank">ANSI/HI 12.1-12.6</a> standard, and for rotary slurry pumps in <a href="https://www.pumps.org/what-we-do/standards/?pumps-search-product=3.1-3.5&hi-order=asc&hi-order-by=name" target="_blank">ANSI/HI 3.1-3.5</a>. 

### Solids Concentration and Slurry Specific Gravity

=atag=
Slurry Specific Gravity
=atag=
The formula for specific gravity of a solids-liquids
mixture or slurry, S<sub>m</sub> is:


<div class="equation-label" >(Eq. 2.B.1)</div>
=+=
$$ S_{m} = {{S_{s} · S_{l}} \over {S_{s} + C_{w}·(S_{l} - S{s})}} $$
=+=

Where:

- S<sub>m</sub> = specific gravity of mixture or slurry
- S<sub>l</sub> = specific gravity of liquid phase
- S<sub>s</sub> = specific gravity of solids phase
- C<sub>w</sub> = concentration of solids by weight
- C<sub>v</sub> = concentration of solids by volume

**Example:** If the carrier fluid has a specific gravity of 1.2
and the concentration of solids by weight is 35% with
the solids having a specific gravity of 2.2 then:

=+=
$$ S_{m} = {{2.2 × 1.2} \over {2.2 + 0.35 × (1.2 - 2.2)}} = 1.43 $$
=+=

Slurry solids concentration may be expressed in several ways. For modeling and other scientific studies, concentration by volume is most often used, since it relates most directly to the underlying physical mechanisms. However, within a given industry or field, slurry concentrations are often expressed in terms of the concentration by weight, which represents the most direct form of measurement. Specific gravity of the slurry mixture is often used, since it simplifies pump and pipeline calculations. The relationship between these different measurements is shown in the following table. 

<div class="table-label">Tbl. 2.B.1 Slurry solids concentration – relationship between solids concentration by volume and weight, and specific gravity of the slurry mixture </div>
![](./images/slurrysolidsconcentration.png#center "")

=^=
title: Rotodynamic Centrifugal Slurry Pumps
description: This standard offers a basic educational overview on rotodynamic (centrifugal) slurry pumps, design and application considerations related to the selection of the right pump for a specific industry including pump installation as well as operation and maintenance procedures.
image: https://www.pumps.org/wp-content/uploads/2022/03/ANSIHI-Standard-Front-ONLY-12.1-12.6-2021-600x776.jpg
url: https://www.pumps.org/product/12-1-12-6-2022/
price: 205.00
hide_price: true
=^=

### How Much Solid Content is Conveyed in the Slurry?

The amount of dry solids conveyed by the carrier fluid can be calculated on a volume or mass basis as outlined in Equations 2.B.2 and 2.B.3 respectively.   

=atag=
Dry Solids Conveyed
=atag=
### Volume-Based Production

<div class="equation-label">(Eq. 2.B.2)</div>

=+=
[units = metric]
$$ Q_{sol} = Q_{m} · C_{v} = 3600 · v_{m} · ({{\pi · {D^2}}\over 4}) · C_{v} $$
=+=

=+=
[units = us]
$$ Q_{sol} = Q_{m} · C_{v} = 133.3 · v_{m} ·  ({{\pi · {D^2}}\over 4}) · C_{v}$$
=+=

where:

- Q<sub>sol</sub> = volumetric production of dry solids <units metric="(m^3^/h)" us="(yd^3^/h)"/>
- Q<sub>m</sub> = volumetric flowrate of slurry mixture <units metric="(m^3^/h)" us="(yd^3^/h)"/>
- C<sub>v</sub> = delivered concentration by volume of mixture (expressed in decimal form) [-]
- v<sub>m</sub> = average slurry mixture velocity in pipeline <units metric="(m/s)" us="(ft/s)"/>
- D = pipeline inner diameter <units metric="(m)" us="(ft)"/>

### Mass-Based Production

<div class="equation-label" >(Eq. 2.B.3)</div>
=+=
[units=metric]
$$ \dot{m}_{sol} = Q_{m} · C_{v} · {{\rho_{sol}}\over 1000} = 3.6 · v_{m} · ({{\pi · {D^2}}\over 4}) · C_{v} · \rho_{sol} $$
=+=
=+=
[units=us]
$$ \dot{m}_{sol} = 8.021 · Q_{m} · C_{v} · {{\rho_{sol}}\over 2000} = 1.8 · v_{m} · ({{\pi · {D^2}}\over 4}) · C_{v} · \rho_{sol} $$
=+=

where:

- ṁ<sub>sol</sub> = mass-based production of dry solids <units metric="(metric-tonnes/h)" us="(ton/h)"/>
- Q<sub>m</sub> = volumetric flowrate of slurry mixture <units metric="(m^3^/h)" us="(gpm)"/>
- C<sub>v</sub> = delivered concentration by volume of mixture (expressed in decimal form) [-] 
- ρ<sub>sol</sub> = density of solids <units metric="(kg/m^3^)" us="(lbm/ft^3^)"/>
- v<sub>m</sub> = average slurry mixture velocity in pipeline <units metric="(m/s)" us="(ft/s)"/>
- D = pipeline inner diameter <units metric="(m)" us="(ft)"/>

### What Affects Abrasive Wear?

=atag=
Abrasive Wear
=atag=
Wear increases rapidly when the particle hardness exceeds that of the metal surfaces being abraded, therefore metallic wear materials used in slurry pumps should have a higher relative hardness than that of the solids being handled. There is little to be gained by increasing the hardness of the metal unless it can be made to exceed that of the particles. The effective abrasion resistance of any metal will partly depend on its position on the Mohs or Knoop hardness scale. The relationships of various common ore minerals and metals is shown in [Figure 2.B.1](#fig2b1). 

Wear increases rapidly when the particle size increases. The life of the pump parts can be extended by choosing the correct materials of construction. Sharp angular particles cause about twice the wear of rounded particles. 

Many different wear materials are used in slurry pump applications.  Austenitic manganese steel is used when pumping large dense solids where the impact is high. Hard irons are used to resist erosion and to a lesser extent impact wear. Elastomeric materials are used when pumping concentrations of fine material, but total head is usually restricted to about <units metric="40 m" us="100 ft"></units> per stage for natural rubber. 

Where pumps are applied to mixtures which are both corrosive and abrasive, the predominant factor causing wear should be identified and the materials of construction selected accordingly. This often results in a compromise and in many cases can only be decided as a result of test or operational experience.  

<a href="https://www.pumps.org/product/ansi-hi-12-1-12-6-rotodynamic-centrifugal-slurry-pumps-for-nomenclature-definitions-application-and-operation/" target="_blank">ANSI/HI 12.1-12.6</a> contains more information regarding the operation and applications of rotodynamic centrifugal slurry pumps. For any slurry pump application, a complete description of the slurry mixture components is required in order to select the correct type of pump and materials of construction. 

### Settling of Solids

For many slurries, there is a deposit velocity (Vstp) at which solids will drop out of suspension and form a bed on the bottom of the pipe. A pumping system (pump and piping) must be sized and operated so that the velocity in the pipe exceeds Vstp or the pipe may plug. Vstp depends on pipe size, particle size, concentration, and specific gravity of the solids. See <a href="https://www.pumps.org/product/ansi-hi-12-1-12-6-rotodynamic-centrifugal-slurry-pumps-for-nomenclature-definitions-application-and-operation/" target="_blank">ANSI/HI 12.1-12.6</a> for more information. 

### Mean Effective Particle Diameter, or Average Particle Size (d50) 

Particles vary in size within any slurry application. Certain system behaviors and correlations are based on the average particle size (d50). The d50 size is where 50% of the particles by weight pass through a designated screen size, such as a Tyler Mesh, and is normally specified in microns (μm). [Figure 2.B.2](#fig2b2) provides a classification of solids based on size and mesh.

### How is Pump Performance Derated for Slurries? 

=atag=
Pump Performance Derated
=atag=
The performance of a centrifugal pump on slurries will differ from the performance on water, which is the basis of most published curves. Head (H) and rate of flow (Q) will normally decrease as the solids size and concentration increase. Power (P) may increase and starting torque may also be affected. <a href="https://www.pumps.org/what-we-do/standards/?pumps-search-product=9.6.7&hi-order=asc&hi-order-by=name" target="_blank">ANSI/HI 9.6.7</a> gives an outline for performance corrections for homogeneous, Newtonian flow. <a href="https://www.pumps.org/product/ansi-hi-12-1-12-6-rotodynamic-centrifugal-slurry-pumps-for-nomenclature-definitions-application-and-operation/" target="_blank">ANSI/HI 12.1-12.6</a> gives additional details on performance corrections for industrial slurry applications.

<a id="fig2b1"></a>
### What are Hardness Values for Ores and Minerals?
![Comparative hardness chart for common ore minerals and metals using Mohs and Knoop hardness scales. The chart helps users compare particle hardness with pump material hardness when assessing abrasive wear and selecting materials of construction.](./images/IIB-4.png#center "")
<div class="figure-label">Fig. 2.B.1 Approximate Comparison of Hardness Values of Common Ores and Minerals [1] </div>

<a id="fig2b2"></a>
### How are Solids Classified by Particle Size?
![The figure presents various solids classifications of boulders, cobbles, gravel, sand, silt and clay; including their measurements in millimeters, inches, U.S. Standard Mesh size, Tyler Mesh. Size ranges from 630 millimeters (24.8 inches) for large boulders down to less than 0.002 millimeters (less than 0.00008 inches). Footnotes provide reference to Tyler mesh designations being approximate equivalents to the ASTM E11 US standard mesh values, and solids classification are according to ISO 14688.](./images/solidsclassifiedbyparticlesize.png#center "")
<div class="figure-label">Fig. 2.B.2 Sieve Mesh Equivalents and Solids Classification</div>
