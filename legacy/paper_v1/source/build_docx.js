// Build the Word version of the paper from build/doc_model.json (made by build_paper.py).
// Usage: node build_docx.js <journal_paper folder> <output .docx>
// Needs the "docx" npm package (v9) on NODE_PATH or installed next to this script.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, AlignmentType,
  WidthType, TableLayoutType, BorderStyle, ShadingType, LevelFormat, HeadingLevel, Footer, PageNumber, TabStopType,
} = require("docx");

const JP = process.argv[2];
const OUT = process.argv[3];
const M = JSON.parse(fs.readFileSync(path.join(JP, "build", "doc_model.json"), "utf8"));

const FONT = "Times New Roman";
const BODY = 22; // 11 pt
const PAGE_W = 11906, MARGIN = 1440; // A4 width, 1 inch margins
const CONTENT_W = PAGE_W - 2 * MARGIN;

function runs(rs, base = {}) {
  return rs.map((r) => new TextRun({
    text: r.text, bold: r.b || base.bold, italics: r.i || base.italics,
    font: r.code ? "Consolas" : FONT, size: base.size || BODY,
  }));
}

function para(rs, opts = {}) {
  return new Paragraph({
    children: runs(rs, opts.run || {}),
    alignment: opts.align || AlignmentType.JUSTIFIED,
    spacing: { after: opts.after ?? 120, line: 276 },
    indent: opts.indent,
    keepNext: opts.keepNext,
  });
}

const children = [];
children.push(new Paragraph({
  heading: HeadingLevel.TITLE, alignment: AlignmentType.CENTER,
  children: [new TextRun({ text: M.title, font: FONT, size: 34, bold: true })], spacing: { after: 200 },
}));
if (M.authorblocks && M.authorblocks.length) {
  const AB = M.authorblocks, n = AB.length;
  const w = Math.floor(CONTENT_W / Math.min(n, 3));
  const nb = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const line = (text, o = {}) => new Paragraph({
    alignment: AlignmentType.CENTER, spacing: { after: 0, line: 240 },
    children: [new TextRun({ text, font: FONT, size: o.size || 17, italics: o.i, superScript: false })],
  });
  const nameLine = (a) => new Paragraph({
    alignment: AlignmentType.CENTER, spacing: { after: 20, line: 240 },
    children: [new TextRun({ text: a.name, font: FONT, size: 20 }), ...(a.mark ? [new TextRun({ text: a.mark, font: FONT, size: 20, superScript: true })] : [])],
  });
  const cell = (a) => new TableCell({
    width: { size: w, type: WidthType.DXA },
    borders: { top: nb, bottom: nb, left: nb, right: nb },
    margins: { left: 30, right: 30 },
    children: [nameLine(a), line("Dept. of Computer Science", { i: true }), line("School of Computing", { i: true }),
      line("Amrita Vishwa Vidyapeetham", { i: true }), line("Amaravati, India", { i: true }), line(a.role),
      line(a.email, { size: 15 })],
  });
  const groups = n > 3 ? [AB.slice(0, 3), AB.slice(3)] : [AB];
  groups.forEach((g, gi) => {
    children.push(new Table({ width: { size: w * g.length, type: WidthType.DXA }, columnWidths: Array(g.length).fill(w),
      layout: TableLayoutType.FIXED, alignment: AlignmentType.CENTER,
      borders: { top: nb, bottom: nb, left: nb, right: nb, insideHorizontal: nb, insideVertical: nb },
      rows: [new TableRow({ children: g.map(cell) })] }));
    if (gi < groups.length - 1) children.push(new Paragraph({ spacing: { after: 0, line: 200 }, children: [] }));
  });
  if (M.authornote) {
    children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 300 },
      children: [new TextRun({ text: "*", font: FONT, size: 16, superScript: true }), new TextRun({ text: M.authornote.replace(/^\*\s*/, ""), font: FONT, size: 16, italics: true })] }));
  }
} else {
  children.push(para([{ text: M.authors }], { align: AlignmentType.CENTER, after: 60, run: { size: 24 } }));
  children.push(para([{ text: M.affil }], { align: AlignmentType.CENTER, after: 300, run: { size: 20, italics: true } }));
}
children.push(new Paragraph({
  alignment: AlignmentType.JUSTIFIED, spacing: { after: 120, line: 276 },
  children: [new TextRun({ text: "Abstract—", bold: true, italics: true, font: FONT, size: 20 }), ...runs(M.abstract, { size: 20, bold: true })],
}));
children.push(new Paragraph({
  alignment: AlignmentType.JUSTIFIED, spacing: { after: 240, line: 276 },
  children: [new TextRun({ text: "Index Terms—", bold: true, italics: true, font: FONT, size: 20 }), new TextRun({ text: M.keywords + ".", font: FONT, size: 20, bold: true })],
}));

const thin = { style: BorderStyle.SINGLE, size: 4, color: "000000" };
const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };

function table(b) {
  const ncol = b.head.length;
  const widths = Array(ncol).fill(Math.floor(CONTENT_W / ncol));
  widths[0] += CONTENT_W - widths.reduce((a, c) => a + c, 0);
  const cell = (rs, w, opts) => new TableCell({
    width: { size: w, type: WidthType.DXA },
    margins: { top: 40, bottom: 40, left: 80, right: 80 },
    shading: opts.head ? { type: ShadingType.CLEAR, fill: "F2F2F2", color: "auto" } : undefined,
    borders: { top: opts.top ? thin : none, bottom: opts.bottom ? thin : none, left: none, right: none },
    children: [new Paragraph({
      alignment: opts.first ? AlignmentType.LEFT : AlignmentType.CENTER, spacing: { after: 0 },
      children: runs(rs, { size: 18, bold: opts.head }),
    })],
  });
  const rows = [new TableRow({ tableHeader: true, children: b.head.map((h, i) => cell(h, widths[i], { head: true, top: true, bottom: true, first: i === 0 })) })];
  b.rows.forEach((r, ri) => {
    const isTotal = r[0].length && ["All cells", "Total"].includes(r[0].map((x) => x.text).join(""));
    const last = ri === b.rows.length - 1;
    rows.push(new TableRow({ children: r.map((c, i) => cell(c, widths[i], { top: isTotal, bottom: last, first: i === 0 })) }));
  });
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: widths, rows });
}

for (const b of M.blocks) {
  if (b.t === "h1") {
    children.push(new Paragraph({
      heading: HeadingLevel.HEADING_1,
      children: [new TextRun({ text: (b.num ? b.num + ". " : "") + b.text.toUpperCase(), font: FONT, size: 22 })],
      alignment: AlignmentType.CENTER, spacing: { before: 240, after: 120 }, keepNext: true,
    }));
  } else if (b.t === "h2") {
    children.push(new Paragraph({
      heading: HeadingLevel.HEADING_2,
      children: [new TextRun({ text: b.num + ". " + b.text, font: FONT, size: 22, italics: true })],
      spacing: { before: 180, after: 80 }, keepNext: true,
    }));
  } else if (b.t === "p") {
    children.push(para(b.runs, { indent: { firstLine: 288 } }));
  } else if (b.t === "list") {
    for (const it of b.items) {
      children.push(new Paragraph({ numbering: { reference: "bullets", level: 0 }, alignment: AlignmentType.JUSTIFIED, spacing: { after: 80, line: 276 }, children: runs(it) }));
    }
  } else if (b.t === "eq") {
    children.push(new Paragraph({
      tabStops: [{ type: TabStopType.CENTER, position: Math.floor(CONTENT_W / 2) }, { type: TabStopType.RIGHT, position: CONTENT_W }],
      spacing: { before: 120, after: 120 },
      children: [new TextRun({ text: "\t" + b.text, italics: true, font: "Cambria Math", size: BODY }), new TextRun({ text: "\t(" + b.num + ")", font: FONT, size: BODY })],
    }));
  } else if (b.t === "fig") {
    const img = fs.readFileSync(b.file);
    const w = img.readUInt32BE(16), h = img.readUInt32BE(20); // PNG IHDR
    const maxPx = 600 * Math.min(1, b.width);
    const scale = maxPx / w;
    children.push(new Paragraph({
      alignment: AlignmentType.CENTER, spacing: { before: 120, after: 60 }, keepNext: true,
      children: [new ImageRun({ type: "png", data: img, transformation: { width: Math.round(w * scale), height: Math.round(h * scale) },
        altText: { title: "Fig. " + b.num, description: b.caption.map((r) => r.text).join(""), name: "fig" + b.num } })],
    }));
    children.push(para([{ text: "Fig. " + b.num + ". " }, ...b.caption], { after: 200, run: { size: 18 } }));
  } else if (b.t === "table") {
    children.push(para([{ text: "TABLE " + b.num }], { align: AlignmentType.CENTER, after: 20, keepNext: true, run: { size: 18 } }));
    children.push(para(b.caption, { align: AlignmentType.CENTER, after: 80, keepNext: true, run: { size: 18 } }));
    children.push(table(b));
    if (b.note) children.push(para(b.note, { after: 120, run: { size: 16, italics: true } }));
    children.push(new Paragraph({ spacing: { after: 120 }, children: [] }));
  }
}

children.push(new Paragraph({
  heading: HeadingLevel.HEADING_1, alignment: AlignmentType.CENTER, spacing: { before: 240, after: 120 }, keepNext: true,
  children: [new TextRun({ text: "REFERENCES", font: FONT, size: 22 })],
}));
M.references.forEach((r, i) => {
  children.push(new Paragraph({
    alignment: AlignmentType.LEFT, spacing: { after: 60 }, indent: { left: 500, hanging: 500 },
    children: [new TextRun({ text: `[${i + 1}]\t${r}`, font: FONT, size: 18 })],
    tabStops: [{ type: TabStopType.LEFT, position: 500 }],
  }));
});

const doc = new Document({
  creator: "Setty Bhavithav, Kudupudi Sriharshini, Mamillapalli Srujana, Pole Umesh Reddy, Chaitanya Bathina",
  title: M.title,
  styles: {
    default: { document: { run: { font: FONT, size: BODY } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", run: { font: FONT, size: 34, bold: true }, paragraph: { spacing: { before: 0, after: 200 }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 22 }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 22, italics: true }, paragraph: { spacing: { before: 180, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [{ reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: 16838 }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18 })] })] }) },
    children,
  }],
});

Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(OUT, buf); console.log("wrote", OUT, buf.length, "bytes"); });
