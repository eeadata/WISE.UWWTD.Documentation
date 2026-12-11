(art23-timing)=
# Reporting timing and reference dates

:::{warning} Draft
This is a draft. It may still change.
:::

## Article 23 deadlines

The deadlines set by Article 23 for the national implementation programme. Deadlines set by other
articles, such as the lists of sensitive areas and the compliance deadlines of Articles 3 to 8, are
not listed here: where the programme reports on them, the reference date is given with the field
({ref}`art23-reference-dates`).

:::{list-table} Article 23 deadlines
:header-rows: 1
:widths: 20 58 22

* - Date
  - Obligation
  - Provision
* - 31 July 2027
  - Transposition of Articles 2 to 11 and 14 to 26, including Article 23, into national law.
  - Article 33(1)
* - 1 January 2028
  - Establish the first programme and submit it to the Commission, unless compliance with
    Articles 3 to 8 is demonstrated. Article 17 of Directive 91/271/EEC and Implementing Decision
    2014/431/EU {footcite:p}`uwwtdImplementingDecision2014431` apply until this date.
  - Articles 23(1), 23(2), 32(7)
* - At least every 6 years
  - Update the programme and submit it by 31 December of the year of the update, unless
    compliance with Articles 3 to 8 is demonstrated.
  - Article 23(3)
* - Year of a cultural heritage update
  - Submit the updated programme by 31 December of that year.
  - Article 23(1)
:::

## Interim targets for tertiary and quaternary treatment

The share of plants or agglomerations that must meet the requirements by each date:

:::{list-table} Interim and final targets under Articles 7 and 8
:header-rows: 1
:widths: 16 21 21 21 21

* - By 31 December
  - Article 7(1): plants of 150 000 p.e. and above not applying tertiary treatment on
    1 January 2025
  - Article 7(3): agglomerations of 10 000 p.e. and above discharging into sensitive areas
  - Article 8(1): plants of 150 000 p.e. and above
  - Article 8(4): agglomerations of 10 000 p.e. and above discharging into risk areas
* - 2033
  - 30 %
  - 20 %
  - 20 %
  - 10 %
* - 2036
  - 70 %
  - 40 %
  - –
  - 30 %
* - 2039
  - All plants of 150 000 p.e. and above
  - 60 %
  - 60 %
  - 60 %
* - 2045
  - –
  - All
  - All
  - All
:::

These years are the values of `contributionPeriod` in {ref}`art23-mssummary`.

(art23-cycles)=
## Cycles

The programme is updated at least every six years (Article 23(3)). Its cycles are fixed six-year
periods that coincide with the cycles of the Water Framework Directive, so that the capital
expenditure of a measure can be compared with, or reused in, the programme of measures under that
Directive. The third cycle ends with the final deadlines of the Directive in 2045.

:::{list-table} Cycles of the programme and of the Water Framework Directive
:header-rows: 1
:widths: 22 22 26 30

* - Programme
  - Years
  - Water Framework Directive
  - Capital expenditure in the first programme
* - 1st cycle
  - 2028 to 2033
  - 4th cycle
  - `totalCapitalExpenditure1stCycle`
* - 2nd cycle
  - 2034 to 2039
  - 5th cycle
  - `totalCapitalExpenditureAfter1stCycle`, for the 2nd and 3rd cycles together
* - 3rd cycle
  - 2040 to 2045
  - 6th cycle
  - (included in `totalCapitalExpenditureAfter1stCycle`)
:::

The first programme splits the capital expenditure of a measure in two: the 1st cycle, and
everything after it, from 2034 to 2045. The 2nd and 3rd cycles share one field,
`totalCapitalExpenditureAfter1stCycle`.

As in the Water Framework Directive, the fields are named after the cycle of the programme, and
the field names of later programmes follow the cycle they report on: the second programme reports
the 2nd cycle and the expenditure after it. Only capital expenditure is reported; the current
expenditure of the Water Framework Directive has no equivalent here.

(art23-reference-dates)=
## Reference dates in the reporting format

:::{list-table} Reference dates used in the tables
:header-rows: 1
:widths: 28 44 28

* - Date or period
  - Used for
  - Table and fields
* - `situationAt`
  - Date of the reported situation, for example the date the programme was approved or the date
    of the decision not to establish one.
  - {ref}`art23-mssummary`
* - 1 January 2028
  - The reporting guidance states that compliance is self-reported "as at" this date in the first
    programme.
  - {ref}`art23-selfassessment`: the Article 3 to 8 self-assessment fields
* - 1 January 2025
  - Numbers and loads justifying deadline extensions (set by the Directive).
  - {ref}`art23-derogation`
* - "Reference year"
  - Status of plants and agglomerations. Not defined in the reporting guidance.
  - `status` in {ref}`art23-uwwtp` and {ref}`art23-agglomeration`
* - Expected date of compliance
  - Projected loads and shares.
  - `expectedLoad` in {ref}`art23-uwwtp` and {ref}`art23-agglomeration`,
    `expectedLoadCollected`, `expectedLoadIndividualSystems`
* - Expected years
  - Start of works, and completion or compliance, of each measure.
  - `implementationPeriod` in {ref}`art23-measure`
* - 1st cycle, 2028 to 2033, and after it
  - Split of the capital expenditure of each measure.
  - `totalCapitalExpenditure1stCycle`, `totalCapitalExpenditureAfter1stCycle` in
    {ref}`art23-measurefinancing`
:::

Which period the first programme should describe, and whether measures should cover the whole
period to 2045, are open questions ({ref}`art23-oi-reference-dates`).

## After the first programme

According to the reporting guidance, the {ref}`art23-derogation` table is reported in the first
programme and afterwards only if derogation requests change. The Directive requires the programme
itself to be updated at least every six years.

Extensions to preserve cultural heritage are not part of the first programme. A Member State that
establishes during implementation that cultural heritage makes the deadline of Article 3(2) or
6(3) impossible to meet in specific areas updates its programme, and reports the agglomerations
concerned in {ref}`art23-culturalheritageextension`, by 31 December of the year of the update.

```{footbibliography}
```
