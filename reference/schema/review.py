"""Write and read the review workbook of AGENTS.md ("The standard workflow: a review workbook").

    python reference/schema/review.py write <rows.json> <workbook.xlsx> [--csv DIR] [--validation FILE]
    python reference/schema/review.py read <workbook.xlsx> <dataflow> <out-dir>
    python reference/schema/review.py --check

write (step 1) makes the workbook from <rows.json>:

    {"dataflow": "Article23", "country": "XX",
     "readme": [["heading", "text"], ...],              # added to the ReadMe sheet
     "tables": {"<Table>": [{"fields": {"<notation>": "<value>"},
                             "review": "Good|Check|Weak - why",
                             "extra": {"_name": "..."},          # agent columns, start with _
                             "flag": ["<field required by its condition and empty>"]}]},
     "extra_after": {"<Table>": {"_name": "<field it follows>"}},
     "sources": [{"sheet", "row", "field", "source", "quote", "note"}],
     "extra_sheets": [{"name": "_helper", "rows": [[...], ...], "widths": [...]}],
     "spatial": {"tables": {"Agglomeration": [...], "UWWTP": [...]},   # Article23 only: new
                 "extra_after": {...}}}                                # spatial points objects

The workbook has a ReadMe sheet, one sheet per table of the dataflow in the order of datasets.csv
(even without rows), the extra sheets, a Sources sheet and a hidden _lists sheet. A table sheet
has _review (yellow), the fields, and the agent columns (grey) after the field they explain. An
empty Required field, or one flagged as required by its condition, is red. Values are text; the
header cell holds the notation, and its input message gives the label, status and condition. A
coded field with one value has a drop-down list of the code notations that warns, not stops.
With "spatial", an Article23 workbook also has a sheet <Table>Spatial (AgglomerationSpatial,
UWWTPSpatial) for each spatial points table given, after the Article23 tables, in the same layout:
the objects an Article 23 delivery refers to that the spatial points dataflow does not have yet.
--csv also writes the tables as CSV (the fields only; a row without values is left out), the input
of validate.py and package.py, and the <Table>Spatial sheets to <dir>/SpatialPoints/.
--validation lists the --json report of validate.py on ReadMe, one line per kind of message.

read (step 3) reads the sheets named after the tables of <dataflow>, drops the columns whose
header starts with _, checks that the other headers are the table's fields in order, drops empty
rows, turns an Excel date serial number in a date field into yyyy-mm-dd and a number into plain
digits, and writes one CSV per table to <out-dir>, and those of the <Table>Spatial sheets to
<out-dir>/SpatialPoints/. A header that differs is reported, not guessed:
then the table is not written and the exit status is 1. It reads workbooks saved by Excel (shared
strings, numbers) as well as those written here.

--check writes a workbook with one row of every table, reads it back and compares, and reads a
sheet as Excel would save it.

Standard library only.
"""
import csv
import datetime
import json
import re
import sys
import tempfile
import zipfile
from decimal import Decimal, InvalidOperation
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from template import CODELIST, read  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / 'reference' / 'schema'
SPATIAL = 'Spatial'   # suffix of the sheets of new spatial points objects in an Article23 workbook
M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'


def tables_of(dataflow):
    return list(dict.fromkeys(r['table'] for r in read(SCHEMA / 'datasets.csv') if r['dataflow'] == dataflow))


def fields_of(dataflow, table):
    return read(SCHEMA / dataflow / f'{table}.csv')


def codes(ftype):
    path = CODELIST / f'{ftype}.csv'
    return [r['notation'] for r in read(path)] if path.exists() else None


def plain(text):
    """MyST to plain text: {ref}`a` to the title of its target, `x` to x."""
    titles = {r['anchor']: r['caption'] for r in read(CODELIST / 'codelists.csv')}
    titles.update({r['anchor']: r['table'] for r in read(SCHEMA / 'datasets.csv')})
    text = re.sub(r'\{ref\}`([^`<]*?)\s*<([^>]+)>`', r'\1', text)
    text = re.sub(r'\{ref\}`([^`]+)`', lambda m: titles.get(m.group(1), m.group(1)), text)
    return re.sub(r'`([^`]*)`', r'\1', text)


# --- Writing --------------------------------------------------------------------------------------

def col(n):
    s, n = '', n + 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def xml_text(v):
    return escape(re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', str(v)), {'"': '&quot;'})


# Cell styles, all with the text number format (49):
# 0 text, 1 header, 2 header yellow, 3 header grey, 4 yellow, 5 grey, 6 red, 7 wrapped, 8 bold
TEXT, HEAD, HEAD_REVIEW, HEAD_AGENT, REVIEW, AGENT, MISSING, WRAP, BOLD = range(9)
FILLS = ['<fill><patternFill patternType="none"/></fill>', '<fill><patternFill patternType="gray125"/></fill>'] + [
    f'<fill><patternFill patternType="solid"><fgColor rgb="{c}"/></patternFill></fill>'
    for c in ('FFFFF2CC', 'FFEDEDED', 'FFFFC7CE')]
XF = [(0, 0, 0), (1, 0, 0), (1, 2, 0), (1, 3, 0), (0, 2, 0), (0, 3, 0), (0, 4, 0), (0, 0, 1), (1, 0, 1)]


def styles():
    xfs = ''.join(f'<xf numFmtId="49" fontId="{f}" fillId="{fill}" borderId="0" xfId="0" applyNumberFormat="1"'
                  + (' applyFont="1"' if f else '') + (' applyFill="1"' if fill else '')
                  + (' applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf>' if wrap else '/>')
                  for f, fill, wrap in XF)
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font>'
            '<font><b/><sz val="11"/><name val="Calibri"/></font></fonts>'
            f'<fills count="{len(FILLS)}">{"".join(FILLS)}</fills>'
            '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
            '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            f'<cellXfs count="{len(XF)}">{xfs}</cellXfs>'
            '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')


def cell_xml(ref, value, style):
    if value is None or value == '':
        return f'<c r="{ref}" s="{style}"/>' if style else ''
    return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{xml_text(value)}</t></is></c>'


def sheet_xml(grid, style_grid, widths, freeze=True, autofilter=True, validations=''):
    ncol = max((len(r) for r in grid), default=1)
    last = f'{col(ncol - 1)}{max(len(grid), 1)}'
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
           f'<dimension ref="A1:{last}"/><sheetViews><sheetView workbookViewId="0">']
    if freeze:
        out.append('<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>'
                   '<selection pane="bottomLeft" activeCell="A2" sqref="A2"/>')
    out.append('</sheetView></sheetViews><cols>')
    out += [f'<col min="{i + 1}" max="{i + 1}" width="{w}" customWidth="1"/>' for i, w in enumerate(widths)]
    out.append('</cols><sheetData>')
    for r, (vals, sts) in enumerate(zip(grid, style_grid), 1):
        out.append(f'<row r="{r}">' + ''.join(cell_xml(f'{col(c)}{r}', v, s)
                                              for c, (v, s) in enumerate(zip(vals, sts))) + '</row>')
    out.append('</sheetData>')
    if autofilter:
        out.append(f'<autoFilter ref="A1:{last}"/>')
    out.append(validations + '</worksheet>')
    return ''.join(out)


def table_sheet(dataflow, table, rows, after, lists):
    """(sheet xml, [(field, rows without a needed value)]) of one table."""
    fields = fields_of(dataflow, table)
    names = [f['notation'] for f in fields]
    byname = {f['notation']: f for f in fields}
    extras = list(dict.fromkeys(k for r in rows for k in r.get('extra', {})))
    bad = [e for e in extras if not e.startswith('_')]
    if bad:
        raise SystemExit(f'{table}: agent columns must start with _: {bad}')
    cols = ['_review']
    for n in names:
        cols += [n] + [e for e in extras if after.get(e) == n]
    cols += [e for e in extras if after.get(e) not in names]

    def needed(n, r):
        return byname[n]['status'] == 'Required' or n in r.get('flag', [])

    grid = [cols]
    style_grid = [[HEAD_REVIEW if c == '_review' else HEAD_AGENT if c.startswith('_') else HEAD for c in cols]]
    for r in rows:
        unknown = set(r['fields']) - set(names)
        if unknown:
            raise SystemExit(f'{table}: not fields of the table: {sorted(unknown)}')
        vals, sts = [], []
        for c in cols:
            if c == '_review':
                vals.append(r.get('review', '')), sts.append(REVIEW)
            elif c.startswith('_'):
                vals.append(r.get('extra', {}).get(c, '')), sts.append(AGENT)
            else:
                v = r['fields'].get(c, '')
                vals.append(v), sts.append(MISSING if v == '' and needed(c, r) else TEXT)
        grid.append(vals), style_grid.append(sts)
    left = [(n, k) for n in names if (k := sum(1 for r in rows if r['fields'].get(n, '') == '' and needed(n, r)))]

    dv = []
    for i, c in enumerate(cols):
        if c == '_review':
            title, msg = 'Agent review', 'Rating (Good, Check, Weak) and note of the agent. Not reported.'
        elif c.startswith('_'):
            title, msg = 'Agent column', 'Information for the review. Not reported; may be deleted.'
        else:
            f = byname[c]
            title = plain(f['label'])[:32]
            msg = (f"{f['status']}" + (f" [{f['multiplicity']}]" if f['multiplicity'] else '')
                   + (f" ({f['unit']})" if f['unit'] else '') + f". {plain(f['condition'])}").strip()
            msg = msg if len(msg) <= 255 else msg[:254] + '…'
        dv.append(f'<dataValidation type="none" allowBlank="1" showInputMessage="1" '
                  f'promptTitle="{xml_text(title)}" prompt="{xml_text(msg)}" sqref="{col(i)}1"/>')
        if c.startswith('_'):
            continue
        f = byname[c]
        cl = codes(f['type'])
        if cl and not f['multiplicity']:
            if f['type'] not in lists:
                lists[f['type']] = cl
            lc = col(list(lists).index(f['type']))
            dv.append(f'<dataValidation type="list" errorStyle="warning" allowBlank="1" showErrorMessage="1" '
                      f'errorTitle="Not a code" error="Not in the code list {xml_text(f["type"])}. '
                      f'Keep it only if you are sure." sqref="{col(i)}2:{col(i)}5000">'
                      f'<formula1>_lists!${lc}$2:${lc}${len(cl) + 1}</formula1></dataValidation>')
    validations = f'<dataValidations count="{len(dv)}">{"".join(dv)}</dataValidations>'
    widths = [40 if c == '_review' else 24 for c in cols]
    return sheet_xml(grid, style_grid, widths, validations=validations), left


def write(data, xlsx, csv_dir=None, validation=None):
    flow = data['dataflow']
    tables = tables_of(flow)
    unknown = set(data.get('tables', {})) - set(tables)
    if unknown:
        raise SystemExit(f'not tables of {flow}: {sorted(unknown)}')
    lists, sheets, left = {}, [], []
    for t in tables:
        rows = data.get('tables', {}).get(t, [])
        xml, missing = table_sheet(flow, t, rows, data.get('extra_after', {}).get(t, {}), lists)
        sheets.append((t, xml))
        left += [(t, n, k) for n, k in missing]
        if csv_dir:
            names = [f['notation'] for f in fields_of(flow, t)]
            Path(csv_dir).mkdir(parents=True, exist_ok=True)
            with open(Path(csv_dir) / f'{t}.csv', 'w', encoding='utf-8', newline='') as fh:
                w = csv.writer(fh)
                w.writerow(names)
                w.writerows([r['fields'].get(n, '') for n in names] for r in rows
                            if any(r['fields'].get(n, '') for n in names))

    spatial = data.get('spatial', {})
    if spatial and flow != 'Article23':
        raise SystemExit('"spatial" is for an Article23 workbook')
    unknown = set(spatial.get('tables', {})) - set(tables_of('SpatialPoints'))
    if unknown:
        raise SystemExit(f'not tables of SpatialPoints: {sorted(unknown)}')
    for t in [t for t in tables_of('SpatialPoints') if t in spatial.get('tables', {})]:
        rows = spatial['tables'][t]
        xml, missing = table_sheet('SpatialPoints', t, rows, spatial.get('extra_after', {}).get(t, {}), lists)
        sheets.append((t + SPATIAL, xml))
        left += [(t + SPATIAL, n, k) for n, k in missing]
        if csv_dir:
            names = [f['notation'] for f in fields_of('SpatialPoints', t)]
            (Path(csv_dir) / 'SpatialPoints').mkdir(parents=True, exist_ok=True)
            with open(Path(csv_dir) / 'SpatialPoints' / f'{t}.csv', 'w', encoding='utf-8', newline='') as fh:
                w = csv.writer(fh)
                w.writerow(names)
                w.writerows([r['fields'].get(n, '') for n in names] for r in rows
                            if any(r['fields'].get(n, '') for n in names))

    version = next((r for r in read(REPO / 'reference' / 'versions.csv') if r['dataflow'] == flow), {})
    readme = [['Review workbook', f"{flow}, {data.get('country', '')}"],
              ['Made', datetime.date.today().isoformat()],
              ['Specification', f"{flow} {version.get('version', '')} ({version.get('status', '')}, "
                                f"{version.get('date', '')})"],
              ['', ''], ['What the colours mean', ''],
              ['Yellow column _review', "The agent's rating of the row (Good, Check, Weak) and why."],
              ['Grey columns (_...)', 'Information for the review. Not reported; they may be deleted.'],
              ['Red cell', 'Required, or required by its condition, and not given by the source. Fill it in.'],
              ['No fill', 'Reported values. Select a header cell to see the label, status and condition.'],
              ['', ''], ['The three steps', ''],
              ['1', 'The agent filled this workbook from the source.'],
              ['2', 'You review it: correct values, fill in the red cells, delete or add rows. Do not rename '
                    'the sheets or the field headers. Columns and sheets starting with _ may be deleted.'],
              ['3', 'The agent reads the reviewed workbook back, checks it and packs zip files for '
                    'Reportnet 3. A person uploads them on the portal.'],
              ['', '']]
    readme += data.get('readme', [])
    readme += [['', ''], ['Left to fill in', 'Table.field: number of rows with an empty Required, or '
                                               'conditionally required, value']]
    readme += [[f'{t}.{n}', str(k)] for t, n, k in left] or [['', 'Nothing']]
    if validation:
        rep = json.loads(Path(validation).read_text(encoding='utf-8'))
        readme += [['', ''], ['Checks (validate.py)', f"{len(rep.get('errors', []))} error(s), "
                                                      f"{len(rep.get('warnings', []))} warning(s)"]]
        readme += [['error', m] for m in grouped(rep.get('errors', []))]
        readme += [['warning', m] for m in grouped(rep.get('warnings', []))]
    sheets.insert(0, ('ReadMe', sheet_xml(readme, [[BOLD, WRAP]] * len(readme), [28, 110],
                                          freeze=False, autofilter=False)))
    for h in data.get('extra_sheets', []):
        if not h['name'].startswith('_'):
            raise SystemExit(f"extra sheet {h['name']}: its name must start with _")
        g = h['rows']
        sheets.append((h['name'], sheet_xml(g, [[HEAD_AGENT] * len(g[0])] + [[AGENT] * len(r) for r in g[1:]],
                                            h.get('widths', [24] * len(g[0])))))
    src = [['sheet', 'row', 'field', 'source', 'quote', 'note']] + [
        [str(s.get(k, '')) for k in ('sheet', 'row', 'field', 'source', 'quote', 'note')]
        for s in data.get('sources', [])]
    sheets.append(('Sources', sheet_xml(src, [[HEAD] * 6] + [[TEXT] * 3 + [WRAP] * 3] * (len(src) - 1),
                                        [18, 6, 28, 45, 60, 60])))
    names = list(lists) or ['']
    lgrid = [names] + [[lists[n][i] if n and i < len(lists[n]) else '' for n in names]
                       for i in range(max((len(v) for v in lists.values()), default=0))]
    sheets.append(('_lists', sheet_xml(lgrid, [[HEAD] * len(names)] + [[TEXT] * len(names)] * (len(lgrid) - 1),
                                       [24] * len(names), freeze=False, autofilter=False)))

    wb = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook '
          'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>']
    wb += [f'<sheet name="{xml_text(n)}" sheetId="{i}" r:id="rId{i}"{" state=\"hidden\"" if n == "_lists" else ""}/>'
           for i, (n, _) in enumerate(sheets, 1)]
    wb.append('</sheets><definedNames>')
    for i, (n, x) in enumerate(sheets):
        m = re.search(r'<autoFilter ref="A1:([A-Z]+)(\d+)"', x)
        if m:
            wb.append(f'<definedName name="_xlnm._FilterDatabase" localSheetId="{i}" hidden="1">'
                      f"'{xml_text(n)}'!$A$1:${m.group(1)}${m.group(2)}</definedName>")
    wb.append('</definedNames></workbook>')
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
    rels += [f'<Relationship Id="rId{i}" Type="{rel}/worksheet" Target="worksheets/sheet{i}.xml"/>'
             for i in range(1, len(sheets) + 1)]
    rels.append(f'<Relationship Id="rId{len(sheets) + 1}" Type="{rel}/styles" Target="styles.xml"/></Relationships>')
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/xl/workbook.xml" '
          'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
          '<Override PartName="/xl/styles.xml" '
          'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
          + ''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/'
                    f'vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                    for i in range(1, len(sheets) + 1)) + '</Types>')
    root = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f'<Relationship Id="rId1" Type="{rel}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    with zipfile.ZipFile(xlsx, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', ct)
        z.writestr('_rels/.rels', root)
        z.writestr('xl/workbook.xml', ''.join(wb))
        z.writestr('xl/_rels/workbook.xml.rels', ''.join(rels))
        z.writestr('xl/styles.xml', styles())
        for i, (_, x) in enumerate(sheets, 1):
            z.writestr(f'xl/worksheets/sheet{i}.xml', x)


def grouped(messages):
    """The messages of validate.py, one line per kind: the rows and values become a count."""
    counts = {}
    for m in map(str, messages):
        key = re.sub(r"'[^']*'", 'a value', re.sub(r' row \d+', '', m))
        counts[key] = counts.get(key, 0) + 1
    return [k if n == 1 else f'{k} ({n} cases)' for k, n in counts.items()]


# --- Reading --------------------------------------------------------------------------------------

def colnum(ref):
    n = 0
    for ch in re.match(r'[A-Z]+', ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def text_of(el):
    return ''.join(t.text or '' for t in el.iter(M + 't'))


def read_workbook(xlsx):
    """{sheet name: rows}; a cell is a str, or ('n', raw) for a number."""
    z = zipfile.ZipFile(xlsx)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        shared = [text_of(si) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall(M + 'si')]
    rels = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    book = {}
    for s in ET.fromstring(z.read('xl/workbook.xml')).find(M + 'sheets'):
        target = rels[s.get(R + 'id')].lstrip('/')
        target = target if target.startswith('xl/') else 'xl/' + target
        grid = []
        for row in ET.fromstring(z.read(target)).iter(M + 'row'):
            vals = {}
            for c in row.findall(M + 'c'):
                t, v = c.get('t'), c.find(M + 'v')
                if t == 'inlineStr':
                    val = text_of(c.find(M + 'is'))
                elif t == 's':
                    val = shared[int(v.text)]
                elif t == 'b':
                    val = 'true' if v is not None and v.text == '1' else 'false'
                elif t in ('str', 'e'):
                    val = (v.text or '') if v is not None else ''
                else:
                    val = ('n', v.text) if v is not None and v.text else ''
                vals[colnum(c.get('r'))] = val
            r = int(row.get('r')) - 1
            grid += [[] for _ in range(r - len(grid))]
            grid.append([vals.get(i, '') for i in range(max(vals) + 1)] if vals else [])
        book[s.get('name')] = grid
    return book


def convert(value, ftype, notes, where):
    """A cell as the CSV rules want it."""
    if not isinstance(value, tuple):
        return value.strip()
    raw = value[1]
    try:
        d = Decimal(raw)
    except InvalidOperation:
        return raw
    if ftype == 'date':
        out = (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(d))).isoformat()
        notes.append(f'{where}: date serial {raw} read as {out}')
        return out
    out = format(d.normalize(), 'f')
    if out != raw:
        notes.append(f'{where}: number {raw} written as {out}')
    return out


def read_back(xlsx, dataflow, out_dir):
    """Write one CSV per table; return (problems, notes)."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    book = read_workbook(xlsx)
    problems, notes = [], []
    sheets = [(dataflow, t, t, out_dir) for t in tables_of(dataflow)]
    if dataflow == 'Article23':
        sheets += [('SpatialPoints', t, t + SPATIAL, out_dir / 'SpatialPoints')
                   for t in tables_of('SpatialPoints') if t + SPATIAL in book]
    for flow, t, sheet, folder in sheets:
        if sheet not in book:
            problems.append(f'sheet {sheet} missing')
            continue
        fields = fields_of(flow, t)
        names = [f['notation'] for f in fields]
        types = {f['notation']: f['type'] for f in fields}
        grid = book[sheet]
        head = [h.strip() if isinstance(h, str) else h[1] for h in (grid[0] if grid else [])]
        keep = [(i, h) for i, h in enumerate(head) if h and not h.startswith('_')]
        got = [h for _, h in keep]
        if got != names:
            missing = [n for n in names if n not in got]
            unknown = [h for h in got if h not in names]
            problems.append(f'{sheet}: the headers are not the fields of the table; missing {missing}, '
                            f'unknown {unknown}' + ('' if missing or unknown else ', order changed'))
            continue
        rows = []
        for r, vals in enumerate(grid[1:], 2):
            rec = [convert(vals[i] if i < len(vals) else '', types[h], notes, f'{sheet}.{h} row {r}') for i, h in keep]
            if any(rec):
                rows.append(rec)
        folder.mkdir(parents=True, exist_ok=True)
        with open(folder / f'{t}.csv', 'w', encoding='utf-8', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(names)
            w.writerows(rows)
        print(f'{sheet}: {len(rows)} row(s)')
    return problems, notes


# --- Self-check -----------------------------------------------------------------------------------

def check():
    from validate import codes as all_codes, sample
    lists = all_codes()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for flow in ('Article23', 'SpatialPoints'):
            data = {'dataflow': flow, 'country': 'XX', 'tables': {}}
            for t in tables_of(flow):
                fields = {f['notation']: sample(f, lists) for f in fields_of(flow, t)}
                fields[next(iter(fields))] = ''          # an empty Required field: a red cell
                data['tables'][t] = [{'fields': fields, 'review': 'Check - test', 'extra': {'_x': 'y'}}]
            if flow == 'Article23':   # new spatial points objects on <Table>Spatial sheets
                data['spatial'] = {'tables': {t: [{'fields': {f['notation']: sample(f, lists)
                                                             for f in fields_of('SpatialPoints', t)},
                                                  'review': 'Check - test'}] for t in ('Agglomeration', 'UWWTP')}}
            write(data, tmp / f'{flow}.xlsx', tmp / flow / 'csv')
            from contextlib import redirect_stdout
            import io
            with redirect_stdout(io.StringIO()):
                problems, _ = read_back(tmp / f'{flow}.xlsx', flow, tmp / flow / 'back')
            if problems:
                raise SystemExit(f'{flow}: ' + '\n'.join(problems))
            compare = tables_of(flow) + [f'SpatialPoints/{t}' for t in data.get('spatial', {}).get('tables', {})]
            for t in compare:
                a = (tmp / flow / 'csv' / f'{t}.csv').read_text(encoding='utf-8')
                b = (tmp / flow / 'back' / f'{t}.csv').read_text(encoding='utf-8')
                if a != b:
                    raise SystemExit(f'{flow}.{t}: the workbook does not read back the same')
            print(f'{flow}: {len(compare)} tables written and read back the same')

        # A sheet as Excel saves it: shared strings, a date and numbers stored as numbers
        names = [f['notation'] for f in fields_of('Article23', 'MSSummary')]
        with zipfile.ZipFile(tmp / 'Article23.xlsx') as z:
            parts = {n: z.read(n) for n in z.namelist()}
        sheet = list(tables_of('Article23')).index('MSSummary') + 2
        strings = names + ['_review', 'yes']
        cells = ''.join(f'<c r="{col(i)}1" t="s"><v>{strings.index(n)}</v></c>' for i, n in enumerate(names))
        cells += f'<c r="{col(len(names))}1" t="s"><v>{len(names)}</v></c>'
        row2 = (f'<c r="A2"><v>46023</v></c><c r="B2" t="s"><v>{len(names) + 1}</v></c>'
                f'<c r="{col(names.index("producerResponsibilityContribution"))}2"><v>1.5E-7</v></c>')
        parts[f'xl/worksheets/sheet{sheet}.xml'] = (
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
            f'<row r="1">{cells}</row><row r="2">{row2}</row></sheetData></worksheet>').encode()
        parts['xl/sharedStrings.xml'] = ('<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                                         + ''.join(f'<si><t>{s}</t></si>' for s in strings) + '</sst>').encode()
        with zipfile.ZipFile(tmp / 'excel.xlsx', 'w') as z:
            for n, b in parts.items():
                z.writestr(n, b)
        from contextlib import redirect_stdout
        import io
        with redirect_stdout(io.StringIO()):
            problems, notes = read_back(tmp / 'excel.xlsx', 'Article23', tmp / 'excel')
        row = list(csv.DictReader(open(tmp / 'excel' / 'MSSummary.csv', encoding='utf-8')))[0]
        assert not problems, problems
        assert row['situationAt'] == '2026-01-01', row['situationAt']
        assert row['programmeObligation'] == 'yes', row['programmeObligation']
        assert row['producerResponsibilityContribution'] == '0.00000015', row['producerResponsibilityContribution']
        # A renamed header is reported, not guessed
        parts[f'xl/worksheets/sheet{sheet}.xml'] = parts[f'xl/worksheets/sheet{sheet}.xml'].replace(
            f'<v>{strings.index("riskAssessment")}</v>'.encode(), f'<v>{len(names)}</v>'.encode())
        with zipfile.ZipFile(tmp / 'renamed.xlsx', 'w') as z:
            for n, b in parts.items():
                z.writestr(n, b)
        with redirect_stdout(io.StringIO()):
            problems, _ = read_back(tmp / 'renamed.xlsx', 'Article23', tmp / 'renamed')
        assert any('MSSummary' in p and 'riskAssessment' in p for p in problems), problems
        print('Article23: a sheet saved by Excel is read; a renamed header is reported')


def main():
    a = sys.argv[1:]
    if a == ['--check']:
        check()
        return 0
    if len(a) >= 3 and a[0] == 'write':
        opts = dict(zip(a[3::2], a[4::2]))
        if set(opts) - {'--csv', '--validation'} or len(a[3:]) % 2:
            raise SystemExit(__doc__)
        write(json.loads(Path(a[1]).read_text(encoding='utf-8')), a[2], opts.get('--csv'), opts.get('--validation'))
        print('written', a[2])
        return 0
    if len(a) == 4 and a[0] == 'read' and a[2] in ('Article23', 'SpatialPoints'):
        problems, notes = read_back(a[1], a[2], a[3])
        for n in notes:
            print('note:', n)
        for p in problems:
            print('problem:', p, file=sys.stderr)
        return 1 if problems else 0
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main())
