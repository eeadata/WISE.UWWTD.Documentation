# Filling the Article 23 tables from a source: the fill guide

This guide is for AI agents that fill the `Article23` tables from a source, such as a national
website, a report or a spreadsheet. Read [AGENTS.md](../AGENTS.md) first: its section "Preparing
data for Reportnet 3" still applies. This guide settles the choices that section leaves open, so
that two agents given the same source produce the same workbook. Where the two differ, this guide
wins for Article 23.

The `Article23` dataflow is a draft. This guide follows it and changes with it.

Two agents still read a source differently. The aim is the same structure, codes and conventions,
so that what remains is a difference of judgement and shows in `_review`.

## The files

* This page: the rules on rows, codes, ratings, agent columns and sources.
* [Article23-fill.csv](Article23-fill.csv): one row per field of every table, and one per agent
  column. Read it before filling a table. Its columns:
  - `fill`: who gives the value.
    - `source`: the source only. A value needs a row on the `Sources` sheet, unless it is the
      `default`.
    - `agent`: a code the agent makes, by the rules of [Codes](#codes).
    - `derived`: follows from other values of the delivery by the rule in `how`. No `Sources` row.
    - `person`: left empty by the agent, for the person who reports.
    - `column`: an agent column; `default` names the field it follows.
  - `default`: the value to write when the source is silent, where there is one. Otherwise the
    field is left empty.
  - `how`: the rule for the field.
* `python reference/schema/review.py lint <workbook.xlsx> Article23 --country XX`: checks a review
  workbook against this guide. See [The lint check](#the-lint-check).

## The rows of each table

| Table | Rows |
| --- | --- |
| `MSSummary` | One row, always. |
| `SelfAssessment` | One row, always, even when the source gives no value. |
| `Derogation` | Three rows, always: `article3_2`, `article6_3`, `article7_4`, in that order. |
| `CulturalHeritageExtension` | One row per agglomeration the source names for it. Often none. |
| `LessStringentTreatment` | One row per agglomeration the source names for it. Often none. |
| `Measure` | See [Measures](#measures). |
| `MeasureFinancing` | At least one row per measure, in the order of the `Measure` sheet. |
| `UWWTP` | One row per plant named in `Measure.euUWWTPCode`, no other; sorted by code. |
| `Agglomeration` | One row per agglomeration in `Measure.euAgglomerationCode`; sorted by code. |
| `dcMetadata` | One row. |
| `Reference` | One row per place cited by a `...Reference` field, sorted by code. |
| `Document` | The documents cited by `Reference`, then the others of the programme; by code. |
| `Contact` | One row, left empty for the person. |

A row the rules require but the source says nothing about stays on the sheet with its key, and
the rest empty: a `SelfAssessment` row with no values, a `Derogation` row with `derogationType`
only.

## Measures

### What is one measure

* **A measure the source plans** is one row, grouped as the source groups it. A measure the
  source states for five plants together is one row with five codes; five measures the source
  lists one by one are five rows.
* **A national measure**, such as a law, a register or a funding programme, is one row with
  `geographicalCoverage` = `national` and no codes.
* **Candidate measures**, only when the person asks for as much filled as possible (AGENTS.md):
  - one row per plant per rule of the source, or per agglomeration for a rule on collecting
    systems;
  - two rules that hit the same plant with the same deadline make one row with every type, for
    example `upgradeTertiaryNitrogenPhosphorus`, not one row for N and one for P;
  - two rules with different deadlines make two rows;
  - `_rule` gives the rule, and `measureReference` the place in the source that states it.
* Do not split a measure by year, by funding source or by cost item. Money is split in
  `MeasureFinancing`.

### The order of the Measure sheet

Sort the measures by:

1. `geographicalCoverage`: `national` first, then `listedObjects`;
2. the first value of `uwwtdMeasureType`, in the order of its code list
   (`reference/codelist/UWWTDMeasureType.csv`);
3. the first code of `euUWWTPCode`, then the first code of `euAgglomerationCode`, empty last;
4. `measureName`.

Several values in one field are written in the order of their code list (codes) or sorted
(object codes).

## Codes

`<CC>` is the country code at the start of every identifier (`EL` for Greece). Every code is a
WISE identifier: capitals, digits, `_` or `-` between them, at most 42 characters.

* `measureCode`:
  - `<CC>M-<id>` when the source gives every measure its own identifier: `<id>` is that
    identifier in capitals, any other character replaced by `-`;
  - `<CC>M-<NNNN>` otherwise, and for every candidate measure: `XXM-0001`, numbered in the order
    of the `Measure` sheet, from 0001, without gaps.
* `referenceCode`: `<CC>R-<NNN>`, `XXR-001`, numbered in the order of first citation (below).
* `documentCode`: `<CC>D-<NNN>`, `XXD-001`, numbered in the order of first citation by
  `Reference`, then the documents no reference cites.

**The order of first citation:** go through the sheets in the order of the workbook (`MSSummary`
to `Agglomeration`), each sheet from top to bottom and each row from left to right. The first
`Reference` code met is `XXR-001`, the next new one `XXR-002`. Documents are then numbered in the
order of the `Reference` rows that cite them.

The codes of plants and agglomerations are those of the spatial points tables (AGENTS.md). A code
of the source that is not there goes in `_sourceCode`, and the field stays empty.

## Ratings in `_review`

Every row with a value has a `_review`: a rating, a space, a hyphen, a space, then the reasons,
separated by `; `. The first reason is the one that sets the rating.

```text
Check - uwwtdMeasureType mapped from "phosphorus removal"; start year not given
```

* `Good`: every reported value of the row is stated by the source for this object, and has its
  `Sources` row. Nothing is mapped loosely, converted or substituted.
* `Check`: a value rests on a step the person should confirm: a term mapped to a code, a code
  converted, a current value used for an expected one, a draft document, a candidate measure.
* `Weak`: the row may not belong, or most of it is missing: a candidate whose object may already
  comply, a code not in the spatial points tables, a row kept only because the rules require it.

Rate a row by its worst value. A candidate measure is `Check` at best.

## Agent columns

Use the agent columns of [Article23-fill.csv](Article23-fill.csv) (`fill` = `column`), with their
names and after the field they name, and no others. A column with no value on any row is left
out. When something else needs saying, say it in `_review` or on the `Sources` sheet.

An agent sheet, such as `_candidates`, has a name that starts with `_` and comes after the table
sheets.

## Sources

One row on the `Sources` sheet per value of a `source` field, unless it is the field's `default`:

* `sheet`, `row` and `field`: the cell, with `row` the row number of the sheet (the first data row
  is 2);
* `source`: the address of the page or document, with the page or table within it;
* `quote`: the words of the source that give the value, in its language, at most about 300
  characters;
* `note`: how the value was taken from the quote, when it is not copied as it stands: a mapping,
  a conversion, a sum stated by the source.

Several cells with the same source and quote, such as the type of 200 candidate measures, still
get one row each.

## The ReadMe sheet

`ReadMe` has the fixed structure of AGENTS.md ("Step 1: the layout of the review workbook").
Give its five sections in the `readme` object of the JSON file of `review.py write`: `source`,
`scope`, `candidates`, `assumptions` and `questions`. `review.py write` refuses the file when one
is missing or empty, and writes the guide and its commit itself. For Article 23:

* `scope`: the tables the source fills and those it leaves empty, and its date or version;
* `candidates`: `None` when no candidate measures were made; otherwise the rules, with the number
  of measures each makes, and those whose objects may already comply;
* `assumptions`: each assumption once, with the fields and roughly how many rows it touches;
* `questions`: one line per decision, naming the sheet and field.

Anything else goes in `notes`, after the five sections.

## The steps

1. Fill the rows by the rules above and [Article23-fill.csv](Article23-fill.csv), into the JSON
   file of `review.py write`.
2. `python reference/schema/review.py write <rows.json> <workbook.xlsx> --csv <dir>`
3. `python reference/schema/validate.py Article23 <dir> --country XX --spatial <spatial> --json
   <report.json>`, then `review.py write` again with `--validation <report.json>`.
4. `python reference/schema/review.py lint <workbook.xlsx> Article23 --country XX --json
   <lint.json>`, and fix what it reports in the rows, not in the workbook.
5. `review.py write` again with `--validation <report.json> --lint <lint.json>`, so that `ReadMe`
   shows the results of both checks.
6. Check the round trip with `review.py read` (AGENTS.md).

## The lint check

`review.py lint` reads the workbook, as the person would receive it. Errors break the layout of
AGENTS.md or a rule of this guide; warnings are departures to look at.

Errors:

* a sheet missing or misnamed, `ReadMe` not first, `Sources` not last but for `_` sheets;
* `ReadMe` without its `Guide` line, or without the five sections of `About this workbook`, in
  order and not empty;
* a table sheet whose first column is not `_review`, or whose other headers are not the fields of
  the table in order, with agent columns starting with `_`;
* a row with values and without a `_review` of the form `Good|Check|Weak - reasons`;
* a code not of the form of [Codes](#codes), or not starting with the country code given;
* a value in a `person` field;
* a `source` field with a value, other than its `default`, and no `Sources` row for its cell;
* a `Sources` row whose cell does not exist, or without `source`;
* a `Derogation` sheet without its three rows in order; `MSSummary`, `SelfAssessment` or
  `dcMetadata` without exactly one row;
* `geographicalCoverage` that does not follow `euAgglomerationCode`.

Warnings:

* an agent column that is not in [Article23-fill.csv](Article23-fill.csv), or not after its field;
* `<NNNN>` measure codes not numbered from 0001 in the order of the sheet;
* measures not in the order of [The order of the Measure sheet](#the-order-of-the-measure-sheet);
* reference and document codes not numbered in the order of first citation;
* `UWWTP` or `Agglomeration` rows for objects no measure names, or objects of measures without a
  row; rows not sorted by code;
* a `Reference` that no field cites;
* values of one field not in the order of their code list, or object codes not sorted;
* a candidate measure (with `_rule`) rated `Good`;
* a `Sources` row without `quote`;
* `ReadMe` without the results of the lint check (`--lint`).

The check does not judge whether a value is right. That is the person's review.
