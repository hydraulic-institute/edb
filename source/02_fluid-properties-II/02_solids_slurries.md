-----
title: B) Solids and Slurries
tabtitle: Slurry Properties for Pump Systems | HI Data Tool 
date: December 11th, 2026
description: Explains the calculation of specific gravity of slurry mixutures and consideratiosn for slurry pumping and abrasive wear.
-----
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://datatool.pumps.org/fluid-properties-ii/solids"
  },
  "headline": "Slurry Properties for Pump Systems",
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
# Properties of Solids and Slurries 

When liquids contain solids the specific gravity of the mixture needs to be considered. The size and type of slurry will affect the abrasiveness and the type of slurry pump that is suitable. This section details methods to calculate specific gravity by concentration of solids, provides hardness values of common solids, and presents the class of pump appropriate for slurry types.

### Useful Formulas

**a)** The formula for specific gravity of a solids-liquids
mixture or slurry, S<sub>m</sub> is:

=+=
<span class= equation-label >(Eq. 2.B.1)</span>
$$ S_{m} = {{S_{s} · S_{l}} \over {S_{s} + C_{w}·(S_{l} - S{s})}} $$
=+=

Where:

- S<sub>m</sub> = specific gravity of mixture or slurry
- S<sub>l</sub> = specific gravity of liquid phase
- S<sub>s</sub> = specific gravity of solids phase
- C<sub>w</sub> = concentration of solids by weight
- C<sub>v</sub> = concentration of solids by volume

**Example:** If the liquid has a specific gravity of 1.2
and the concentration of solids by weight is 35% with
the solids having a specific gravity of 2.2 then:

=+=
$$ S_{m} = {{2.2 × 1.2} \over {2.2 + 0.35 × (1.2 - 2.2)}} = 1.43 $$
=+=

**b)** Basic relationships among concentration and
specific gravities of solid liquid mixtures are shown
below.

![](./images/CSG.png#center "")
<div class="figure-label">(Fig. 2.B.1)</div>

Where pumps are to be applied to mixtures which are both corrosive and abrasive, the predominant factor causing wear should be identified and the materials of construction selected accordingly. 
This often results in a compromise and in many cases can only be decided as a result of test or operational experience.
<a href="https://www.pumps.org/?s=ANSI%2FHI+12.1-12.6-Rotodynamic+Centrifugal+Slurry+Pumps+for+Nomenclature%2C+Definitions%2C+Application%2C+and+Operation" target="_blank">ANSI/HI 12.1-12.6 – Rotodynamic Centrifugal Slurry Pumps</a> contains more information regarding the operation 
and applications of slurry pumps.

For any slurry pump application a complete description
of the mixture components is required in order to select 
the correct type of pump and materials of construction.

=+=
<span class= equation-label >(Eq. 2.B.2)</span>
$$ C_{w} = {weight\, of\, dry\, solids \over { weight\, of\, dry\, solids\, + weight\, of\, liquid\, phase }} $$
=+=

=+=
<span class= equation-label >(Eq. 2.B.3)</span>
$$ C_{v} = {volume\, of\, dry\, solids \over { volume\, of\, dry\, solids\, + volume\, of\, liquid\, phase }} $$
=+=

A nomograph for the relationship of concentration
to specific gravity of dry solids in water is shown in
Figure 2.B.3.

**c)** Slurry flow requirements can be determined from
the expression:

=+=
<span class= equation-label >(Eq. 2.B.4)</span>
[units = us]
$$ Q_{m} = {{4 · [dry\, solids\, (in\, tons\, per\, hour)]} \over {C_{w} · S_{m}}} $$
=+=

=+=
<span class= equation-label >(Eq. 2.B.4)</span>

[units = metric]
$$ Q_{m} = {{0.9085 · [dry\, solids\, (in\, tons\, per\, hour)]} \over {C_{w} · S_{m}}} $$
=+=

Where:

- Q<sub>m</sub> = slurry flow <units us = "(gallons per minute)" metric = "(m^3^/h)"/>
- 1 ton = 2000 lbs

Example: If 2,400 tons of dry solids is processed in 24
hours in water with a specific gravity of 1.0 and the
concentration of solids by weight is 30% with the
solids having a specific gravity of 2.7 then:

=+=
$$ S_{m} = {{2.7 × 1.0} \over {2.7 + 0.3 × (1 - 2.7)}} = 1.23 $$
=+=

=+=
[units = us]
$$ Q_{m} = {{4 × 100} \over {0.3 × 1.23}} = 1,084\,GPM $$
=+=

=+=
[units = metric]
$$ Q_{m} = {{0.9085 × 100} \over {0.3 × 1.23}} = 246\,m^{3}/h $$
=+=

=^=
title: Rotodynamic Centrifugal Slurry Pumps
description: This standard offers a basic educational overview on rotodynamic (centrifugal) slurry pumps, design and application considerations related to the selection of the right pump for a specific industry including pump installation as well as operation and maintenance procedures.
image: ./images/ANSI-12.1-12.6-slurry.png
url: https://www.pumps.org/?s=ANSI%2FHI+12.1-12.6-Rotodynamic+Centrifugal+Slurry+Pumps+for+Nomenclature%2C+Definitions%2C+Application%2C+and+Operation
price: 205.00
hide_price: true
=^=

**d)** Abrasive wear:

Wear increases rapidly when the particle hardness
exceeds that of the metal surfaces being abraded.
Always select metals with a higher relative hardness
to that of the particle hardness. There is little to be
gained by increasing the hardness of the metal
unless it can be made to exceed that of the particles.
The effective abrasion resistance of any metal will
depend on its position on the mohs or knoop
hardness scale. The relationships of various common
ore minerals and metals is shown in Figure 2.B.2.

Wear increases rapidly when the particle size increases.
The life of the pump parts can be extended
by choosing the correct materials of construction.

Sharp angular particles cause about twice the wear
of rounded particles.

Austenitic manganese steel is used when pumping
large dense solids where the impact is high.

Hard irons are used to resist erosion and to a lesser
extent impact wear.

Elastomeric materials are used when pumping concentrations
of fine material but total head is usually
restricted to about <units us = "100 ft. per stage." metric = "30 m per stage."/>

Castable ceramic materials have excellent resistance
to cutting erosion but impeller tip velocities
are usually restricted to <units us = "100 ft/s." metric = "30 m/s."/> 

Classification of pumps according to particle size is
shown in Figure 2.B.4.

### Approximate Comparison of Hardness Values of Common Ores and Minerals [1]

![](./images/IIB-4.png#center "")
<div class="figure-label">(Fig. 2.B.2)</div>

### Nomograph of the Relationship of Concentration to Specific Gravity in Aqueous Slurries [2]

![](./images/IIB-5.png#center "")
<div class="figure-label">(Fig. 2.B.3)</div>

### Classification of Pumps According to Solid Size [3]

![](./images/IIB-6-new.jpg#center "")
<div class="figure-label">(Fig. 2.B.4)</div>

### References
1. Hydraulic Institute, Engineering Data Book, Second Edition, 1990, Figure IIB-4.
2. Hydraulic Institute, Engineering Data Book, Second Edition, 1990, Figure IIB-5.
3. Hydraulic Institute, Engineering Data Book, Second Edition, 1990, Figure IIB-6.
