// Canvas2D painted textures (our own). All deterministic.
import * as THREE from './lib/three.module.js';

export const rng = (seed) => { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); };
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
export const tex = (c, rx = 1, ry = 1) => {
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
};
const hsl = (h, s, l, a = 1) => `hsla(${h},${s}%,${l}%,${a})`;
const speckle = (g, w, h, r, n, cols, rad = [1, 3]) => { for (let i = 0; i < n; i++) { g.fillStyle = cols[(r() * cols.length) | 0]; g.beginPath(); g.ellipse(r() * w, r() * h, rad[0] + r() * rad[1], rad[0] + r() * rad[1] * 0.7, r() * 3, 0, 7); g.fill(); } };

export function planks(seed = 1, rot = 0) {
  const [c, g] = cv(512, 512), r = rng(seed), n = 8, w = 512 / n;
  for (let i = 0; i < n; i++) {
    const L = 52 + r() * 10, H = 30 + r() * 6;
    g.fillStyle = hsl(H, 42, L); g.fillRect(i * w, 0, w, 512);
    for (let k = 0; k < 14; k++) { g.strokeStyle = hsl(H - 4, 40, L - 10 - r() * 8, 0.5); g.lineWidth = 1 + r() * 2; g.beginPath(); const x = i * w + 4 + r() * (w - 8); g.moveTo(x, 0); g.bezierCurveTo(x + r() * 6 - 3, 170, x + r() * 6 - 3, 340, x + r() * 4 - 2, 512); g.stroke(); }
    const cut = r() * 512; g.fillStyle = 'rgba(40,24,14,.9)'; g.fillRect(i * w, cut, w, 4);
    for (const y of [cut - 18, cut + 18]) { g.fillStyle = '#2b2620'; g.beginPath(); g.arc(i * w + w * 0.3, y, 2.6, 0, 7); g.arc(i * w + w * 0.7, y, 2.6, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(30,18,10,.95)'; g.fillRect(i * w, 0, 3, 512);
    if (r() < 0.5) { g.fillStyle = hsl(H, 40, L - 16, .8); g.beginPath(); g.ellipse(i * w + w / 2, r() * 512, 5, 9, 0, 0, 7); g.fill(); }
  }
  return c;
}
export function beam(seed = 2, base = [30, 40, 40]) {
  const [c, g] = cv(256, 512), r = rng(seed);
  g.fillStyle = hsl(base[0], base[1], base[2]); g.fillRect(0, 0, 256, 512);
  for (let k = 0; k < 40; k++) { g.strokeStyle = hsl(base[0] - 3, base[1], base[2] - 8 - r() * 10, .45); g.lineWidth = 1 + r() * 3; g.beginPath(); const x = r() * 256; g.moveTo(x, 0); g.bezierCurveTo(x + 8, 170, x - 8, 340, x + r() * 10 - 5, 512); g.stroke(); }
  return c;
}
/** rotting pile: wet dark lower part, moss, rot holes, pale fungus streaks */
export function rotten(seed = 3) {
  const [c, g] = cv(256, 1024), r = rng(seed);
  const gr = g.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, '#6b4a2e'); gr.addColorStop(0.45, '#4f3722'); gr.addColorStop(0.8, '#33281c'); gr.addColorStop(1, '#22231a');
  g.fillStyle = gr; g.fillRect(0, 0, 256, 1024);
  for (let k = 0; k < 50; k++) { g.strokeStyle = `rgba(20,12,6,${.3 + r() * .4})`; g.lineWidth = 1 + r() * 3; g.beginPath(); const x = r() * 256; g.moveTo(x, 0); g.bezierCurveTo(x + 10, 300, x - 10, 700, x + r() * 10 - 5, 1024); g.stroke(); }
  // moss bands near the water line and patches
  for (let i = 0; i < 260; i++) { const y = 650 + Math.pow(r(), 0.6) * 374; g.fillStyle = hsl(85 + r() * 25, 45, 26 + r() * 14, .85); g.beginPath(); g.ellipse(r() * 256, y, 4 + r() * 12, 3 + r() * 6, 0, 0, 7); g.fill(); }
  for (let i = 0; i < 70; i++) { g.fillStyle = hsl(95, 40, 30 + r() * 10, .8); g.beginPath(); g.ellipse(r() * 256, r() * 650, 3 + r() * 8, 2 + r() * 5, 0, 0, 7); g.fill(); }
  // rot holes with cracks
  for (let i = 0; i < 9; i++) {
    const x = r() * 256, y = 200 + r() * 760, w = 10 + r() * 26, h = 18 + r() * 50;
    g.fillStyle = '#120c08'; g.beginPath(); g.ellipse(x, y, w, h, 0, 0, 7); g.fill();
    g.strokeStyle = '#8a6a48'; g.lineWidth = 3; g.beginPath(); g.ellipse(x - 2, y - 2, w, h, 0, 3.6, 5.6); g.stroke();
    g.strokeStyle = '#120c08'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x, y - h); g.lineTo(x + 6, y - h - 40 - r() * 60); g.moveTo(x, y + h); g.lineTo(x - 5, y + h + 30 + r() * 50); g.stroke();
  }
  // pale fungus spots
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(226,214,180,${.5 + r() * .4})`; g.beginPath(); g.ellipse(r() * 256, 150 + r() * 700, 2 + r() * 4, 2 + r() * 3, 0, 0, 7); g.fill(); }
  return c;
}
export function stone(seed = 4, hue = 36, sat = 14, lig = 66, bw = 128, bh = 64) {
  const [c, g] = cv(512, 512), r = rng(seed);
  g.fillStyle = '#4a4238'; g.fillRect(0, 0, 512, 512);
  for (let row = 0; row < 512 / bh; row++) for (let col = -1; col < 512 / bw + 1; col++) {
    const x = col * bw + (row % 2) * bw / 2, y = row * bh, L = lig - 6 + r() * 12;
    g.fillStyle = hsl(hue + r() * 8 - 4, sat, L); g.beginPath(); g.roundRect(x + 3, y + 3, bw - 6, bh - 6, 6); g.fill();
    g.fillStyle = hsl(hue, sat, L + 7, .6); g.fillRect(x + 6, y + 5, bw - 14, 5);
    g.fillStyle = hsl(hue, sat, L - 12, .5); g.fillRect(x + 6, y + bh - 10, bw - 12, 5);
    speckle(g, 0, 0, r, 0, ['#000']);
    for (let k = 0; k < 6; k++) { g.fillStyle = hsl(hue, sat, L - 8 - r() * 8, .6); g.beginPath(); g.ellipse(x + r() * bw, y + r() * bh, 2 + r() * 5, 1 + r() * 3, 0, 0, 7); g.fill(); }
  }
  return c;
}
export function mossy(c0, seed = 5, amt = 1) {
  const [c, g] = cv(c0.width, c0.height), r = rng(seed); g.drawImage(c0, 0, 0);
  for (let i = 0; i < 500 * amt; i++) { const y = c.height * (0.4 + 0.6 * Math.pow(r(), 0.5)); g.fillStyle = hsl(90 + r() * 30, 40, 28 + r() * 16, .85); g.beginPath(); g.ellipse(r() * c.width, y, 4 + r() * 10, 3 + r() * 6, 0, 0, 7); g.fill(); }
  // ivy strands with leaves
  for (let s = 0; s < 8 * amt; s++) {
    let x = r() * c.width, y = c.height;
    for (let k = 0; k < 40; k++) { x += (r() - 0.5) * 18; y -= 8 + r() * 6; g.fillStyle = hsl(100 + r() * 20, 45, 30 + r() * 15); g.beginPath(); g.ellipse(x, y, 7, 5, r() * 3, 0, 7); g.fill(); g.strokeStyle = '#1d2b14'; g.lineWidth = 1.5; g.stroke(); }
  }
  return c;
}
export function grass(seed = 6) {
  const [c, g] = cv(512, 512), r = rng(seed);
  g.fillStyle = '#6fa04a'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 90; i++) { g.fillStyle = hsl(85 + r() * 20, 42, 38 + r() * 14, .5); g.beginPath(); g.ellipse(r() * 512, r() * 512, 20 + r() * 50, 12 + r() * 30, r() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 1400; i++) { const x = r() * 512, y = r() * 512; g.strokeStyle = hsl(80 + r() * 30, 45, 30 + r() * 25, .9); g.lineWidth = 1.5; g.beginPath(); g.moveTo(x, y); g.lineTo(x + r() * 4 - 2, y - 5 - r() * 7); g.stroke(); }
  for (let i = 0; i < 30; i++) { g.fillStyle = ['#f3e27a', '#ffffff', '#e8a0c0'][i % 3]; g.beginPath(); g.arc(r() * 512, r() * 512, 2.5, 0, 7); g.fill(); }
  return c;
}
export function dirt(seed = 7) {
  const [c, g] = cv(512, 512), r = rng(seed);
  g.fillStyle = '#a88a62'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 300; i++) { g.fillStyle = hsl(30 + r() * 10, 25, 40 + r() * 25, .6); g.beginPath(); g.ellipse(r() * 512, r() * 512, 3 + r() * 14, 2 + r() * 8, r() * 3, 0, 7); g.fill(); }
  return c;
}
export function plaster(seed = 8, hue = 40) {
  const [c, g] = cv(256, 256), r = rng(seed);
  g.fillStyle = hsl(hue, 40, 86); g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 40; i++) { g.fillStyle = hsl(hue, 30, 76 + r() * 8, .5); g.beginPath(); g.ellipse(r() * 256, r() * 256, 10 + r() * 30, 6 + r() * 16, 0, 0, 7); g.fill(); }
  g.fillStyle = hsl(hue, 20, 60, .5); g.fillRect(0, 236, 256, 20);
  return c;
}
export function roof(seed = 9) {
  const [c, g] = cv(256, 256), r = rng(seed);
  g.fillStyle = '#7b2e1c'; g.fillRect(0, 0, 256, 256);
  for (let row = 0; row < 8; row++) for (let col = 0; col < 8; col++) {
    const x = col * 32 + (row % 2) * 16, y = row * 32; g.fillStyle = hsl(12 + r() * 8, 58, 42 + r() * 10);
    g.beginPath(); g.ellipse(x + 16, y + 16, 14, 17, 0, 0, Math.PI); g.lineTo(x + 2, y); g.fill();
    g.fillStyle = 'rgba(255,220,180,.25)'; g.fillRect(x + 6, y + 2, 5, 22);
  }
  return c;
}
export function marble(seed = 10) {
  const [c, g] = cv(256, 512), r = rng(seed);
  g.fillStyle = '#efe7d6'; g.fillRect(0, 0, 256, 512);
  for (let i = 0; i < 8; i++) { g.fillStyle = 'rgba(160,140,110,.25)'; g.fillRect(i * 32 + 2, 0, 6, 512); }
  for (let k = 0; k < 10; k++) { g.strokeStyle = 'rgba(150,140,130,.35)'; g.lineWidth = 1.5; g.beginPath(); let x = r() * 256, y = 0; g.moveTo(x, y); while (y < 512) { x += r() * 30 - 15; y += 20 + r() * 30; g.lineTo(x, y); } g.stroke(); }
  return c;
}
export function banner() {
  const [c, g] = cv(256, 512);
  g.fillStyle = '#b8282b'; g.fillRect(0, 0, 256, 512);
  g.fillStyle = '#8a1c22'; for (let i = 0; i < 5; i++) g.fillRect(20 + i * 50, 0, 12, 512);
  g.strokeStyle = '#e6b84a'; g.lineWidth = 12; g.strokeRect(14, 14, 228, 484);
  g.fillStyle = '#e6b84a'; g.font = 'bold 66px DejaVu Serif, serif'; g.textAlign = 'center'; g.fillText('SPQR', 128, 300);
  g.lineWidth = 9; g.beginPath(); g.arc(128, 180, 60, 0.4, Math.PI - 0.4, true); g.stroke();
  for (let i = 0; i < 9; i++) { const a = Math.PI + 0.35 + i * 0.3; g.beginPath(); g.ellipse(128 + Math.cos(a) * 60, 180 - Math.sin(a) * 60 * -1, 10, 5, a, 0, 7); g.fill(); }
  for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(i * 32, 512); g.lineTo(i * 32 + 16, 470); g.lineTo(i * 32 + 32, 512); g.fillStyle = '#000'; g.globalCompositeOperation = 'destination-out'; g.fill(); g.globalCompositeOperation = 'source-over'; }
  return c;
}
/** interior of the helmet, planar-mapped: rusty iron + the carved message */
export function helmetInside(reveal = 1) {
  const [c, g] = cv(1024, 1024), r = rng(77);
  const gr = g.createRadialGradient(512, 512, 40, 512, 512, 520); gr.addColorStop(0, '#6d675e'); gr.addColorStop(0.7, '#575148'); gr.addColorStop(1, '#3a352f');
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 220; i++) { g.fillStyle = hsl(22 + r() * 12, 55, 28 + r() * 16, .35 + r() * .4); g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 4 + r() * 26, 3 + r() * 14, r() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 90; i++) { g.strokeStyle = `rgba(30,26,22,${.2 + r() * .3})`; g.lineWidth = 1 + r() * 2; g.beginPath(); const x = r() * 1024, y = r() * 1024; g.moveTo(x, y); g.lineTo(x + r() * 60 - 30, y + r() * 60 - 30); g.stroke(); }
  const lines = ['THE BRIDGE', 'IS NOT', 'SAFE'], ys = [400, 530, 670], sz = [104, 112, 150];
  g.textAlign = 'center'; g.textBaseline = 'middle';
  lines.forEach((t, li) => {
    g.font = `bold ${sz[li]}px DejaVu Serif, serif`;
    const w = g.measureText(t).width; let x = 512 - w / 2;
    for (const ch of t) {
      const cw = g.measureText(ch).width, a = (r() - 0.5) * 0.12, dy = (r() - 0.5) * 10;
      g.save(); g.translate(x + cw / 2, ys[li] + dy); g.rotate(a);
      g.fillStyle = '#d6cdbd'; g.fillText(ch, 3, 4);       // lit lower lip of the groove
      g.fillStyle = '#16120f'; g.fillText(ch, 0, 0);       // groove
      g.fillStyle = 'rgba(70,60,50,.9)'; g.fillText(ch, -2, -3);
      g.restore(); x += cw;
    }
  });
  // scratch-out flourish under the words
  g.strokeStyle = '#16120f'; g.lineWidth = 7; g.beginPath(); g.moveTo(330, 765); g.lineTo(700, 760); g.stroke();
  g.strokeStyle = '#cbbfa9'; g.lineWidth = 3; g.beginPath(); g.moveTo(332, 772); g.lineTo(702, 767); g.stroke();
  return c;
}
export function tiles(seed = 20, base = [205, 18, 82], accent = [32, 45, 78], tw = 64, th = 64) {
  // bathroom wall/floor tiles: subtle per-tile lightness variance + grout lines.
  const [c, g] = cv(512, 512), r = rng(seed);
  g.fillStyle = '#cfc8b8'; g.fillRect(0, 0, 512, 512); // grout
  for (let row = 0; row < 512 / th; row++) for (let col = 0; col < 512 / tw; col++) {
    const x = col * tw, y = row * th, L = base[2] - 4 + r() * 8;
    const acc = (row + col) % 7 === 3; // sparse accent tile
    g.fillStyle = acc ? hsl(accent[0], accent[1], accent[2] - 3 + r() * 6) : hsl(base[0], base[1], L);
    g.fillRect(x + 2, y + 2, tw - 4, th - 4);
    g.fillStyle = `hsla(${base[0]},${base[1]}%,${Math.min(96, L + 9)}%,.55)`; g.fillRect(x + 2, y + 2, tw - 4, 5);
    g.fillStyle = `hsla(${base[0]},${base[1]}%,${Math.max(20, L - 10)}%,.5)`; g.fillRect(x + 2, y + th - 7, tw - 4, 5);
  }
  return c;
}
/** ---------- 3D semi-realistic painters (kit-051-3d) ----------
 * Soft, low-contrast textures: gentle vertical gradients + faint noise
 * blotches, NO dark seams, no nail dots, no hard outlines. Made for
 * MeshStandardMaterial under soft env light, not the toon gradient. */
export function softWall(seed = 40, hue = 174, sat = 55, lig = 52) {
  const [c, g] = cv(512, 512), r = rng(seed);
  const gr = g.createLinearGradient(0, 0, 0, 512);
  gr.addColorStop(0, hsl(hue, sat, lig + 6)); gr.addColorStop(0.55, hsl(hue, sat, lig)); gr.addColorStop(1, hsl(hue, sat - 4, lig - 7));
  g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 90; i++) { g.fillStyle = hsl(hue + (r() - 0.5) * 10, sat, lig + (r() - 0.5) * 10, 0.05 + r() * 0.06); g.beginPath(); g.ellipse(r() * 512, r() * 512, 20 + r() * 60, 14 + r() * 40, r() * 3, 0, 7); g.fill(); }
  return c;
}
export function softWood(seed = 41, hue = 30, sat = 45, lig = 52) {
  const [c, g] = cv(512, 512), r = rng(seed), n = 6, w = 512 / n;
  for (let i = 0; i < n; i++) {
    const L = lig + (r() - 0.5) * 8, H = hue + (r() - 0.5) * 6;
    g.fillStyle = hsl(H, sat, L); g.fillRect(i * w, 0, w, 512);
    for (let k = 0; k < 8; k++) { g.strokeStyle = hsl(H - 3, sat - 6, L - 7 - r() * 5, 0.28); g.lineWidth = 1 + r() * 1.5; g.beginPath(); const x = i * w + 4 + r() * (w - 8); g.moveTo(x, 0); g.bezierCurveTo(x + r() * 6 - 3, 170, x + r() * 6 - 3, 340, x + r() * 4 - 2, 512); g.stroke(); }
    g.fillStyle = `hsla(${H},${sat}%,${L - 12}%,.35)`; g.fillRect(i * w, 0, 1.5, 512); // faint seam only
  }
  return c;
}
export function softFabric(seed = 42, hue = 8, sat = 70, lig = 55) {
  // woven cloth: base + fine cross-hatch + soft large-scale shading waves.
  const [c, g] = cv(512, 512), r = rng(seed);
  g.fillStyle = hsl(hue, sat, lig); g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 4) { g.fillStyle = `hsla(${hue},${sat}%,${lig - 6}%,.18)`; g.fillRect(0, y, 512, 1.5); }
  for (let x = 0; x < 512; x += 4) { g.fillStyle = `hsla(${hue},${sat}%,${lig + 6}%,.12)`; g.fillRect(x, 0, 1.5, 512); }
  for (let i = 0; i < 8; i++) { const x = r() * 512; const gr = g.createLinearGradient(x - 60, 0, x + 60, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(0.5, `hsla(${hue},${sat}%,${lig - 10}%,.20)`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - 60, 0, 120, 512); }
  for (let i = 0; i < 500; i++) { g.fillStyle = hsl(hue, sat, lig + (r() - 0.5) * 12, 0.10); g.fillRect(r() * 512, r() * 512, 2, 2); }
  return c;
}
/** r7 — blanket fold-shading (kit-051-3d-v9, the NAMED fix).
 * Painted light/dark fold bands BAKED into the blanket material, aligned
 * to the fold GEOMETRY in worlds.js buildBedroomPixar (same phases):
 *   main  sin(11x + 3z), fine sin(23x + 6z + 1.7), cross sin(9z + 2x),
 *   centre spine ridge (z ~ 0, torso x -1.3..0.4).
 * Geometry alone never shaded: the diffuse hemi (1.6) washes the normals
 * out and the old softFabric texture only varied ±2 lightness. So the
 * shading is painted per-pixel: lightness = base + k*cos(phase) — crest
 * flank light, valley dark — plus a bright spine crest, a dark tuck
 * shadow at the head edge, dark foot drape and dark side edges.
 * UV alignment (PlaneGeometry 3.0 x 2.0, rotateX(-PI/2), flipY texture):
 *   canvas x -> u -> local x = (cx/W)*3 - 1.5
 *   canvas y -> v = 1 - cy/H -> local z = 2v - 1 = 1 - 2*cy/H
 * (v = (1-y)/2 in PlaneGeometry, z = -y after rotateX(-90).) The texture
 * MUST be used with repeat 1,1 — one canvas = the whole blanket — or the
 * bands drift off the geometry folds. Per-pixel ImageData, 1024x683
 * (3:2, the plane's aspect), so bands stay sharp in the f60 close-up. */
export function blanketFolds(seed = 64, hue = 4, sat = 85, lig = 48) {
  const W = 1024, H = 683;
  const [c, g] = cv(W, H), r = rng(seed);
  const img = g.createImageData(W, H), d = img.data;
  const sstep = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  const hsl2rgb = (h, s, l) => {
    s /= 100; l /= 100;
    const k = (n) => (n + h / 30) % 12, a = s * Math.min(l, 1 - l);
    const f = (n) => l - a * Math.max(-1, Math.min(k(n) - 3, Math.min(9 - k(n), 1)));
    return [Math.round(f(0) * 255), Math.round(f(8) * 255), Math.round(f(4) * 255)];
  };
  for (let cy = 0; cy < H; cy++) {
    const z = 1 - (2 * cy) / H; // local blanket z, -1..1
    for (let cx = 0; cx < W; cx++) {
      const x = (cx / W) * 3 - 1.5; // local blanket x, -1.5..1.5
      const sx = sstep(-1.35, -1.05, x) * (1 - sstep(0.35, 0.65, x));
      const wob = 0.30 * Math.sin(z * 4.0 + 1.3) + 0.20 * Math.sin(x * 5.0 + 0.7); // bands bend slightly, not ruler-straight
      const env = 0.35 + 0.65 * sx; // folds fade where the blanket flattens (head/foot ends)
      let dL = 15 * Math.cos(11 * x + 3 * z + wob) * env;      // main folds: light flank / dark valley
      dL += 6 * Math.cos(23 * x + 6 * z + 1.7) * env;           // fine folds
      dL += 7 * Math.cos(9 * z + 2 * x) * sx;                   // cross-folds
      dL += 9 * sx * sstep(-1.3, -1.0, x) * (1 - sstep(0.1, 0.4, x)) * Math.max(0, Math.cos((z / 0.55) * Math.PI / 2)); // bright spine crest
      dL -= 10 * (1 - sstep(-1.3, -1.05, x));                   // tuck shadow at the head edge
      dL -= 10 * sstep(1.05, 1.35, x);                          // dark foot drape
      dL -= 6 * sstep(0.8, 1.0, Math.abs(z));                    // dark side edges
      dL += (r() - 0.5) * 5;                                     // woven grain
      const L = Math.max(24, Math.min(70, lig + dL));
      const S = Math.max(55, Math.min(95, sat - dL * 0.4));     // valleys a touch deeper/more saturated
      const [rr, gg, bb] = hsl2rgb(hue, S, L);
      const i = (cy * W + cx) * 4;
      d[i] = rr; d[i + 1] = gg; d[i + 2] = bb; d[i + 3] = 255;
    }
  }
  g.putImageData(img, 0, 0);
  return c;
}
export function softSheet(seed = 43) {
  // white bedding: near-white with faint warm shading waves, no seams.
  const [c, g] = cv(512, 512), r = rng(seed);
  g.fillStyle = '#fdfaf2'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 60; i++) { g.fillStyle = `hsla(40,25%,${78 + r() * 10}%,.35)`; g.beginPath(); g.ellipse(r() * 512, r() * 512, 20 + r() * 50, 12 + r() * 30, r() * 3, 0, 7); g.fill(); }
  return c;
}
export function softTissue(seed = 50, hue = 6, sat = 62, lig = 42) {
  // moist mucosal tissue: deep red base, darker + lighter blotches,
  // fine speckles — for the 3D nose interior (Zack-style mechanism shot).
  const [c, g] = cv(512, 512), r = rng(seed);
  g.fillStyle = hsl(hue, sat, lig); g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 110; i++) { g.fillStyle = hsl(hue + (r() - 0.5) * 12, sat, lig + (r() - 0.5) * 16, 0.10 + r() * 0.12); g.beginPath(); g.ellipse(r() * 512, r() * 512, 14 + r() * 55, 10 + r() * 38, r() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 26; i++) { g.fillStyle = hsl(hue, sat + 8, lig - 12, 0.16 + r() * 0.14); g.beginPath(); g.ellipse(r() * 512, r() * 512, 6 + r() * 18, 5 + r() * 12, r() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 420; i++) { g.fillStyle = hsl(hue, sat, lig + (r() - 0.5) * 22, 0.12); g.fillRect(r() * 512, r() * 512, 2, 2); }
  return c;
}
/** v10 — veined wet mucosa. softTissue base + a branching VEIN network
 * (dark-red thin curves that fork, like the v8 plates) + pale glossy
 * highlight streaks + wet speckles. This is what makes a turbinate read
 * as living flesh instead of a smooth pod: at full-frame distance the
 * veins break the surface into folds and the gloss catches the lights. */
export function mucosaVeins(seed = 50, hue = 6, sat = 62, lig = 42) {
  const c = softTissue(seed, hue, sat, lig), g = c.getContext('2d'), r = rng(seed + 1000);
  const vein = (x, y, a, len, w) => {
    g.strokeStyle = `hsla(${hue - 3},${sat + 12}%,${Math.max(14, lig - 20)}%,${0.28 + r() * 0.25})`;
    g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, y);
    let px = x, py = y, ang = a;
    for (let k = 0; k < 5; k++) {
      ang += (r() - 0.5) * 1.1;
      const nx = px + Math.cos(ang) * len / 5, ny = py + Math.sin(ang) * len / 5;
      g.quadraticCurveTo(px + Math.cos(ang) * len / 10, py + Math.sin(ang) * len / 10, nx, ny);
      px = nx; py = ny;
      if (k === 2 && r() < 0.7) vein(px, py, ang + (r() < 0.5 ? 0.9 : -0.9), len * 0.5, Math.max(0.7, w * 0.6));
    }
    g.stroke();
  };
  for (let i = 0; i < 26; i++) vein(r() * 512, r() * 512, r() * Math.PI * 2, 60 + r() * 130, 1 + r() * 1.8);
  // pale wet sheen streaks (catch the point lights as gloss bands)
  for (let i = 0; i < 18; i++) {
    g.strokeStyle = `hsla(${hue + 8},${sat - 10}%,${Math.min(78, lig + 26)}%,${0.10 + r() * 0.12})`;
    g.lineWidth = 3 + r() * 7; g.lineCap = 'round'; g.beginPath();
    const x = r() * 512, y = r() * 512; g.moveTo(x, y);
    g.quadraticCurveTo(x + (r() - 0.5) * 120, y + (r() - 0.5) * 120, x + (r() - 0.5) * 220, y + (r() - 0.5) * 140); g.stroke();
  }
  // wet droplets
  for (let i = 0; i < 90; i++) { g.fillStyle = `hsla(${hue + 6},40%,${Math.min(85, lig + 30)}%,${0.25 + r() * 0.3})`; g.beginPath(); g.arc(r() * 512, r() * 512, 1 + r() * 2.6, 0, 7); g.fill(); }
  return c;
}
export function radial(col = '0,0,0', a = 0.55) {
  const [c, g] = cv(128, 128), gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(0.55, `rgba(${col},${a * 0.6})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return c;
}
