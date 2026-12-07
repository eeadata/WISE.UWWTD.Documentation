(art23-terminology)=
# Terminology

## Acronyms

:::{list-table}
:header-rows: 1
:widths: 20 80

* - Acronym
  - Meaning
* - aggl.
  - Agglomeration (Article 2(4))
* - C, NC, PD
  - Compliant, non-compliant, pending deadline - status values used in the draft codelists
    (see {ref}`art23-status-values`)
* - EEA
  - European Environment Agency
* - EPR
  - Extended producer responsibility
* - IS
  - Individual system (Article 2(28))
* - IUWMP
  - Integrated urban wastewater management plan (Article 5)
* - MS
  - Member State
* - NIP
  - National implementation programme (Article 23)
* - p.e.
  - Population equivalent (Article 2(10))
* - PRO
  - Producer responsibility organisation (Article 2(20))
* - RBMP
  - River basin management plan
* - SWO
  - Storm water overflow (Article 2(6))
* - UWWTD
  - Urban Wastewater Treatment Directive (EU) 2024/3019
* - UWWTP
  - Urban wastewater treatment plant
* - 1T, 2T, 3T, 4T
  - Primary, secondary, tertiary and quaternary treatment (Article 2(11) to 2(14))
:::

## Legal definitions

The following definitions from Article 2 of the Directive are used most in this section.

Agglomeration
: An area where the population, expressed in population equivalent, with or without economic
  activities, is sufficiently concentrated for urban wastewater to be collected and conducted to
  one or more urban wastewater treatment plants or final discharge points (Article 2(4)).

(art23-agglomeration-boundary)=
:::{admonition} Proposed, December 2026: the boundary of an agglomeration
:class: proposed-change

Not yet confirmed. An agglomeration is delimited by the concentration of population and economic
activity, not by the catchment of one treatment plant. One agglomeration per plant is possible
where it matches this definition. Contiguous built-up areas are not left out of an agglomeration
only because small plants or collection tanks serve them. An area that does not form an
agglomeration under this definition is outside the scope of the reporting.
See {ref}`art23-version-log`.
:::

Individual system
: A sanitation facility that collects, stores, treats or disposes of domestic wastewater from
  buildings or parts of buildings not connected to a collecting system (Article 2(28)).

Population equivalent (p.e.)
: 1 p.e. is the organic biodegradable load with a five-day biochemical oxygen demand (BOD5) of
  60 g of oxygen per day (Article 2(10)).

Producer responsibility organisation
: A nationally recognised organisation established to enable producers to fulfil their
  obligations under Articles 9 and 10 (Article 2(20)).

Secondary, tertiary and quaternary treatment
: Treatment that reduces biodegradable organic matter, that reduces nitrogen and/or phosphorus,
  and that reduces a broad spectrum of micropollutants, respectively (Article 2(12) to 2(14)).

Storm water overflow
: Discharge of untreated urban wastewater into receiving waters from combined sewers caused by
  precipitation or system failures (Article 2(6)).

## Terms used in the draft reporting format

National implementation programme (NIP)
: The programme each Member State establishes under Article 23. The reported tables summarise it
  and link to the full document (`programmeReference`).

Measure
: An action to reach or maintain compliance, or to renew, upgrade or replace existing
  infrastructure, reported in the {ref}`art23-measure` table with one or more measure types.

Capital expenditure
: Investment spending on a measure, without operational or maintenance costs, in millions of
  national currency, as in the Water Framework Directive. Reported per cycle and per source of
  financing in {ref}`art23-measurefinancing` (`totalCapitalExpenditure1stCycle`,
  `totalCapitalExpenditureAfter1stCycle`); their sum over the rows of a measure is the cost of the
  measure. See {ref}`art23-investments`.

Cycle
: A six-year period of the programme: the 1st cycle is 2028 to 2033, the 2nd 2034 to 2039 and the
  3rd 2040 to 2045. They coincide with the 4th to 6th cycles of the Water Framework Directive. See
  {ref}`art23-cycles`.

Funding status
: How far the money from a source of financing is secured: secured, applied for, planned, or not
  identified (`fundingStatus`).

Financing gap
: The cost of a measure, the sum of its capital expenditure, minus its secured financing. Calculated, not reported.

Expected date of compliance
: For a treatment plant, the year by which 12 months of compliant samples are expected
  (upper bound of `implementationPeriod` of a measure at the plant).

Organic design capacity
: The design capacity of a plant expressed in p.e. (`expectedCapacity`).

Derogation
: An extension of a deadline under Article 3(2), 6(3) or 7(4), reported in {ref}`art23-derogation`;
  an extension to preserve cultural heritage under Article 23(1), reported in
  {ref}`art23-culturalheritageextension`; or less stringent treatment under Article 6(4), reported
  in {ref}`art23-lessstringenttreatment`.

(art23-complete-collecting-system)=
:::{admonition} Proposed, December 2026: complete collecting system
:class: proposed-change

Not yet confirmed. The collecting system of an agglomeration is complete when all urban
wastewater generated in the agglomeration is collected and conducted to one or more treatment
plants, or is addressed by individual systems that meet the conditions of Article 4. A part of
the agglomeration served by its own collecting system and a small plant is collected.

Not yet decided:

* whether a small share of the load may remain uncollected, as in the assessment under Directive
  91/271/EEC, where up to 2 % and up to 2 000 p.e. was accepted;
* whether collection tanks emptied by truck to a treatment plant are individual systems.

Used for `article3_2` in {ref}`art23-derogation` and for the Article 3 shares in
{ref}`art23-selfassessment`. See {ref}`art23-version-log`.
:::

(art23-status-values)=
## Status values C, NC and PD

The codelist for plant and agglomeration status uses three main values:

* **C** - compliant;
* **NC** - non-compliant;
* **PD** - pending deadline, used where the relevant deadline has not yet passed.

The draft does not yet explain when each value applies, or how several applicable values are
reported. See {ref}`art23-oi-status`.

(art23-requirement-status)=
## Requirement status

Each field in the draft has one of three statuses:

Required
: Mandatory. The report cannot be completed without it.

Conditional
: Mandatory only when the stated condition, which depends on other reported data, is met.

Optional
: Desirable, but the report can be submitted without it.

In the class diagrams these statuses are shown as the attribute multiplicity, following the WISE
modelling conventions:

* `[1]` - exactly one value: a Required field;
* `[0..1]` - zero or one value: an Optional field, or a Conditional field, which is required
  only when its condition is met;
* `[1..n]` and `[0..n]` - one or many, and zero or many, distinct values. Multivalued fields are
  reported in Reportnet 3 as a comma-separated list of values.

The diagrams therefore do not distinguish Optional from Conditional fields; the field tables do,
and give the condition.

(art23-notation)=
## Notation, label and definition

Each field and each codelist value is described with the same three columns:

* **Notation** - the name used when reporting the field or value. Notations are written in
  camelCase, acronyms are written out in full, and the name of the table is not repeated in
  them: the contact name is `name` in the Contact table, not `contactName`.
* **Label** - a short human-readable name for the field or value.
* **Definition** - what the field or value means.

Field tables add the data type, the requirement status and any condition or codelist. Codelist
tables add notes. Notations are proposals and are not final ({ref}`art23-oi-naming`).

(art23-data-types)=
## Data types

The field tables use the WISE attribute types, as defined for the other WISE dataflows:

* **string*n*** - character string of at most *n* characters, UTF-8 encoded, for example
  `string100`. Plain **string** allows up to 4 000 characters;
* **nonNegativeValue** - a non-negative number. The unit follows in brackets, for example
  a load in p.e. or an amount in millions of national currency;
* **nonNegativeInteger** - a whole number of 0 or more;
* **Percentage** - a value in the interval [0, 100];
* **gYear** - a Gregorian year;
* **range** - a range of values, written as in the PostgreSQL range types following
  ISO 80000-2, for example `[2028,2033]` for the years 2028 to 2033 included. A bound left empty
  is open, for example `[,2036]`;
* **date** - a date in the format yyyy-mm-dd;
* **YesNo** - a yes or no answer, `yes` or `no`: a value of the {ref}`art23-cl-yesno` codelist, as
  in the Water Framework Directive;
* **Email** - an e-mail address, at most 250 characters, validated with a regular expression;
* **URL** - a web address, at most 2 100 characters, validated with a regular expression;
* **wiseIdentifier** - a WISE identifier of at most 42 characters, starting with the ISO 3166-1
  alpha-2 country code, used here for the codes of plants, agglomerations, documents and
  references;
* **documentCode** - a wiseIdentifier identifying a document of the {ref}`art23-documents-dataset`;
* **referenceCode** - a wiseIdentifier identifying a place within such a document, for example a
  chapter or a bookmark;
* **Attachment** - a file uploaded to Reportnet 3, at most 100 MB, as pdf, xlsx or docx;
* ***Codelist name*** - a value from the codelist of that name (see {ref}`art23-codelists`). As
  in the WFD 4th cycle, codelist names have no `_Enum` suffix.

These types are proposals for aligning Article 23 with the rest of WISE
({ref}`art23-oi-naming`).
