---
html_theme.sidebar_secondary.remove: true
---
(art22)=
# Article 22 - First reporting

:::{warning} Draft - preliminary, under review
Nothing here is final: tables, fields, data types and codelists may still change.
:::

**Specification version:** {specversion}`Article22`.

The descriptive data of the agglomerations, treatment plants and discharge points identified in the
{ref}`spatial-points` dataflow. Each table refers to them by their codes.

(art22-legal-scope)=
## What Article 22 asks for

Article 22(1) of Directive (EU) 2024/3019 asks Member States, assisted by the EEA, to set up data
sets on the implementation of the Directive and to keep them up to date. The Commission and the EEA
have access to them (Article 22(2)). This first reporting covers the data sets of points (a) to (d),
and part of points (e), (i) and (j).

:::{list-table} Data sets of Article 22(1) and the tables that hold them
:header-rows: 1
:widths: 8 46 20 26

* - Point
  - Data set
  - First due, then
  - Tables
* - (a)
  - Results of the monitoring of Article 21, including the parameters of Article 21(1)(a), and
    the results of the pass or fail tests of Annex I, Part C
  - 31 December 2028, every year
  - {ref}`art22-uwwtp`: treatment, performance, loads and concentrations
* - (b)
  - Percentage of urban wastewater collected and treated in accordance with Article 3
  - 31 December 2028, every year
  - {ref}`art22-agglomeration`, {ref}`art22-agglomerationuwwtp`
* - (c)
  - Implementation of Article 4(5), and the percentage of the urban wastewater load from
    agglomerations above 2 000 p.e. treated in individual systems
  - 31 December 2028, every year
  - {ref}`art22-agglomeration`, {ref}`art22-mssummary`
* - (d)
  - Number of samples collected, and number of samples that failed under Annex I, Part C
  - 31 December 2028, every year
  - {ref}`art22-uwwtp`
* - (e)
  - Measures to improve access to sanitation under Article 19, points (a) to (c), including the
    share of the population with access to sanitation in agglomerations of 10 000 p.e. and above
  - 12 January 2029, every 6 years
  - {ref}`art22-mssummary`
* - (i)
  - Areas identified as sensitive to eutrophication
  - 31 December 2030, as Article 7(2) updates them
  - {ref}`art22-dischargepoint`, the code of the area
* - (j)
  - Areas where the concentration or accumulation of micropollutants represents a risk for the
    environment or human health
  - 31 December 2030, as Article 8(2) updates them
  - {ref}`art22-dischargepoint`, the code of the area
:::

The other data sets of Article 22(1) are not part of this reporting: greenhouse gas emissions and
energy (f), measures under point 3 of Annex V (g), the results of wastewater surveillance under
Article 17 (h), plants using biomedia (k), and the monitoring of water reused for irrigation under
Article 21(1)(c) (l). Most of them are due by 31 December 2030.

Data that Member States report on pollutants under Regulation (EC) No 166/2006 (E-PRTR) is to be
taken into account for this reporting (Article 22(3)). The Commission may set the format of the
data sets of points (a) to (d) and (i) by implementing acts, and must do so for the others by
31 December 2028 (Article 22(4)).

:::{attention} To be decided
* Whether the data sets of points (f) to (l), and the rest of points (e), (i) and (j), are added to
  this dataflow or reported elsewhere.
* Point (e) is due every 6 years, the others every year: whether it stays in the yearly MSSummary.
:::

## Links to the spatial points

The names and locations of the agglomerations, treatment plants and discharge points are reported
once, in the spatial points dataflow. Article 22 refers to each object by its code: the code in
the Article 22 field equals the `thematicIdIdentifier` of a spatial points object of the expected
scheme. In the Agglomeration, UWWTP and DischargePoint tables, `thematicIdIdentifierScheme` gives
that scheme ({ref}`sp-cl-scheme`).

```{mermaid} /rUWWTD2024/Article22/mmd/Article22_SpatialLinks_Flowchart.mmd
:name: Article22_SpatialLinks_Flowchart
:caption: Article 22 - links to the spatial points, by thematicIdIdentifier and scheme - draft
:align: center
```

## Tables and fields

In the diagrams below, the spatial points tables are shown in green, with the fields an Article 22
code is matched against. A dashed arrow is such a link, labelled with the field that holds the
code. `[1]` marks a Required field and `[0..1]` an Optional or Conditional one. Each table page
gives the definition, condition and codelist of every field.

```{mermaid} /rUWWTD2024/Article22/mmd/Article22_Tables_Agglomerations_ClassDiagram.mmd
:name: Article22_Tables_Agglomerations_ClassDiagram
:caption: Article 22 - agglomerations, the plants serving them, and the national summary - draft
:align: center
```

```{mermaid} /rUWWTD2024/Article22/mmd/Article22_Tables_Plants_ClassDiagram.mmd
:name: Article22_Tables_Plants_ClassDiagram
:caption: Article 22 - treatment plants - draft
:align: center
```

```{mermaid} /rUWWTD2024/Article22/mmd/Article22_Tables_DischargePoints_ClassDiagram.mmd
:name: Article22_Tables_DischargePoints_ClassDiagram
:caption: Article 22 - discharge points - draft
:align: center
```


```{toctree}
:maxdepth: 1

Agglomeration
UWWTP
DischargePoint
AgglomerationUWWTP
MSSummary
Codelists
```
