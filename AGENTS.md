# Notes for AI agents

This repository documents the reporting under the Urban Waste Water Treatment Directive: the
compliance algorithm of Directive 91/271/EEC, and the electronic reporting of the revised Directive
(EU) 2024/3019 (rUWWTD). For the rUWWTD it defines two Reportnet 3 dataflows:

* `SpatialPoints`: the agglomerations, treatment plants and discharge points;
* `Article23`: the national implementation programmes.

Both are drafts. Their field names, code lists and conditions can still change.

This file is also published with the documentation, at
<https://eeadata.github.io/WISE.UWWTD.Documentation/AGENTS.md>, and the site's `llms.txt` points
to it. Its paths are relative to the repository,
<https://github.com/eeadata/WISE.UWWTD.Documentation>: clone it to run the scripts.

## Where things are

| Path | Content |
| --- | --- |
| `reference/schema/` | The tables and fields of each dataflow, one CSV per table. See its [README](reference/schema/README.md) |
| `reference/schema/datasets.csv` | Every table: its dataflow, Reportnet 3 dataset, page and key |
| `reference/codelist/` | The code lists, one CSV each; `codelists.csv` lists them. See its [README](reference/codelist/README.md) |
| `reference/versions.csv` | The version of each dataflow specification. See [reference/README.md](reference/README.md) |
| `docs/` | The documentation (Sphinx, MyST Markdown). `docs/rUWWTD2024/` for the rUWWTD |
| `docs/_ext/` | Sphinx extensions that render the field tables and code lists from `reference/` |
| `agents/` | Fill guides: how to fill the tables of a dataflow from a source, field by field. See [agents/Article23.md](agents/Article23.md) |
| `explorer/` | The data explorer (Observable Framework). See its [README](explorer/README.md) |
| `temp/`, `prefill/` | Ignored by git. Working files, and any Member State data |

## Rules

* **`reference/` is the single source.** The field tables and code lists in the documentation, the
  explorer and the template databases are all generated from its CSV files. To change a field or a
  code, edit the CSV, never the generated tables in `docs/`.
* **A change in `reference/` needs a version bump** in `reference/versions.csv`, at the level that
  `python reference/versioning.py report origin/main` says. Do not create version tags: the
  workflow makes them.
* **Read the definitions from the CSV files**, not from the documentation pages. Cells in `label`,
  `definition` and `condition` hold MyST markup: reduce ``{ref}`label` `` to the title of its
  target and `` `text` `` to `text` when you need plain text.
* **Keep Member State data out of git.** Prefills and filled tables go in `temp/` or outside the
  repository.
* **`docs/rUWWTD2024/*/OpenIssues.md` are internal working notes.** They are left out of the
  published build. Do not link to them from other pages.

## Commands

Python 3; the scripts in `reference/` use the standard library only.

```sh
python reference/schema/check.py               # the CSV files agree with each other
python reference/schema/template.py --check    # the template databases can be built
python reference/schema/package.py --check     # tables pack into Reportnet 3 zip files
python reference/schema/validate.py --check    # the checks of filled tables work
python reference/schema/review.py --check      # the review workbook reads back
python reference/versioning.py report origin/main
pip install -r docs/requirements.txt
sphinx-build -n --keep-going -b html docs _build/html
```

On every pull request the workflow runs the five `--check` commands, `versioning.py check` (which
fails where `report` shows a change without its version bump) and a Sphinx build. Run them after a
change. The workflow's Sphinx build does not fail on warnings, so run the stricter build above and
fix the warnings it gives on the pages you changed.

## Preparing data for Reportnet 3

An agent can turn data from a source, such as a national website, a report or a spreadsheet, into
files ready to upload. It prepares the files only. A person uploads them on the Reportnet 3 portal
(<https://reportnet.europa.eu>), checks the result of the portal's validation, and releases the
data. Do not upload through the Reportnet 3 API.

**For Article 23, also follow the fill guide, [agents/Article23.md](agents/Article23.md), and its
rules per field, [agents/Article23-fill.csv](agents/Article23-fill.csv).** They settle what this
section leaves open (what one measure is, the codes, the order of the rows, the ratings, the agent
columns, the sources), so that agents given the same source produce the same workbook.

### The structure of the files

`python reference/schema/package.py <dataflow> <input> <out-dir>` writes them from a folder of
table CSVs or a filled template database, and follows the rules below. See
[reference/schema/README.md](reference/schema/README.md#zip-files-for-reportnet-3).

* **One zip per Reportnet 3 dataset.** The `dataset` column of `datasets.csv` names it. `Article23`
  has three: `DescriptiveDataset`, `DocumentsDataset` and `PrivateDataset`. `SpatialPoints` has
  one, with an empty `dataset`.
* **One CSV per table in the zip**, named after the table: `Measure.csv`. A table shown in several
  parts in the documentation (rows with a `group` in `datasets.csv`) is still one CSV.
* **The header is exactly the table's field list:** every `notation` of `<dataflow>/<table>.csv`,
  in that order and with that spelling. Reportnet 3 refuses a file with a column missing, a column
  added, or a name spelled differently, and cancels the import with "Import files contain incorrect
  headers". Add a field you have no value for as an empty column.
* **UTF-8**, one row per record, quoted as needed.
* **Values:**
  - a code: the `notation` of its code list in `reference/codelist/<type>.csv`, never the label;
  - a date: `yyyy-mm-dd`, without a time;
  - a number: a full stop as decimal separator, without thousands separators or units;
  - no value: an empty cell;
  - several values in a field with a multiplicity (`0..n`, `1..n`): one cell, the values separated
    by commas, the cell quoted;
  - a geometry (`geometry` in `SpatialPoints`): a GeoJSON Feature that carries its coordinate
    system in `properties.srid`, on one line in the cell, for example:

    ```json
    {"type": "Feature", "geometry": {"type": "Point", "coordinates": [10.0000, 50.0000]},
     "properties": {"srid": "4326"}}
    ```

    Coordinates are longitude then latitude. Reportnet 3 accepts WKT or a bare GeoJSON geometry
    without an error, but stores the field empty.
* **Keys:** the `primaryKey` of `datasets.csv` is unique within its table. A field that holds the
  key of another table (`measureCode` in `MeasureFinancing`, the `documentCode` and `referenceCode`
  fields) must match a row of that table, in the same delivery.

### Filling the tables from a source

* Take values from the source; do not guess. Leave a field empty when the source does not give it,
  even a Required one, and list it for the person who reports.
* Look for data beyond the pages: a website may hold registers or tables in its downloads or in the
  scripts of its pages. Search for the forms the country's codes take, not only for the country
  code followed by digits: a code may have letters after the country code, as in `XXAG0001-01`.
* Reported fields hold what the source says, nothing else. The agent's own comments (that a value
  is a proposal, where it came from, what to check) go in `_review`, an agent column or the
  sources, never in `remarks`, `title`, `description` or another reported field. Leave
  `dcMetadata` to the person who reports, except what the source states.
* A measure is an action the source plans: for named plants or agglomerations, or for the whole
  country. By default, do not make measures by applying the obligations of the Directive to a list
  of plants or agglomerations: their priority, status and period would be the agent's. When the
  source only names candidates, without those facts, list them on an agent sheet (`_candidates`)
  for the person, not in `Measure`. `Agglomeration` and `UWWTP` then list only the objects of
  measures.
* **Candidate measures, when the person asks for them.** The person may ask for as much filled as
  possible. Then make candidate measures by applying a rule the source states (a threshold and a
  deadline, such as phosphorus removal at plants of 10 000 p.e. and more by 2045) to a register the
  source gives, and fill their plants and agglomerations:
  - name the rule and where the source states it in `_review` and the sources, and cite it in
    `measureReference` through a row of `Reference`;
  - rate every such row `Check` at best, and `Weak` when the object may already comply or its
    code is not in the spatial points tables;
  - take the completion year from the deadline and leave the start year open (`[,2045]`);
    `implementationStatus` = `planned` where the source says the programme is in preparation;
  - leave `prioritisation`, `costStatus` and the amounts empty unless the source gives them;
  - a current value used for an expected one (a current load as `expectedLoad`) is said so in
    `_review`;
  - say on `ReadMe` that the measures are candidates, and which may not be needed.
* Map the source's terms to code list values by their definitions. When no value fits, leave the
  field empty and say why; do not add a code.
* Record where each value came from (a page, a document, a table of the source) in a working file
  next to the tables, not in the reported fields, unless a field asks for a reference.
* Use the codes of the spatial points dataflow. In Article 23, `euUWWTPCode` and
  `euAgglomerationCode` hold the `thematicIdIdentifier` of a plant or agglomeration in the spatial
  points tables. A code from another source, such as a national register, may differ: a suffix, a
  separator, another numbering. Check each code with `validate.py --spatial`. Until the Member State
  has delivered its spatial points, check against the latest `spatialpoints-prefill-*` release
  (<https://github.com/eeadata/WISE.UWWTD.Documentation/releases>): write the country's
  `thematicIdIdentifier` values of `agglomerations.parquet` and `uwwtps.parquet` to
  `Agglomeration.csv` and `UWWTP.csv` of a folder, which is enough for `--spatial`. A conversion
  that turns the source's code into a spatial points code (for example, the country code added in
  front of a national number, and a character the identifier rules forbid replaced) may be used
  where its result is in the spatial points tables; say so in `_review`. Otherwise leave the
  field empty and give the source's code in an agent column.
* Every measure needs a row in `MeasureFinancing` (check RF04). When the source gives no
  financing, add one row with `fundingSource` and `fundingStatus` = `notIdentified`, and leave the
  amounts and the measure's `costStatus` empty. The tables then fail check R18 (an amount above 0)
  and `costStatus` (Required): a cost cannot be reported as unknown
  ([ReportingInvestments](docs/rUWWTD2024/Article23/ReportingInvestments.md)). Do not estimate it:
  list these fields for the person who reports, who gives an estimate with `costStatus` =
  `estimated`.
* Check the tables before packing them:
  `python reference/schema/validate.py <dataflow> <input> --country XX`, with
  `--spatial <spatial-input>` for Article 23. It finds missing Required values, wrong types,
  unknown codes, repeated keys, broken links between tables, codes not in the spatial points
  tables, and tables with the wrong number of rows (one row of `MSSummary`, `SelfAssessment` and
  `dcMetadata`). It does not check the conditions
  ("Required if ..."): it lists the Conditional fields that have a value, to read against the
  `condition` column. Fix the errors in the source mapping, not by inventing values.
* Pack them with `package.py`, and hand the zips and `manifest.json` to the person who reports.
  A table without rows is left out of the zips and listed in `manifest.json`.

### The standard workflow: a review workbook

The person who reports checks the data before it is packed. The agent hands it over as one Excel
workbook, the person reviews it, and the agent packs the reviewed workbook.

1. **The agent fills a review workbook.** The person gives a source: a link to a website, a folder
   or a set of files. The agent fills the tables from it, following the rules above, and writes
   them to a workbook as described below.
2. **The person reviews it.** They correct values, fill in what is missing, delete rows that do
   not belong, and add rows. They may delete or ignore the agent's columns.
3. **The agent packs it.** When the person asks, the agent converts the workbook to CSV files,
   checks them, and packs them into zip files for Reportnet 3.

Keep the workbook, and everything made from it, out of git: in `temp/` or outside the repository.
Name it `<dataflow>_<country>_review.xlsx`, for example `Article23_XX_review.xlsx`.

#### Step 1: the layout of the review workbook

* **A first sheet `ReadMe`,** in a fixed structure:
  - the dataflow and country, the date, the specification version (`reference/versions.csv`) and
    the guide followed, with the commit of the repository;
  - `About this workbook`, with these sections, in this order, none empty:
    - `Source`: what the agent was given, and when it read it;
    - `Scope`: what the source covers and what it does not, such as "no costs or financing";
    - `Candidates` (Article 23 only): whether candidate measures were made, from which rules, and
      which may not be needed;
    - `Assumptions`: the mappings and substitutions used throughout, such as a current load used
      as the expected load;
    - `Open questions`: what only the person who reports can decide;
  - any further notes, then what the colours mean, the three steps, what is left to fill in, and
    the results of `validate.py` and of the lint check.

  Keep each section to a few lines: the detail of a row goes in `_review` and on `Sources`.
  `review.py write` writes this structure from the `readme` sections of its JSON file.
* **One sheet per table** of the dataflow, named exactly as the table in `datasets.csv`
  (`Measure`, `MeasureFinancing`). Include every table, even one with no rows, so the person sees
  what is expected.
* **A last sheet `Sources`:** where each value came from, by sheet, row and field. It replaces the
  working file of sources.
* **Columns of a table sheet:**
  - first, `_review`: the agent's note on the row, as an independent reviewer would write it. It
    starts with a rating, `Good`, `Check` or `Weak`, then a few words on how well the row matches
    the source, for example `Check - load from the 2022 report, not 2027`;
  - then the table's fields, every `notation` of `<dataflow>/<table>.csv`, in that order and with
    that spelling;
  - extra columns that help the review, such as the name of an agglomeration or a plant next to
    its code, or the source's own term next to the code it was mapped to. Place them next to the
    field they explain.
* **Agent columns start with `_`**, `_review` and every extra column, for example
  `_agglomerationName`. No field of the specification starts with `_`, so step 3 can drop them
  safely.
* **Colours:**
  - `_review`: a light yellow fill;
  - extra columns: a light grey fill, header and cells;
  - a field the source did not give and that is Required, or required by its condition: an empty
    cell with a light red fill;
  - reported fields: no fill, so that what is reported stands out.
* **Header row:** frozen, with filters. The header cell holds the notation only. Give the
  field's label, status (Required, Conditional, Optional) and condition as an input message of
  the cell (data validation), which Excel shows when the cell is selected. A second line in the
  cell would change the header that step 3 reads.
* **Values:** as in the CSV files (see above), written as text, so that Excel does not change
  them: dates as `yyyy-mm-dd`, codes as their notation, several values in one cell separated by
  commas. No formulas. Give a coded field with one value a drop-down list of the code
  notations: a list validation that refers to a column of a hidden sheet `_lists`, with a warning
  rather than a stop, so the person can still type another value.
* **Check the tables** with `validate.py` before handing the workbook over, and list the errors
  and the empty Required fields on the `ReadMe` sheet.
* **Check the round trip:** read the workbook back as in step 3 and compare the CSV files with
  the tables it was made from. They must be the same.
* **Tools:** `python reference/schema/review.py write <rows.json> <workbook.xlsx> --csv <dir>`
  writes the workbook in this layout from a JSON file of the rows, their ratings, the agent columns
  and the sources (its help gives the layout), and the tables as CSV for `validate.py`; run it again
  with `--validation <report.json>`, the `--json` report of `validate.py`, and `--lint
  <lint.json>`, the `--json` report of the lint check, to list them on `ReadMe`. Write the
  workbook with `review.py write` only. `review.py read` is step 3. Both use the standard library only.
* **Lint the workbook** before handing it over:
  `python reference/schema/review.py lint <workbook.xlsx> <dataflow> --country XX --json
  <lint.json>`. It checks this layout, the sections of `ReadMe` and, where the dataflow has a fill
  guide in `agents/`, the rules of that guide. Fix its errors in the rows, then write the workbook
  again with `--lint <lint.json>`, so that `ReadMe` shows what remains.

#### Step 2: what the person may change

* Values in the field columns, rows added or deleted, and the agent's columns, which may be
  deleted.
* Not the sheet names and not the field headers: step 3 relies on them. A field that is not used
  stays as an empty column.

#### Step 3: from the reviewed workbook to zip files

* Read every sheet named after a table. Ignore `ReadMe`, `Sources`, `_lists` and any other
  sheet.
* Drop the columns whose header starts with `_`. The remaining headers must be the table's
  fields; a missing, renamed or unknown column is reported to the person, not guessed.
* Drop empty rows. Convert what Excel may have changed back to the CSV rules: a date stored as a
  serial number to `yyyy-mm-dd`, a number in scientific notation to plain digits.
* `python reference/schema/review.py read <workbook.xlsx> <dataflow> <dir>` does these steps. It
  reads workbooks saved by Excel as well.
* Write one CSV per table to a folder next to the workbook, run `validate.py` on it, and report
  the errors to the person. Do not fix them by changing values; the person decides.
* When the person accepts the result, pack the folder with `package.py` and hand over the zips and
  `manifest.json`.

### Not yet confirmed

The Reportnet 3 dataflows of the rUWWTD are not designed yet, so the following has not been tried
on them. Check it on the portal, and correct this section, before relying on it:

* the field delimiter the portal's import expects for these dataflows (the files above use commas);
* the separator Reportnet 3 expects between several values of one field;
* that the portal imports a zip of all the tables of a dataset at once;
* what an import does to the tables of a dataset that are not in the zip, and to a table given
  with its header only (`package.py` leaves such a table out).

## Writing

* Plain English, short sentences, present tense; the style of the existing pages.
* Markdown: lines of 100 characters at most, no blank line above a heading (`.markdownlint.jsonc`).
* Say that a draft is a draft; do not present proposals as adopted requirements.
