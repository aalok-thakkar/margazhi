// Try it: draws the typed text from the Margazhi Color glyph outlines as
// SVG, and saves it as SVG or PNG.  Copyright 2026 Aalok Thakkar. MIT License.

const COLOURS = { ground: "#3B2A20", face: "#A43C0E", white: "#FFFFFF" };
const PADDING = 150; // font units of ground around the text
const PNG_SCALE = 0.5; // PNG pixels per font unit
const PREVIEW_HEIGHT = 150; // largest preview height in CSS pixels

const input = document.getElementById("name");
const boldBox = document.getElementById("name-bold");
const groundBox = document.getElementById("name-ground");
const preview = document.getElementById("name-preview");
const emptyNote = document.getElementById("name-empty");
const saveButtons = [document.getElementById("save-png"), document.getElementById("save-svg")];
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

// Show the text at PREVIEW_HEIGHT, or smaller when it is too wide for the box.
function update() {
  if (!glyphData) return;
  const empty = layout(input.value, glyphData.regular).placed.length === 0;
  preview.hidden = empty;
  emptyNote.hidden = !empty;
  saveButtons.forEach((button) => (button.disabled = empty));
  preview.classList.toggle("transparent", !groundBox.checked);
  if (empty) return;
  preview.innerHTML = currentSvg();
  const svg = preview.querySelector("svg");
  const [, , width, height] = svg.getAttribute("viewBox").split(" ").map(Number);
  const shown = Math.min(PREVIEW_HEIGHT, (preview.clientWidth * height) / width);
  svg.style.height = shown + "px";
  svg.style.width = (shown * width) / height + "px";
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
window.addEventListener("resize", update);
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
