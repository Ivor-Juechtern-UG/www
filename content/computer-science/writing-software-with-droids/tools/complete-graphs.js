/**
 * complete-graphs.js: draws the communication lines between people, each connected with each,
 * as SVG for the article Writing Software w/ Droids.
 *
 * How to run, from the root of the repository:
 *
 *     node content/computer-science/writing-software-with-droids/tools/complete-graphs.js
 *
 * Writes into the images folder of the article:
 * - complete-graphs-1-to-9.svg: nine small drawings, 1 to 9 people, in a 3 × 3 grid.
 * - complete-graph-10.svg: 10 people in a circle; one person and that person's 9 lines in grey,
 *   the 36 lines among the other 9 people in red.
 *
 * n people have n × (n − 1) / 2 lines between them (Fred Brooks, The Mythical Man-Month, 1975).
 * Plain JavaScript, no dependencies.
 */
'use strict';

const fs = require('fs');
const path = require('path');

const RED = '#c8102e';
const GREY = '#a7a9ac';
const TEXT = '#6d6e71';
const FONT = 'Helvetica, Arial, sans-serif';

/** The positions of n points on a circle, the first one at the top. */
function circle(n, cx, cy, r) {
  if (n === 1) return [[cx, cy]];
  const points = [];
  for (let i = 0; i < n; i++) {
    const angle = -Math.PI / 2 + (2 * Math.PI * i) / n;
    points.push([cx + r * Math.cos(angle), cy + r * Math.sin(angle)]);
  }
  return points;
}

/** A number rounded to two decimals, for short SVG. */
function round(x) {
  return Math.round(x * 100) / 100;
}

/** The lines and dots of n people, each connected with each; colourOf(i) gives the colour of person i, lineColour(i, j) the colour of a line. */
function graph(n, cx, cy, r, dot, width, colourOf, lineColour) {
  const p = circle(n, cx, cy, r);
  let svg = '';
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      svg += `<line x1="${round(p[i][0])}" y1="${round(p[i][1])}" x2="${round(p[j][0])}" y2="${round(p[j][1])}" stroke="${lineColour(i, j)}" stroke-width="${width}" stroke-linecap="round"/>`;
    }
  }
  for (let i = 0; i < n; i++) {
    svg += `<circle cx="${round(p[i][0])}" cy="${round(p[i][1])}" r="${dot}" fill="${colourOf(i)}"/>`;
  }
  return svg;
}

/** The number of lines between n people. */
function lines(n) {
  return (n * (n - 1)) / 2;
}

/** Nine drawings, 1 to 9 people, in a 3 × 3 grid. */
function grid() {
  const cell = 200;
  const size = cell * 3;
  let body = '';
  for (let n = 1; n <= 9; n++) {
    const col = (n - 1) % 3;
    const row = Math.floor((n - 1) / 3);
    const cx = col * cell + cell / 2;
    const cy = row * cell + cell / 2 - 12;
    body += graph(n, cx, cy, 62, 7, 2, () => RED, () => RED);
    const label = `${n} ${n === 1 ? 'person' : 'people'}, ${lines(n)} ${lines(n) === 1 ? 'line' : 'lines'}`;
    body += `<text x="${cx}" y="${row * cell + cell - 22}" text-anchor="middle" font-family="${FONT}" font-size="14" fill="${TEXT}">${label}</text>`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${size} ${size}" width="${size}" height="${size}"><rect width="${size}" height="${size}" fill="#ffffff"/>${body}</svg>\n`;
}

/** Ten people in a circle: person 0 and that person's lines in grey, the rest in red. */
function ten() {
  const size = 600;
  const isOne = (i) => i === 0;
  let body = graph(10, size / 2, size / 2 - 10, 230, 11, 2.5,
    (i) => (isOne(i) ? GREY : RED),
    (i, j) => (isOne(i) || isOne(j) ? GREY : RED));
  body += `<text x="${size / 2}" y="${size - 18}" text-anchor="middle" font-family="${FONT}" font-size="15" fill="${TEXT}">10 people, 45 lines: the newcomer in grey has 9, the other 9 people share 36</text>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${size} ${size}" width="${size}" height="${size}"><rect width="${size}" height="${size}" fill="#ffffff"/>${body}</svg>\n`;
}

const images = path.join(__dirname, '..', 'images');
fs.writeFileSync(path.join(images, 'complete-graphs-1-to-9.svg'), grid());
fs.writeFileSync(path.join(images, 'complete-graph-10.svg'), ten());
console.log('Written: complete-graphs-1-to-9.svg, complete-graph-10.svg');
