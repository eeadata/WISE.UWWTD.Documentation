(art23-version-log)=
# Version log

The changes to the Article 23 documentation and specification, version by version, newest first.
The full list of changes to the tables, fields and code lists of each released version is in its
[release](https://github.com/eeadata/WISE.UWWTD.Documentation/releases) ({ref}`spec-versions`).

Text added as a proposal that is not yet confirmed is shown in a box like this one:

:::{admonition} Proposed, month year: subject
:class: proposed-change

Not yet confirmed.
:::

## 0.3.0 - not yet released

### Proposed, 7 December 2026: complete collecting system

Proposed in reply to the comments of DE and SK in the May 2026 consultation, on what counts as a
complete collecting system and on agglomerations served by one plant each. To confirm with ENV.
Two points stay open: whether a small share of the load may remain uncollected, and whether
collection tanks emptied by truck are individual systems.

:::{list-table}
:header-rows: 1
:widths: 30 70

* - Where
  - Change
* - {ref}`art23-terminology`
  - New term {ref}`complete collecting system <art23-complete-collecting-system>`, and a note on
    the {ref}`boundary of an agglomeration <art23-agglomeration-boundary>`
* - {ref}`art23-derogation`
  - How agglomerations are counted for `article3_2`
* - {ref}`art23-selfassessment`
  - The definitions of `article3Compliance2000andAbove` and `article3Compliance1000to1999` refer
    to the new term. A text change only
:::

### 7 December 2026: Terminology page

The defined terms are in bold. The entry on codelist names under the data types, and the sentence
saying the draft does not explain the status values, are removed.

### 4 December 2026: codes named after their scheme

The key of {ref}`art23-agglomeration` is `euAgglomerationCode` and the key of {ref}`art23-uwwtp`
is `euUWWTPCode`, in place of `thematicIdIdentifier`. Each is named after the identifier scheme of
the code in the {ref}`spatial-points` dataflow. A delivery made for 0.2.0 must rename these
columns.

## 0.2.0 - 27 November 2026

Compliance shares in the self-assessment, and a cost for every measure. See the
[release](https://github.com/eeadata/WISE.UWWTD.Documentation/releases/tag/article23-v0.2.0).

## 0.1.0 - 20 November 2026

The first versioned specification. See the
[release](https://github.com/eeadata/WISE.UWWTD.Documentation/releases/tag/article23-v0.1.0).
