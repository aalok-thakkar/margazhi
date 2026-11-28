// Name maker: draws the typed text from the Margazhi Color glyph outlines as
// SVG, and saves it as SVG or PNG.  Copyright 2026 Aalok Thakkar. MIT License.

const COLOURS = { ground: "#3B2A20", face: "#A43C0E", white: "#FFFFFF" };
const PADDING = 150; // font units of ground around the text
const PNG_SCALE = 0.5; // PNG pixels per font unit

const input = document.getElementById("name");
const boldBox = document.getElementById("name-bold");
const groundBox = document.getElementById("name-ground");
const preview = document.getElementById("name-preview");
let glyphData = null;

// The glyphs of the text with their x positions, kerning applied.
function layout(text, data) {
  const placed = [];
  let x = 0;
  let previous = null;
  for (const character of text) {
    const glyph = data.glyphs[character];
    if (!glyph) continue;
    if (previous) x += data.kerning[previous + character] || 0;
    placed.push({ glyph, x });
    x += glyph.advance;
    previous = character;
  }
  return { placed, width: x };
}

// One glyph as SVG paths, placed at x with the y axis flipped.
function glyphSvg(item, data, strandColour) {
  const parts = [`<g transform="translate(${item.x} ${data.ascent}) scale(1 -1)">`];
  if (item.glyph.face) parts.push(`<path fill="${COLOURS.face}" d="${data.paths[item.glyph.face]}"/>`);
  if (item.glyph.strand) parts.push(`<path fill="${strandColour}" d="${data.paths[item.glyph.strand]}"/>`);
  parts.push("</g>");
  return parts.join("");
}

// The whole SVG document for the text.
function makeSvg(text, data, ground) {
  const { placed, width } = layout(text, data);
  const height = data.ascent + data.descent;
  const fullWidth = Math.max(width, 1) + 2 * PADDING;
  const fullHeight = height + 2 * PADDING;
  const strandColour = ground ? COLOURS.white : COLOURS.ground;
  const background = ground ? `<rect width="${fullWidth}" height="${fullHeight}" fill="${COLOURS.ground}"/>` : "";
  const glyphs = placed.map((item) => glyphSvg(item, data, strandColour)).join("");
  return (
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${fullWidth} ${fullHeight}" ` +
    `width="${fullWidth * PNG_SCALE}" height="${fullHeight * PNG_SCALE}">` +
    `${background}<g transform="translate(${PADDING} ${PADDING})">${glyphs}</g></svg>`
  );
}

function currentSvg() {
  const data = glyphData[boldBox.checked ? "bold" : "regular"];
  return makeSvg(input.value, data, groundBox.checked);
}

function fileStem() {
  const stem = input.value.trim().replace(/[^A-Za-z0-9]+/g, "-").replace(/^-|-$/g, "");
  return "margazhi-" + (stem || "kolam").toLowerCase();
}

function save(blob, filename) {
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = filename;
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

function update() {
  if (glyphData) preview.innerHTML = currentSvg();
}

function saveSvg() {
  save(new Blob([currentSvg()], { type: "image/svg+xml" }), fileStem() + ".svg");
}

function savePng() {
  const svg = currentSvg();
  const image = new Image();
  image.onload = () => {
    const canvas = document.createElement("canvas");
    canvas.width = image.width;
    canvas.height = image.height;
    canvas.getContext("2d").drawImage(image, 0, 0);
    canvas.toBlob((blob) => save(blob, fileStem() + ".png"), "image/png");
  };
  image.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
}

input.addEventListener("input", update);
boldBox.addEventListener("change", update);
groundBox.addEventListener("change", update);
document.getElementById("save-svg").addEventListener("click", saveSvg);
document.getElementById("save-png").addEventListener("click", savePng);

fetch("./fonts/web/margazhi-paths.json")
  .then((response) => response.json())
  .then((data) => {
    glyphData = data;
    update();
  });
