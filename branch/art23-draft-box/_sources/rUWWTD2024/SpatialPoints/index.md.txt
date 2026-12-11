---
html_theme.sidebar_secondary.remove: true
---
(spatial-points)=
# Spatial points

:::{warning} Draft
A simplified UWWTD reporting proposal. It reuses WISE terms and fields where they help, but it is
not a copy of the WISE spatial data schema of the Water Framework Directive. The tables, fields
and codelists are not final. How Reportnet supports a dataflow that stays open for updates still
needs technical confirmation ({ref}`sp-oi-reportnet`).
:::

**Specification version:** {specversion}`SpatialPoints`. Each version is a release of the repository,
with its changes, the template database and the CSV files; see {ref}`spec-versions`.

The spatial points dataflow identifies and locates the agglomerations, urban wastewater treatment
plants and discharge points that the reporting under the revised Directive refers to. Each object
is reported here once, with its code, name and location. The Article 22 and Article 23 reporting
then refer to it by its code ({ref}`sp-references`).

The dataflow stays open. A Member State adds new objects, and updates existing ones, when
something changes. It is first opened together with the Article 23 dataflow, so that the codes
exist when the first national implementation programme is reported. Only the three tables below
are reported: no documents, metadata records, document links or file uploads.

```{mermaid} /rUWWTD2024/SpatialPoints/mmd/SpatialPoints_Overview_ClassDiagram.mmd
:name: SpatialPoints_Overview_ClassDiagram
:caption: Spatial points - overview - draft
:align: center
```

::::{grid} 3
:gutter: 1 2 3 3
:::{grid-item-card} {ref}`sp-agglomeration`
Code, name and representative point of each agglomeration.
:::
:::{grid-item-card} {ref}`sp-uwwtp`
Code, name, location and condition of each treatment plant.
:::
:::{grid-item-card} {ref}`sp-dischargepoint`
Code, name and location of each discharge point, and the treatment plant discharging there.
:::
::::

(sp-reporting)=
## Reporting

(sp-first-reporting)=
**First reporting.** The tables are prefilled with the objects already reported under Directive
91/271/EEC, every row with `wiseEvolutionType` = `noChange`. Their existing codes are reused where
they follow the WISE identifier rules ({ref}`sp-wise-identifier`); the other codes are converted,
keeping the original code ({ref}`sp-code-conversion`). The Member State:

* leaves a row as `noChange` to confirm it;
* sets a row to `change`, `deletion` or another value where something has changed
  ({ref}`sp-lifecycle`);
* adds a row with `creation` for each object not yet reported.

For the first delivery, lifecycle checks use the EEA-prepared migration baseline in place of the
accepted register. Baseline objects can therefore be confirmed with `noChange`, corrected,
retired or replaced before their first acceptance. New codes must also be distinct from baseline
codes. This exception does not make baseline codes available to Article 22 or Article 23: only
objects accepted through this dataflow can be referenced there.

The prefilled objects can be browsed on a map, with their quality-check flags, in the
{explorer}`data explorer <spatial/agglomerations.html>`. The prefill is provisional: it is made
from the reporting of reference year 2024, which is under Member State review, and is still under
development.

The accepted delivery puts these objects into the register. Using `noChange` for objects that were
reported before and have not been replaced follows the WISE GIS Guidance ({ref}`sp-sources`).

**Later updates.** After the first reporting, a Member State reports only the objects that are new,
changed or retired. Omitting an object means no change: leaving it out is never a deletion. If the
whole table has to be delivered again, rows left as they are stay `noChange`.

**A row is the complete object.** A reported row gives all the current values of the object, not
only those that changed. It is proposed that the reporting tables are prefilled with the accepted
values, so that the reporter only edits what has changed; whether Reportnet can do this has not
been verified ({ref}`sp-oi-reportnet`).

* An optional field left empty clears the value accepted earlier.
* The replaced codes are an exception: left empty, they mean that no new replacement is
  reported. They never remove a replacement accepted earlier.

**Codes and history are kept.** An object keeps its `thematicIdIdentifier` for as long as it
remains the same object; a new name, a corrected location or a change of condition does not change
it. An accepted object is never dropped, and its code is never reused. After an object is retired,
its code and history are kept centrally, and Article 22 and Article 23 reporting that referred to
it remains valid. The identifier scheme of each table is fixed ({ref}`sp-cl-scheme`).

(sp-code-conversion)=
### Converting existing codes into WISE identifiers

Some plant and agglomeration codes reported in earlier cycles do not meet the WISE identifier
rules. To keep the link with past reporting, the EEA converts each one into a compliant
`thematicIdIdentifier`, and keeps the link between the original code and the converted one.

Codes that already meet the rules are copied unchanged. The rest are converted by applying these
steps in order.

:::{list-table} Converting a code
:header-rows: 1
:widths: 6 50 44

* - Step
  - Rule
  - Example (before → after)
* - 1
  - Remove spaces at the start and end of the code.
  - `" FR123 "` → `FR123`
* - 2
  - Make all letters upper case.
  - `PTAGL014tp01` → `PTAGL014TP01`
* - 3
  - Replace accented letters with their plain letter (Ä → A, É → E, Ø → O, ß → SS).
  - `ATAG_8-MÖDLING` → `ATAG_8-MODLING`
* - 4
  - Replace every other character that is not allowed (anything other than A–Z, 0–9, `_` and
    `-`, such as `.` `/` `\` `,` `;` `:` and spaces inside the code) with a hyphen `-`.
  - `DEAG_MV55.20.2` → `DEAG_MV55-20-2`

    `CZ8108-644404-00575917-4/1U` → `CZ8108-644404-00575917-4-1U`
* - 5
  - Reduce repeated separators to one, keeping the first.
  - `FR1__XYZ1234--1` → `FR1_XYZ1234-1`
* - 6
  - Remove a separator straight after the country code.
  - `HU-AGGL-AIR064` → `HUAGGL-AIR064`

    `SE_AGGLO_1048` → `SEAGGLO_1048`
* - 7
  - Remove any separator at the end of the code.
  - `FR123_` → `FR123`
:::

**Why disallowed characters become a hyphen instead of being deleted.** A hyphen keeps the parts of
the code apart. If the full stop were deleted, `MV55.20.2` and `MV552.0.2` would both become
`MV552002`. Turning it into a hyphen keeps them distinct.

**What the conversion does not do.** The following cases are flagged for the Member State to
resolve, not fixed automatically:

* **Wrong or missing country prefix:** a code that does not start with the reporting country's
  code (`EL` for Greece, `UK` for the United Kingdom) is not changed.
* **Too long:** a code longer than 42 characters is not shortened.
* **Duplicates:** if two codes end up the same within a country, neither is changed. The Member
  State chooses new identifiers.

(sp-lifecycle)=
### What to report when something changes

The codes an object replaces, the replaced codes below, are reported in `predecessorsIdentifier`,
with their scheme in `predecessorsIdentifierScheme`, as in the WISE spatial data tables
({ref}`sp-sources`).

| Situation | What to report | `wiseEvolutionType` | `predecessorsIdentifier` |
| --- | --- | --- | --- |
| Nothing has changed | Nothing, or the prefilled row as it is | `noChange` | – |
| New object | The object, with a new code | `creation` | – |
| Name, location or other value changed | The object, same code | `change` | – |
| Facility closed or reopened | The object, with its new condition | `change` | – |
| Objects merged into a new one | The new object, with a new code | `aggregation` | The old codes |
| Object split into new ones | Each new object, with a new code | `splitting` | The old code |
| Object retired, not replaced | The object, same code | `deletion` | – |
| Retired object back in use | The object, same code | `reactivation` | – |

* **Retired codes stay.** An object that is merged, split or retired is not removed. Its code
  remains identifiable, so earlier reporting that refers to it can still be traced. The codes
  listed as replaced codes are treated as retired.
* **Replacements are reported once.** Only the new object lists the codes it replaces, in the
  delivery in which the change happens. Reporters do not fill in the reverse link; it is derived
  centrally. The history of an object is kept centrally and is not reported again.
* **Closing is not retiring.** A closed treatment plant or discharge point is reported as a
  `change` with `status` set to `disused` or `decommissioned`. It keeps its code and can be
  reopened in the same way.

Cases that are easy to get wrong:

1. **Merger.** XXAGG0101 and XXAGG0102 merge into a new agglomeration. Report XXAGG0150 with
   `aggregation` and `predecessorsIdentifier` = `XXAGG0101,XXAGG0102`. Do not report the two old
   agglomerations; they are retired with XXAGG0150 as their successor. A later rename of XXAGG0150
   is a `change` with `predecessorsIdentifier` left empty, which keeps the merger in its history.

   ```{mermaid} /rUWWTD2024/SpatialPoints/mmd/SpatialPoints_Example_Merger.mmd
   :name: SpatialPoints_Example_Merger
   :caption: Merger: the old agglomerations are retired; a later rename is a change
   :align: center
   ```

2. **Split.** Later, XXAGG0150, the agglomeration formed by the merger, splits into two. Report
   XXAGG0151 and XXAGG0152, each with `splitting` and `predecessorsIdentifier` = `XXAGG0150`, in the
   same delivery. Do not report XXAGG0150; it is retired with both as its successors, and its own
   merger history is kept.

   ```{mermaid} /rUWWTD2024/SpatialPoints/mmd/SpatialPoints_Example_Split.mmd
   :name: SpatialPoints_Example_Split
   :caption: Split: each new agglomeration lists the code it replaces
   :align: center
   ```

3. **Absorption.** XXAGG0110 absorbs XXAGG0111 and remains the same agglomeration. Report XXAGG0110
   as a `change`, with its new values, and `predecessorsIdentifier` = `XXAGG0111`. It keeps its
   code: in WISE, an `aggregation` produces a new object and must not reuse a replaced code. How
   this case is published to WISE is open ({ref}`sp-oi-wise`).

   ```{mermaid} /rUWWTD2024/SpatialPoints/mmd/SpatialPoints_Example_Absorption.mmd
   :name: SpatialPoints_Example_Absorption
   :caption: Absorption: the surviving agglomeration keeps its code
   :align: center
   ```

4. **Closure or retirement.** A treatment plant that closes is a `change` of condition, not a
   `deletion`. `deletion` is for an object that no longer exists and is not replaced; its code is
   kept and is not reused.

   ```{mermaid} /rUWWTD2024/SpatialPoints/mmd/SpatialPoints_Example_Closure.mmd
   :name: SpatialPoints_Example_Closure
   :caption: Closure: the plant still exists, so its condition changes
   :align: center
   ```

   ```{mermaid} /rUWWTD2024/SpatialPoints/mmd/SpatialPoints_Example_Retirement.mmd
   :name: SpatialPoints_Example_Retirement
   :caption: Retirement: the object no longer exists and nothing replaces it
   :align: center
   ```

(sp-lifecycle-rules)=
### Rules for changes and replacements

All the rows of a delivery are checked together against the accepted state before the delivery,
so the order of the rows does not matter. For the first delivery only, the EEA-prepared migration
baseline takes the place of that accepted state throughout these checks
({ref}`first reporting <sp-first-reporting>`). Later deliveries use the accepted register.

* **No change, change and retirement.** `noChange`, `change` and `deletion` apply only to an
  accepted object that is current, that is, not retired. A `noChange` row keeps the accepted code
  and location and lists no replaced codes; values missing from the earlier
  reporting, such as a name language, may be added under `noChange`.
* **Reactivation.** `reactivation` applies only to an object retired with `deletion`, not to one
  that has been replaced.
* **Predecessors.** Each replaced code must be an accepted, current object of the
  same country and the same table, other than the object itself. It must not also be reported in
  its own row of the delivery, nor be listed by another row, except by the other parts of the same
  split.
* **Mergers and splits.** An `aggregation` lists at least two codes. A `splitting` lists exactly
  one; all the new objects that list the same code are checked together as one split, and there
  must be at least two.
* **Absorption.** A `change` with replaced codes is accepted only in the Agglomeration table.
* **New codes.** `creation`, `aggregation` and `splitting` use a code never used before in the
  table, including retired codes.

(sp-references)=
## Use by Article 22 and Article 23 reporting

The Article 23 {ref}`art23-uwwtp` and {ref}`art23-agglomeration` tables refer to treatment plants
and agglomerations by `thematicIdIdentifier`, and Article 23 measures list them in `euUWWTPCode` or
`euAgglomerationCode`, without repeating their name or location. The
Article 22 reporting is expected to refer to agglomerations, treatment plants and discharge points
in the same way; its tables are not defined yet.

* A referenced code must already have been accepted in this dataflow, for the reporting country
  and the right object type. A new object is therefore reported here first.
* Reporting already accepted remains valid when an object later changes or is retired. References
  are not rewritten to point to successors.

(sp-location)=
## Locations

**Geometry.** Every object is located by `geometry`, a single point made of a latitude and
longitude pair in decimal degrees, as in the WISE spatial data tables. Use ETRS89 (EPSG:4258) or
WGS 84 (EPSG:4326), with at least four decimal places. Either system is accepted. No conversion
between the two systems or separate declaration of the system is required.

Use existing coordinates or read them from a map that provides latitude and longitude in either
system; no GIS file or metadata is needed. Use a full stop as the decimal separator, for example
`52.374031` and `4.889690`, and a negative longitude west of Greenwich. Four decimal places locate
a point to about 10 m; more are accepted.

| Decimal places | Precision |
| --- | --- |
| 3 | about 100 m |
| 4 | about 10 m |
| 5 | about 1 m |
| 6 | about 10 cm |

**Agglomerations.** The point represents the agglomeration; it is not its boundary. A point
already reported is kept where it still represents the agglomeration. A new agglomeration is
located by a point within its main settlement, chosen by the reporting authority. The location of
a treatment plant is not used in its place. An unsuitable earlier point is corrected as a
`change`, keeping the code.

**Treatment plants and discharge points.** The geometry is always required, whatever the
condition of the facility. A proposed treatment plant or discharge point is reported once its
location is known ({ref}`sp-oi-planned-location`). A closed facility keeps its known location.

A location is never filled with zero, or with the point of the agglomeration a facility serves.

(sp-names)=
## Names

Each object has one name, with its language, and optionally an English name:

* `nameText` is the name in the national language.
* `nameLanguage` is the language of `nameText`, as a three-letter code from the
  [ISO 639-2 vocabulary](https://dd.eionet.europa.eu/vocabulary/common/iso639-2/view) of the Eionet
  Data Dictionary, for example `fra` or `deu` ({ref}`sp-cl-language`).
* `nameTextInternational` is an English name, where one is already in use. No translation is
  required.

`nameText` and `nameLanguage` are required and `nameTextInternational` is optional, for
agglomerations, treatment plants and discharge points alike. This reuses the name fields of the
WISE spatial data definitions ({ref}`sp-sources`); it is a convention of this reporting, not a
requirement of the Directive. Where the earlier reporting did not give the language, the reporter
adds it the first time the object is updated.

A proposed treatment plant without an official name uses a working or descriptive name. When
the official name is assigned, update the name and keep the same identifier ({ref}`sp-uwwtp`).

## INSPIRE identifiers

The WISE code in `thematicIdIdentifier` is required for every object. Following the UML diagram
of 16 November 2026, `inspireIdLocalId` and `inspireIdNamespace` are required for agglomerations
and treatment plants. For discharge points they are given together where an INSPIRE identifier has
already been assigned to the same object, and left empty otherwise. `inspireIdVersionId` is
optional for all three ({ref}`sp-oi-uml-2026-11`).

(sp-data-types)=
## Data types

| Type | Meaning |
| --- | --- |
| `wiseIdentifier` | A WISE code, following the rules below |
| `string254` | Text of at most 254 characters |
| `point` | A point geometry: a latitude and longitude pair in decimal degrees, as in the WISE spatial data tables |
| `date` | A date, `YYYY-MM-DD` |
| `url` | A web address, starting with `https://` or `http://` |
| `integer` | A whole number |
| *codelist name* | A value from the codelist of that name ({ref}`sp-codelists`) |

Coordinates use a full stop as the decimal separator and no thousands separator, for example
`-8.61`, not `-8,61`.

`[0..n]` marks a field that accepts several values, separated by commas.

(sp-wise-identifier)=
### WISE identifiers

A `wiseIdentifier` is a string of at most 42 characters that, as defined for the WISE reporting of
the Water Framework Directive:

* starts with the ISO 3166-1 alpha-2 country code, except `EL` for Greece and `UK` for the United
  Kingdom;
* uses only upper case letters A to Z and digits 0 to 9;
* may use `_` or `-` as separators, but not immediately after the country code and not at the end;
* has no consecutive separators;
* is unique at national level, within the context to which it applies.

Valid: `FR123`, `FR1_XYZ1234_1`, `FR1-XYZ1234-1`, `FR1XYZ12341`. Not valid: `FR1__XYZ1234__1`,
`FRa123`, `FR123_`.

(sp-quality-checks)=
## Quality checks

The lifecycle checks compare the delivery with the accepted state before it. For the first
delivery only, read "accepted" in these checks as the EEA-prepared migration baseline
({ref}`sp-lifecycle-rules`); baseline codes also count as used when checking new codes.

:::{list-table}
:header-rows: 1
:widths: 80 20

* - Check
  - Severity
* - `thematicIdIdentifier` follows the WISE identifier rules
  - Blocker
* - `creation`, `aggregation` and `splitting` use a code never used in the table, including
    retired codes
  - Blocker
* - `noChange`, `change` and `deletion` refer to an accepted, current object
  - Blocker
* - A `noChange` row has no replaced codes
  - Error
* - A `noChange` row has the accepted location; a different location is a `change`
  - Error
* - `reactivation` refers to an object retired with `deletion` and not replaced
  - Blocker
* - Replaced codes are given with `aggregation` and `splitting`, and otherwise only with a
    `change` in the Agglomeration table
  - Error
* - Each replaced code is an accepted, current object of the same country and
    table, other than the object itself. It is not reported in its own row or replaced elsewhere
    in the delivery, except by other successors of the same split
  - Blocker
* - An `aggregation` lists at least two codes; a split lists one code, shared by at least two new
    objects
  - Error
* - `geometry` is given and is a valid single point
  - Blocker
* - `geometry` lies within the bounding box of the reporting country
  - Error
* - A discharge point lies within 10 km of the treatment plant in `groupingInstallation`
  - Warning
* - `thematicIdIdentifierScheme` is the scheme of the table ({ref}`sp-cl-scheme`), and
    `predecessorsIdentifierScheme` is the same scheme when `predecessorsIdentifier` is given and
    empty otherwise
  - Blocker
* - `groupingInstallation` is an accepted treatment plant of the same country
  - Blocker
* - `endLifespanVersion` is given with `deletion` and only then; it is not before
    `beginLifespanVersion`
  - Error
* - `designationPeriodEnd`, when given, is not before `designationPeriodBegin` (Agglomeration),
    and `validTo`, when given, is not before `validFrom` (UWWTP, DischargePoint)
  - Error
* - `zoneType` in the Agglomeration table and `status` in the UWWTP and DischargePoint tables
    are values of their codelists
  - Blocker
* - The latitude and longitude of `geometry` are not both zero
  - Error
* - A new or changed location has at least four decimal places
  - Error
* - A location taken over from the reporting under Directive 91/271/EEC has at least four decimal
    places
  - Warning
* - `inspireIdLocalId` and `inspireIdNamespace` are given for every agglomeration and treatment
    plant, and for a discharge point are both given or both empty
  - Error
* - `link`, when given, is a valid web address
  - Error
* - `nameText` and `nameLanguage` are given, and `nameLanguage` is in the ISO 639-2 vocabulary
  - Blocker
:::

Article 22 and Article 23 deliveries check that each referenced code has been accepted here, for
the reporting country and the right object type (Blocker), and warn when it has been retired.

(sp-sources)=
## Sources

The WISE definitions below are reused selectively. This dataflow is a simplified UWWTD proposal,
not a copy of the WISE spatial data schema.

* WISE spatial data, Eionet Data Dictionary dataset 3158, released 18 May 2017: tables
  [SubUnit](https://dd.eionet.europa.eu/datasets/latest/WISE_SpatialData/tables/SubUnit), the
  model for the Agglomeration table as a management zone,
  [MonitoringSite](https://dd.eionet.europa.eu/datasets/latest/WISE_SpatialData/tables/MonitoringSite),
  [RiverBasinDistrict](https://dd.eionet.europa.eu/datasets/latest/WISE_SpatialData/tables/RiverBasinDistrict)
  and
  [SurfaceWaterBodyLine](https://dd.eionet.europa.eu/datasets/latest/WISE_SpatialData/tables/SurfaceWaterBodyLine).
  All three use the same name fields.
* Name data elements: [`nameText`](https://dd.eionet.europa.eu/dataelements/76739), released
  3 December 2015;
  [`nameTextInternational`](https://dd.eionet.europa.eu/dataelements/76738), released
  3 December 2015; [`nameLanguage`](https://dd.eionet.europa.eu/dataelements/76740), released
  10 July 2019, whose values are the ISO 639-2 vocabulary.
* ISO 639-2 language vocabulary, Eionet Data Dictionary,
  [common/iso639-2](https://dd.eionet.europa.eu/vocabulary/common/iso639-2/view), released
  10 July 2019.
* INSPIRE condition of facility codelist,
  [ConditionOfFacilityValue](https://inspire.ec.europa.eu/codelist/ConditionOfFacilityValue),
  checked on 6 October 2026.
* WISE evolution type vocabulary, Eionet Data Dictionary,
  [WiseEvolutionTypeValue](https://dd.eionet.europa.eu/vocabulary/wise/WiseEvolutionTypeValue),
  released 28 September 2026.
* WISE GIS Guidance,
  [v7.0.6, 20 September 2023](https://cdr.eionet.europa.eu/help/WFD/WFD_780_2022/GISGuidance/WISE_GIS_Guidance.pdf),
  section "Life-cycle management".
* Water Framework Directive 4th-cycle data model review, a proposal,
  [commit 954c7c7](https://github.com/eeadata/WISE.WFD.Documentation/tree/954c7c742a6739c5edcd1c97131aeb24a85dd0b4/docs/DataModelReview),
  28 September 2026.

```{toctree}
:maxdepth: 1
:hidden:

Agglomeration
UWWTP
DischargePoint
Codelists
OpenIssues
```
