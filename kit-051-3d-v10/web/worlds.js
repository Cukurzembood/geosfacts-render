// Background-variation system for the cartoon-short-kit engine.
//
// Every video picks ONE world by id (story.js `WORLD`). A world is a
// self-contained 3D set: its own palette, lighting direction, layout and
// props, built by one function that receives the engine context
// (THREE, scene, world group, the main.js helpers add/box/tbox/texM/toon,
// painters P, Pen module T, rx, DECK).
//
// RULES (baked in, not a suggestion):
//  1. Never reuse the same establishing shot twice — every shot in a video
//     gets its own camera (see story.js CAMS), and every video gets its own
//     world + palette. A second video in the same world must change the
//     palette, the time of day, or the camera side — preferably all three.
//  2. The narrator is a 2D card; the world is the 3D set around them. The
//     world builder must leave a clear standing spot (SOL) with nothing
//     between it and the cameras.
//  3. Cutaway diagrams (cutaways.js) carry the science; the world carries
//     the place. Keep them separate: boards are cards, worlds are meshes.
//
// HOW TO ADD A NEW WORLD for the next video:
//  1. Add an entry to WORLDS below (id, human description, palette notes).
//  2. Write build<Name>(ctx) following buildBathroom: floor at y = DECK,
//     room/set roughly centred on x = -21.5, z = 0 (the narrator's SOL),
//     everything opaque so the old sky/hills never show through.
//  3. Add a matching light palette in story.js LIGHTS (warm/cool, sun az/el
//     through the world's window or open side) and set story.js WORLD to it.
//  4. Re-block the cameras in story.js CAMS for the new layout (wide /
//     close-up / tracking / pull-back — at least one of each per video).
//  5. Register the id in the `buildWorld` switch at the bottom of this file.
//
// The old bridge world lives in main.js behind `WORLD === 'bridge'` and is
// kept as the fallback example; new videos should NOT reuse it unchanged.

export const WORLDS = {
  bridge: {
    label: "Roman bridge over a river (v1, video 049 first render)",
    palette: "outdoor day / golden hour, river blue + grass green",
    note: "Legacy set. Do not reuse for a new video without re-paleting it.",
  },
  bathroom: {
    label: "Warm bathroom at night (video 049 v2 — the pee-shiver story)",
    palette: "cream + pale-blue tile, mustard rug (matches the nerd vest), warm tungsten light",
    props: "tub, sink + mirror, toilet, window, towel rail, rug, shelf of books, plant",
  },
  nightlane: {
    label: "Foggy night street, crooked houses, one lit window (eerie test — 'The Window That Watched Back')",
    palette: "dark blue-grey + cobbles, one amber window, warm streetlamps, pale moon",
    props: "3 house facades, 2 streetlamps (one flickers), bare tree, fence, barrel + crate",
  },
  bedroom: {
    label: "Bright bold daytime bedroom (kit-051v2 explainer — bold colors, bright light)",
    palette: "aqua-teal walls + coral blanket + sunny yellow rug, daylight through the window",
    props: "bed + pillow + coral blanket, nightstand + lamp, sunny window, rug, shelf of books, mint wardrobe",
  },
  bedroom3d: {
    label: "3D SEMI-REALISTIC bedroom (kit-051-3d test — standard materials, soft light, no ink)",
    palette: "same bold aqua-teal + coral + yellow, but real 3D: dented pillow, folded blanket, soft shadows",
    props: "bed with dented pillow + folded blanket over the body bump, nightstand + warm lamp, sunny window, rug, shelf of books, mint wardrobe",
  },
  bedroomPixar: {
    label: "3D PIXAR bedroom (kit-051-3d-v9 — FULL PIVOT: warm bright daylight, saturated harmonious palette, soft rounded forms)",
    palette: "warm cream walls + honey wood + rich red blanket + sunny yellow rug + bright day sky — bright and friendly, not moody",
    props: "bed with dented pillow + folded blanket, nightstand + warm lamp + books + glass + alarm clock + phone, sunny window + coral curtains, poster, plant, rug, wardrobe, dust motes",
  },
  nose2: {
    label: "3D nasal passage v2 (kit-051-3d-v2 — folded scroll turbinates, real passage shape, no smooth ellipsoids)",
    palette: "moist mucosa reds/pinks, glossy, warm pink light + cool entrance rim",
    props: "irregular folded passage, septum, scroll turbinates (inferior + middle, both sides), mucus gloss, airflow streaks, blood drain",
  },
};

// ---------- bathroom (video 049 v2) ----------
// Room: floor top at y = DECK (6), x -27..-16, z -4.5..4.5, ceiling y 12.6.
// Narrator SOL (-21.5, DECK, 0) stands mid-room; tub on the back-left wall,
// sink + mirror on the back-right, toilet on the right wall, window on the
// left wall (the warm key light comes through it), door on the front-right.
export const buildBathroom = (ctx) => {
  const { THREE, scene, world, add, box, tbox, texM, toon, P, DECK } = ctx;
  const tileWall = texM(P.tiles(20, [205, 18, 82], [32, 45, 78]), 1, 1);
  const tileFloor = texM(P.tiles(21, [32, 30, 76], [205, 25, 72]), 1, 1);
  const tileBlue = texM(P.tiles(22, [200, 30, 80], [32, 45, 78]), 1, 1);
  const plaster = texM(P.plaster(23, 42), 1, 1);
  const wood = toon({ color: '#7a5434' });
  const woodDark = toon({ color: '#5a3a24' });
  const porcelain = toon({ color: '#f4f6f2' });
  const porcelainBlue = toon({ color: '#dcebf2' });
  const chrome = toon({ color: '#c8ccd2' });
  const mirror = toon({ color: '#bcd9e8' });
  const warmGlow = new THREE.MeshBasicMaterial({ color: '#ffe9b0' });
  const towelA = toon({ color: '#c25a7a' });
  const towelB = toon({ color: '#3f6fb5' });
  const rugM = toon({ color: '#d9a441' });
  const leafM = toon({ color: '#4d7a32' });
  const potM = toon({ color: '#b0623a' });
  const bookCols = ['#c0392b', '#2f6a43', '#3f6fb5'];

  const X0 = -27, X1 = -16, Z0 = -4.5, Z1 = 4.5, TOP = DECK + 6.6;

  // floor + ceiling
  add(tbox(X1 - X0, 0.3, Z1 - Z0, 1.2), tileFloor, (X0 + X1) / 2, DECK - 0.15, 0, world, { cast: false });
  add(tbox(X1 - X0, 0.25, Z1 - Z0, 2), plaster, (X0 + X1) / 2, TOP + 0.12, 0, world, { cast: false });
  // walls: tiled wainscot (lower 2.2 m) + warm plaster above
  const wall = (w, h, d, x, y, z, mat) => add(tbox(w, h, d, 1.6), mat, x, y, z, world, { cast: false });
  // back wall (z = Z0), front wall (z = Z1), left (x = X0), right (x = X1)
  wall(X1 - X0, 2.2, 0.3, (X0 + X1) / 2, DECK + 1.1, Z0, tileWall);
  wall(X1 - X0, 4.4, 0.3, (X0 + X1) / 2, DECK + 4.4, Z0, plaster);
  wall(X1 - X0, 2.2, 0.3, (X0 + X1) / 2, DECK + 1.1, Z1, tileWall);
  wall(X1 - X0, 4.4, 0.3, (X0 + X1) / 2, DECK + 4.4, Z1, plaster);
  wall(0.3, 2.2, Z1 - Z0, X0, DECK + 1.1, 0, tileBlue);
  wall(0.3, 4.4, Z1 - Z0, X0, DECK + 4.4, 0, plaster);
  wall(0.3, 2.2, Z1 - Z0, X1, DECK + 1.1, 0, tileWall);
  wall(0.3, 4.4, Z1 - Z0, X1, DECK + 4.4, 0, plaster);
  // skirting
  for (const z of [Z0 + 0.18, Z1 - 0.18]) add(tbox(X1 - X0, 0.22, 0.1, 1), woodDark, (X0 + X1) / 2, DECK + 0.11, z, world, { cast: false });

  // window on the left wall (x = X0), warm bright pane + frame + sill
  const win = new THREE.Group(); win.position.set(X0 + 0.18, DECK + 3.4, 0); world.add(win);
  add(new THREE.PlaneGeometry(2.6, 2.4), warmGlow, 0, 0, 0, win, { cast: false }).rotation.y = Math.PI / 2;
  add(box(0.12, 2.6, 0.12), wood, 0, 1.25, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, -1.25, 0, win, { cast: false });
  add(box(0.12, 0.12, 2.8), wood, 0, 0, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, 0, 0, win, { cast: false }); // vertical centre bar
  add(box(0.3, 0.12, 3.0), wood, 0.05, -1.35, 0, win, { cast: false }); // sill
  // curtain rod + two curtain panels
  add(new THREE.CylinderGeometry(0.05, 0.05, 3.4, 8), chrome, 0.12, 1.55, 0, win, { cast: false }).rotation.x = Math.PI / 2;
  for (const s of [-1, 1]) {
    const cur = add(box(0.1, 2.9, 0.55), s < 0 ? towelA : towelB, 0.12, 0, s * 1.45, win, { cast: false });
    cur.rotation.x = s * 0.06;
  }

  // bathtub along the back-left wall
  const tub = new THREE.Group(); tub.position.set(-24.6, DECK, -3.55); world.add(tub);
  add(box(3.6, 0.75, 1.5), porcelain, 0, 0.38, 0, tub);
  add(box(3.3, 0.1, 1.2), porcelainBlue, 0, 0.72, 0, tub, { cast: false }); // water surface
  add(box(0.18, 0.9, 0.18), chrome, 1.55, 1.1, -0.55, tub); // faucet stem
  add(box(0.5, 0.12, 0.14), chrome, 1.35, 1.5, -0.55, tub); // spout
  for (const s of [-1, 1]) add(new THREE.CylinderGeometry(0.09, 0.09, 0.1, 10), chrome, 1.55 + s * 0.3, 0.8, -0.55, tub); // taps
  add(box(0.5, 0.06, 0.35), towelB, -1.2, 0.78, 0.3, tub, { cast: false }); // folded towel on the rim

  // sink + mirror on the back-right wall
  const sink = new THREE.Group(); sink.position.set(-18.2, DECK, -3.9); world.add(sink);
  add(new THREE.CylinderGeometry(0.16, 0.22, 0.85, 12), porcelain, 0, 0.42, 0, sink); // pedestal
  add(box(1.5, 0.22, 0.8), porcelain, 0, 0.95, 0, sink); // basin
  add(new THREE.CylinderGeometry(0.55, 0.45, 0.12, 16), porcelainBlue, 0, 1.05, 0, sink, { cast: false }); // basin bowl
  add(new THREE.CylinderGeometry(0.05, 0.05, 0.5, 8), chrome, 0, 1.3, -0.25, sink); // faucet
  add(box(0.3, 0.08, 0.08), chrome, 0, 1.52, -0.1, sink);
  add(new THREE.PlaneGeometry(1.5, 1.9), mirror, -18.2, DECK + 2.9, -4.28, world, { cast: false });
  add(box(1.7, 2.1, 0.08), wood, -18.2, DECK + 2.9, -4.33, world, { cast: false }); // mirror frame (behind the pane)
  // toothbrush cup + soap on the sink
  add(new THREE.CylinderGeometry(0.09, 0.07, 0.22, 10), towelA, -18.7, DECK + 1.18, -3.85, world);
  add(box(0.28, 0.08, 0.16), towelB, -17.6, DECK + 1.1, -3.85, world);

  // toilet on the right wall (faces -x, into the room)
  const wc = new THREE.Group(); wc.position.set(-17.0, DECK, 2.2); wc.rotation.y = -Math.PI / 2; world.add(wc);
  add(box(0.9, 0.9, 0.35), porcelain, 0, 0.85, -0.55, wc); // tank
  add(box(0.95, 0.08, 0.4), porcelain, 0, 1.32, -0.55, wc, { cast: false }); // tank lid
  add(new THREE.CylinderGeometry(0.32, 0.26, 0.45, 14), porcelain, 0, 0.22, 0, wc); // bowl base
  add(new THREE.CylinderGeometry(0.42, 0.36, 0.12, 14), porcelain, 0, 0.5, 0.05, wc); // seat
  add(new THREE.CylinderGeometry(0.3, 0.3, 0.06, 14), porcelainBlue, 0, 0.52, 0.05, wc, { cast: false }); // water
  add(box(0.12, 0.1, 0.3), chrome, 0.42, 1.05, -0.55, wc); // flush handle

  // towel rail + towels on the back wall between tub and sink
  add(new THREE.CylinderGeometry(0.04, 0.04, 1.6, 8), chrome, -21.2, DECK + 2.6, -4.28, world, { cast: false }).rotation.z = Math.PI / 2;
  add(box(0.55, 1.1, 0.06), towelA, -21.6, DECK + 2.05, -4.26, world);
  add(box(0.55, 0.95, 0.06), towelB, -20.85, DECK + 2.12, -4.26, world);

  // rug (mustard, matches the nerd's vest) + bath mat by the tub
  add(box(2.6, 0.04, 1.6), rugM, -21.5, DECK + 0.03, 1.9, world, { cast: false });
  add(box(1.6, 0.04, 0.9), towelB, -24.6, DECK + 0.03, -1.9, world, { cast: false });

  // shelf with books (the nerd's) on the front wall + plant by the door
  add(box(1.8, 0.08, 0.4), wood, -19.0, DECK + 2.4, 4.15, world);
  bookCols.forEach((col, i) => add(box(0.16, 0.55 - i * 0.05, 0.3), toon({ color: col }), -19.6 + i * 0.2, DECK + 2.72, 4.15, world));
  add(box(0.3, 0.4, 0.3), toon({ color: '#2f6a43' }), -18.3, DECK + 2.64, 4.15, world); // leaning book
  const plant = new THREE.Group(); plant.position.set(-16.9, DECK, -3.9); world.add(plant);
  add(new THREE.CylinderGeometry(0.28, 0.2, 0.45, 12), potM, 0, 0.22, 0, plant);
  for (let i = 0; i < 5; i++) {
    const s = add(new THREE.SphereGeometry(0.22, 8, 6), leafM, Math.sin(i * 2.4) * 0.16, 0.75 + (i % 2) * 0.18, Math.cos(i * 2.4) * 0.16, plant);
    s.scale.y = 1.5;
  }

  // door (front-right, on the right wall) with a round knob
  add(box(0.1, 3.4, 1.5), wood, -16.05, DECK + 1.7, 1.2, world, { cast: false });
  add(box(0.06, 1.2, 1.1), woodDark, -15.98, DECK + 2.4, 1.2, world, { cast: false });
  add(new THREE.SphereGeometry(0.07, 10, 8), chrome, -15.98, DECK + 1.65, 0.65, world);

  // ceiling light: warm fixture + a real point light so the room glows
  add(box(0.9, 0.08, 0.5), woodDark, -21.5, TOP - 0.05, 0, world, { cast: false });
  add(new THREE.PlaneGeometry(0.7, 0.35), warmGlow, -21.5, TOP - 0.1, 0, world, { cast: false }).rotation.x = Math.PI / 2;
  const lamp = new THREE.PointLight('#ffd9a0', 25, 25, 2);
  lamp.position.set(-21.5, DECK + 5.6, 0);
  scene.add(lamp);

  return { groundY: DECK };
};

export const buildWorld = (kind, ctx) => {
  if (kind === 'bathroom') return buildBathroom(ctx);
  if (kind === 'nightlane') return buildNightStreet(ctx);
  if (kind === 'bedroom') return buildBedroom(ctx);
  if (kind === 'bedroom3d') return buildBedroom3D(ctx);
  if (kind === 'bedroomPixar') return buildBedroomPixar(ctx);
  if (kind === 'bridge') return null; // built inline in main.js (legacy)
  throw new Error(`worlds: unknown world id "${kind}" — add it to WORLDS and buildWorld`);
};

// ---------- bedroom3d (kit-051-3d — 3D SEMI-REALISTIC test) ----------
// Same room + layout as the v2 bedroom (bed along the back wall, window
// on the left wall, nightstand + lamp, rug, wardrobe, shelf of books) but
// built for the semi-realistic look: MeshStandardMaterial, soft painted
// textures (no dark seams), a REAL bed with volume — a pillow with a
// dent the head sinks into, a blanket with folds draped over the body
// bump, curtains with folds. The nerd is a 3D figure (nerd3d.js), not a
// card; the world blanket bump matches his lying pose exactly.
export const buildBedroom3D = (ctx) => {
  const { THREE, scene, world, add, box, tbox, texM, toon, std, stdM, P, DECK } = ctx;
  const sstep = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  const wallM = stdM(P.softWall(40, 174, 55, 58), 2, 1);   // aqua-teal, soft
  const wallLowM = stdM(P.softWall(41, 174, 50, 56), 2, 1);
  const ceilM = std({ color: '#fdf6e3', roughness: 0.9 });
  const floorM = stdM(P.softWood(42, 30, 45, 54), 3, 3);    // honey wood, soft grain
  const wood = std({ color: '#9a6a3c', roughness: 0.7 });
  const woodDark = std({ color: '#7a5230', roughness: 0.7 });
  const sheetM = stdM(P.softSheet(43), 2, 2);
  const blanketM = stdM(P.softFabric(44, 8, 70, 55), 2, 2); // coral, woven
  const pillowM = stdM(P.softSheet(45), 1, 1);
  const lampShadeM = std({ color: '#ffd94d', roughness: 0.6 });
  const lampGlowM = new THREE.MeshBasicMaterial({ color: '#ffe9b0' });
  const daySkyM = new THREE.MeshBasicMaterial({ color: '#7ec8f0' });
  const sunM = new THREE.MeshBasicMaterial({ color: '#ffe066' });
  const rugM = stdM(P.softFabric(46, 48, 85, 62), 1, 1);    // sunny yellow rug
  const curtainM = stdM(P.softFabric(47, 12, 75, 58), 1, 1); // coral curtains
  const bookCols = ['#c0392b', '#2f6a43', '#3f6fb5'];

  const X0 = -27, X1 = -16, Z0 = -4.5, Z1 = 4.5, TOP = DECK + 6.6;

  // floor + ceiling
  add(tbox(X1 - X0, 0.3, Z1 - Z0, 1.2), floorM, (X0 + X1) / 2, DECK - 0.15, 0, world, { cast: false });
  add(tbox(X1 - X0, 0.25, Z1 - Z0, 2), ceilM, (X0 + X1) / 2, TOP + 0.12, 0, world, { cast: false });
  // walls: teal plaster + darker wainscot band
  const wall = (w, h, d, x, y, z, mat) => add(tbox(w, h, d, 1.6), mat, x, y, z, world, { cast: false });
  wall(X1 - X0, 6.6, 0.3, (X0 + X1) / 2, DECK + 3.3, Z0, wallM);
  wall(X1 - X0, 6.6, 0.3, (X0 + X1) / 2, DECK + 3.3, Z1, wallM);
  wall(0.3, 6.6, Z1 - Z0, X0, DECK + 3.3, 0, wallM);
  wall(0.3, 6.6, Z1 - Z0, X1, DECK + 3.3, 0, wallM);
  wall(X1 - X0, 1.1, 0.34, (X0 + X1) / 2, DECK + 0.55, Z0, wallLowM);
  wall(X1 - X0, 1.1, 0.34, (X0 + X1) / 2, DECK + 0.55, Z1, wallLowM);
  for (const z of [Z0 + 0.18, Z1 - 0.18]) add(tbox(X1 - X0, 0.22, 0.1, 1), woodDark, (X0 + X1) / 2, DECK + 0.11, z, world, { cast: false });

  // window on the left wall (x = X0): bright day sky + big sun + frame
  const win = new THREE.Group(); win.position.set(X0 + 0.18, DECK + 3.4, 0); world.add(win);
  add(new THREE.PlaneGeometry(2.6, 2.4), daySkyM, 0, 0, 0, win, { cast: false }).rotation.y = Math.PI / 2;
  add(new THREE.CircleGeometry(0.5, 24), sunM, 0.02, 0.55, 0, win, { cast: false }).rotation.y = Math.PI / 2;
  add(box(0.12, 2.6, 0.12), wood, 0, 1.25, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, -1.25, 0, win, { cast: false });
  add(box(0.12, 0.12, 2.8), wood, 0, 0, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, 0, 0, win, { cast: false });
  add(box(0.3, 0.12, 3.0), wood, 0.05, -1.35, 0, win, { cast: false });
  // curtain panels with real vertical folds (displaced planes)
  for (const s of [-1, 1]) {
    const cg = new THREE.PlaneGeometry(0.55, 2.9, 8, 1);
    const cp = cg.attributes.position;
    for (let i = 0; i < cp.count; i++) cp.setZ(i, 0.06 * Math.sin(cp.getY(i) * 9 + s));
    cg.computeVertexNormals();
    const cur = add(cg, curtainM, 0.14, 0, s * 1.45, win, { cast: false });
    cur.rotation.y = Math.PI / 2; cur.rotation.x = s * 0.04;
  }

  // bed along the back wall: frame + mattress + headboard + dented pillow + folded blanket
  const bed = new THREE.Group(); bed.position.set(-24.1, DECK, -3.2); world.add(bed);
  add(box(3.8, 0.35, 2.3), wood, 0, 0.2, 0, bed);
  // mattress: sheet texture on TOP only; plain cream sides (the blotch
  // texture stretched on the vertical faces read as grime)
  const sheetSideM = std({ color: '#f7f2e6', roughness: 0.9 });
  const mattressM = [sheetSideM, sheetSideM, sheetM, sheetSideM, sheetSideM, sheetSideM];
  add(box(3.6, 0.3, 2.1), mattressM, 0, 0.52, 0, bed, { cast: false }); // mattress, top at 0.67
  add(box(0.15, 1.3, 2.3), woodDark, -1.95, 0.95, 0, bed); // headboard
  // pillow: sphere squashed flat, with a dent where the head rests
  const pillowGeo = new THREE.SphereGeometry(0.55, 48, 32);
  {
    const pp = pillowGeo.attributes.position;
    for (let i = 0; i < pp.count; i++) {
      const x = pp.getX(i), y = pp.getY(i), z = pp.getZ(i);
      const dx = (x + 0.12) / 0.34, dz = z / 0.34, d2 = dx * dx + dz * dz;
      if (y > 0) pp.setY(i, y - 0.26 * Math.exp(-d2) * Math.max(0, y / 0.55));
    }
    pillowGeo.computeVertexNormals();
  }
  const pillow = add(pillowGeo, pillowM, -1.35, 0.62, 0, bed);
  pillow.scale.set(0.85, 0.32, 0.95);
  // blanket: displaced plane — body bump where the nerd lies (chest high,
  // legs taper), sine folds, draped over the foot end. Kept inside the
  // mattress edges so no wavy ribbon hangs down the side.
  const blGeo = new THREE.PlaneGeometry(3.0, 2.0, 48, 32);
  blGeo.rotateX(-Math.PI / 2);
  {
    const pp = blGeo.attributes.position;
    for (let i = 0; i < pp.count; i++) {
      const x = pp.getX(i), z = pp.getZ(i);
      const sx = sstep(-1.35, -1.05, x) * (1 - sstep(0.35, 0.65, x));
      const sz = Math.max(0, Math.cos((z / 0.95) * Math.PI / 2));
      const profile = 0.35 * (1 - 0.28 * sstep(-0.1, 0.35, x)); // chest 0.35, legs 0.25
      let y = profile * sx * sz;
      y += 0.06 * sstep(-1.35, -1.1, x) * (1 - sstep(-0.9, -0.6, x)) * sz; // shoulder step: blanket pulled up to the neck
      y += (0.022 + 0.02 * sx) * Math.sin(x * 13 + z * 2.5);
      y += 0.012 * Math.sin(x * 27 + 1.7);
      y -= 0.30 * sstep(1.15, 1.5, x);            // drape over the foot end
      y -= 0.06 * sstep(0.9, 1.0, Math.abs(z));   // slight tuck at the sides
      pp.setY(i, y);
    }
    blGeo.computeVertexNormals();
  }
  const blanket = add(blGeo, blanketM, 0.3, 0.70, 0, bed, { cast: false });
  blanket.material.side = THREE.DoubleSide;
  for (const [sx, sz] of [[-1, -1], [-1, 1], [1, -1], [1, 1]])
    add(box(0.14, 0.4, 0.14), woodDark, sx * 1.75, 0.2, sz * 1.0, bed);

  // nightstand + bedside lamp (back-right wall) + warm point light
  const ns = new THREE.Group(); ns.position.set(-19.3, DECK, -4.0); world.add(ns);
  add(box(0.9, 0.85, 0.6), wood, 0, 0.42, 0, ns);
  add(box(0.8, 0.08, 0.5), woodDark, 0, 0.88, 0, ns, { cast: false });
  add(new THREE.CylinderGeometry(0.09, 0.12, 0.3, 10), woodDark, 0, 1.0, 0, ns);
  add(new THREE.CylinderGeometry(0.22, 0.32, 0.4, 12), lampShadeM, 0, 1.3, 0, ns);
  add(new THREE.SphereGeometry(0.12, 10, 8), lampGlowM, 0, 1.28, 0, ns);
  bookCols.forEach((col, i) => add(box(0.3, 0.07, 0.22), std({ color: col, roughness: 0.7 }), -0.25, 0.95 + i * 0.08, 0.12, ns));
  const lamp = new THREE.PointLight('#ffe9a8', 14, 16, 2);
  lamp.position.set(-19.3, DECK + 1.5, -3.9);
  scene.add(lamp);

  // rug (sunny yellow) mid-room + slippers by the bed
  const rugGeo = new THREE.CircleGeometry(1.1, 32);
  const rug = add(rugGeo, rugM, -21.8, DECK + 0.03, 0.4, world, { cast: false });
  rug.rotation.x = -Math.PI / 2;
  add(box(0.5, 0.06, 0.22), std({ color: '#ff5a8a', roughness: 0.8 }), -22.2, DECK + 0.05, -1.6, world, { cast: false });
  add(box(0.5, 0.06, 0.22), std({ color: '#ff5a8a', roughness: 0.8 }), -22.2, DECK + 0.05, -1.2, world, { cast: false });

  // shelf with books on the front wall + mint wardrobe on the right wall
  add(box(1.8, 0.08, 0.4), wood, -19.0, DECK + 2.4, 4.15, world);
  bookCols.forEach((col, i) => add(box(0.16, 0.55 - i * 0.05, 0.3), std({ color: col, roughness: 0.7 }), -19.6 + i * 0.2, DECK + 2.72, 4.15, world));
  add(box(0.8, 3.4, 2.0), std({ color: '#7ed491', roughness: 0.8 }), -16.4, DECK + 1.7, 2.0, world, { cast: false });
  add(box(0.06, 3.0, 0.08), wood, -16.0, DECK + 1.7, 2.0, world, { cast: false });
  add(new THREE.SphereGeometry(0.06, 10, 8), std({ color: '#c8ccd2', roughness: 0.35, metalness: 0.6 }), -15.98, DECK + 1.6, 1.7, world);

  // 3D nose interior experiment (Zack-style mechanism close-up) — CUT
  // after two smoke rounds (head-on + low 3/4): two smooth ellipsoids in
  // a cylinder read as giant red fingers/sausages, not anatomy, and the
  // passage reads as a plastic tunnel. The builder (buildNose3D below)
  // is kept for future work; shots 2 + 4 use the graphic nose boards,
  // which read clean and professional (verified f=400). The Zack
  // direction is carried by the cinematic light + hook close-up + real
  // 3D character and set instead.
  // buildNose3D(ctx);

  return { groundY: DECK };
};

// ---------- 3D nose interior (kit-051-3d — Zack D. Films reference) ----------
// Hyper-realistic mechanism close-up: a moist nasal passage with two
// spongy turbinates that SWELL across shot 4 (lie flat) while airflow
// particles slow and shrink — the "why" made visible in 3D, not a flat
// diagram board. Shot 2 holds them slim with free flow. The camera
// pushes in from the nostril entrance (story.js CAMS).
// Frame ranges are the shot boundaries from story.js SHOTS.
const NOSE_Y = 60;
export const buildNose3D = (ctx) => {
  const { THREE, world, add, std, stdM, P } = ctx;
  const nose = new THREE.Group(); nose.position.set(0, NOSE_Y, 0); world.add(nose);
  const noCast = { cast: false };
  // passage wall: open cylinder along z, seen from INSIDE (BackSide)
  const tubeM = stdM(P.softTissue(50, 6, 62, 42), 2, 2);
  tubeM.side = THREE.BackSide; tubeM.roughness = 0.55; tubeM.envMapIntensity = 0.45;
  const tubeGeo = new THREE.CylinderGeometry(1.15, 1.15, 9, 28, 1, true);
  tubeGeo.rotateX(Math.PI / 2);
  add(tubeGeo, tubeM, 0, 0, 0, nose, noCast);
  // far end capped with tissue (an open tube reads as a black void)
  const capM = stdM(P.softTissue(53, 4, 58, 30), 1, 1); capM.roughness = 0.5;
  const cap = add(new THREE.CircleGeometry(1.15, 28), capM, 0, 0, 4.5, nose, noCast);
  cap.rotation.y = Math.PI;
  // nostril rim at the entrance
  const rimM = stdM(P.softTissue(51, 4, 58, 34), 1, 1); rimM.roughness = 0.4;
  add(new THREE.TorusGeometry(1.15, 0.22, 12, 28), rimM, 0, 0, -4.5, nose, noCast);
  // turbinates: bumpy sponges hanging from the ceiling of the passage.
  // The geometry is translated so its TOP sits at y=0 — the mesh is
  // scaled from the ceiling attachment, so it grows DOWNWARD like real
  // engorgement and never floats detached from the wall.
  const turbGeo = new THREE.SphereGeometry(1, 20, 14);
  {
    const pp = turbGeo.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < pp.count; i++) {
      v.set(pp.getX(i), pp.getY(i), pp.getZ(i));
      const b = 0.03 * Math.sin(v.x * 12 + v.y * 9) * Math.sin(v.z * 10 + v.y * 7);
      v.normalize().multiplyScalar(1 + b); pp.setXYZ(i, v.x, v.y, v.z);
    }
    turbGeo.computeVertexNormals();
    turbGeo.translate(0, -1, 0); // top of the sponge at y=0 (the ceiling)
  }
  const turbM = stdM(P.softTissue(52, 10, 68, 52), 1, 1); turbM.roughness = 0.45;
  const mkTurb = (sx) => {
    const g = new THREE.Group(); g.position.set(sx * 0.42, 1.15, 0.5); nose.add(g);
    const m = add(turbGeo, turbM, 0, 0, 0, g, noCast);
    m.scale.set(0.38, 0.34, 1.8);
    return g;
  };
  const turbL = mkTurb(-1), turbR = mkTurb(1);
  // glossy mucus blobs on the passage wall
  const mucM = std({ color: '#b03a3a', roughness: 0.12, envMapIntensity: 1.6 });
  const mucSpots = [[0.9, 0.5, -2.0, 0.10], [-0.95, -0.3, -0.5, 0.13], [0.7, -0.8, 1.5, 0.09], [-0.6, 0.85, 2.8, 0.11]];
  for (const [x, y, z, r] of mucSpots) add(new THREE.SphereGeometry(r, 10, 8), mucM, x, y, z, nose, noCast);
  // airflow particles: small streaks streaming down the passage
  const airM = std({ color: '#cfe8ff', roughness: 0.2, envMapIntensity: 1.6 });
  const parts = [];
  for (let i = 0; i < 16; i++) parts.push(add(new THREE.SphereGeometry(0.04, 12, 8), airM, 0, 0, 0, nose, noCast));
  // warm pink point lights inside the passage (distance-limited: they
  // never reach the bedroom 54 m below)
  const pl1 = new THREE.PointLight('#ff9a8a', 12, 12, 2); pl1.position.set(0, 0.4, -2.5); nose.add(pl1);
  const pl2 = new THREE.PointLight('#ff7a6a', 8, 10, 2); pl2.position.set(0, 0.2, 2.5); nose.add(pl2);
  const pl3 = new THREE.PointLight('#ff8a7a', 5, 8, 2); pl3.position.set(0, 0.3, 3.8); nose.add(pl3);
  // per-frame updater (called from main.js renderFrame): swell + airflow
  world.userData.updateNose = (f) => {
    const inTurb = f >= 216 && f <= 456, inLie = f >= 697 && f <= 940;
    let fill = 0.15, flow = 1;
    if (inLie) { const p = (f - 697) / (940 - 697); fill = 0.15 + 0.85 * p; flow = 1 - 0.8 * p; }
    const s = (0.55 + 0.45 * fill) * (1 + 0.01 * Math.sin(f * 0.1));
    turbL.scale.setScalar(s); turbR.scale.setScalar(s);
    for (let i = 0; i < parts.length; i++) {
      const pt = parts[i];
      const z = ((f * 0.10 * flow + i * 0.56) % 9) - 4.5;
      const x = 0.25 * Math.sin(i * 2.3 + f * 0.08) * (0.5 + 0.5 * flow);
      const y = 0.12 * Math.sin(i * 1.7 + f * 0.05);
      pt.position.set(x, y, z);
      const ps = 0.4 + 0.6 * flow;
      pt.scale.set(ps, ps, ps * 2.2); // streaked along the flow
      pt.visible = inTurb || inLie;
    }
  };
};

// ---------- bedroom (kit-051v2 — "Why Does Your Nose Get Stuffy When You Lie Down?") ----------
// EXPLAINER version (Shanty 27 Nov 18:45 WIB): BOLD colors, BRIGHT light —
// no more dark indigo night. Aqua-teal walls, coral blanket, sunny yellow
// rug, daylight + big sun through the window, like Claude's bright flat 2D.
// Room: floor top at y = DECK (6), x -27..-16, z -4.5..4.5, ceiling y 12.6.
// Bed along the back wall (headboard x -26, pillow ~-25.4, z -3.2).
// Nerd SOL (-23.0, DECK, 0.5) stands mid-room in front of the bed.
// Daylight comes through the window on the left wall (x = X0).
export const buildBedroom = (ctx) => {
  const { THREE, scene, world, add, box, tbox, texM, toon, P, DECK } = ctx;
  const wallM = toon({ color: '#2fb3a8' });       // bold aqua-teal walls
  const wallLow = toon({ color: '#25a094' });
  const ceilM = toon({ color: '#fdf6e3' });       // warm white ceiling
  const floorM = toon({ color: '#c98f4e' });      // light honey wood floor
  const wood = toon({ color: '#9a6a3c' });
  const woodDark = toon({ color: '#7a5230' });
  const sheetM = toon({ color: '#fffdf5' });
  const blanketM = toon({ color: '#e8483f' });    // BOLD coral blanket
  const pillowM = toon({ color: '#ffffff' });
  const lampShadeM = toon({ color: '#ffd94d' });   // sunny yellow shade
  const lampGlowM = new THREE.MeshBasicMaterial({ color: '#ffe9b0' });
  const daySkyM = new THREE.MeshBasicMaterial({ color: '#7ec8f0' }); // bright day sky
  const sunM = new THREE.MeshBasicMaterial({ color: '#ffe066' });    // big sun disc
  const rugM = toon({ color: '#ffc93c' });        // bold yellow rug
  const bookCols = ['#c0392b', '#2f6a43', '#3f6fb5'];

  const X0 = -27, X1 = -16, Z0 = -4.5, Z1 = 4.5, TOP = DECK + 6.6;

  // floor + ceiling
  add(tbox(X1 - X0, 0.3, Z1 - Z0, 1.2), floorM, (X0 + X1) / 2, DECK - 0.15, 0, world, { cast: false });
  add(tbox(X1 - X0, 0.25, Z1 - Z0, 2), ceilM, (X0 + X1) / 2, TOP + 0.12, 0, world, { cast: false });
  // walls: bold teal plaster + darker wainscot band
  const wall = (w, h, d, x, y, z, mat) => add(tbox(w, h, d, 1.6), mat, x, y, z, world, { cast: false });
  wall(X1 - X0, 6.6, 0.3, (X0 + X1) / 2, DECK + 3.3, Z0, wallM);
  wall(X1 - X0, 6.6, 0.3, (X0 + X1) / 2, DECK + 3.3, Z1, wallM);
  wall(0.3, 6.6, Z1 - Z0, X0, DECK + 3.3, 0, wallM);
  wall(0.3, 6.6, Z1 - Z0, X1, DECK + 3.3, 0, wallM);
  // skirting
  for (const z of [Z0 + 0.18, Z1 - 0.18]) add(tbox(X1 - X0, 0.22, 0.1, 1), woodDark, (X0 + X1) / 2, DECK + 0.11, z, world, { cast: false });

  // window on the left wall (x = X0): bright day sky + big sun + frame
  const win = new THREE.Group(); win.position.set(X0 + 0.18, DECK + 3.4, 0); world.add(win);
  add(new THREE.PlaneGeometry(2.6, 2.4), daySkyM, 0, 0, 0, win, { cast: false }).rotation.y = Math.PI / 2;
  add(new THREE.CircleGeometry(0.5, 24), sunM, 0.02, 0.55, 0, win, { cast: false }).rotation.y = Math.PI / 2;
  add(box(0.12, 2.6, 0.12), wood, 0, 1.25, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, -1.25, 0, win, { cast: false });
  add(box(0.12, 0.12, 2.8), wood, 0, 0, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, 0, 0, win, { cast: false }); // vertical centre bar
  add(box(0.3, 0.12, 3.0), wood, 0.05, -1.35, 0, win, { cast: false }); // sill
  // curtain panels (bold coral, pulled to the sides)
  for (const s of [-1, 1]) {
    const cur = add(box(0.1, 2.9, 0.55), toon({ color: '#ff7a59' }), 0.12, 0, s * 1.45, win, { cast: false });
    cur.rotation.x = s * 0.06;
  }

  // bed along the back wall: frame + mattress + headboard + pillow + blanket
  const bed = new THREE.Group(); bed.position.set(-24.1, DECK, -3.2); world.add(bed);
  add(box(3.8, 0.35, 2.3), wood, 0, 0.2, 0, bed);
  add(box(3.6, 0.3, 2.1), sheetM, 0, 0.52, 0, bed, { cast: false }); // mattress
  add(box(0.15, 1.3, 2.3), woodDark, -1.95, 0.95, 0, bed); // headboard
  add(box(0.9, 0.18, 1.0), pillowM, -1.35, 0.75, 0, bed); // pillow (head end)
  add(box(2.2, 0.12, 2.15), blanketM, 0.7, 0.7, 0, bed, { cast: false }); // dusty rose blanket
  for (const [sx, sz] of [[-1, -1], [-1, 1], [1, -1], [1, 1]])
    add(box(0.14, 0.4, 0.14), woodDark, sx * 1.75, 0.2, sz * 1.0, bed);

  // nightstand + bedside lamp (back-right wall)
  const ns = new THREE.Group(); ns.position.set(-19.3, DECK, -4.0); world.add(ns);
  add(box(0.9, 0.85, 0.6), wood, 0, 0.42, 0, ns);
  add(box(0.8, 0.08, 0.5), woodDark, 0, 0.88, 0, ns, { cast: false }); // top slab
  add(new THREE.CylinderGeometry(0.09, 0.12, 0.3, 10), woodDark, 0, 1.0, 0, ns); // lamp base
  add(new THREE.CylinderGeometry(0.22, 0.32, 0.4, 12), lampShadeM, 0, 1.3, 0, ns); // shade
  add(new THREE.SphereGeometry(0.12, 10, 8), lampGlowM, 0, 1.28, 0, ns); // bulb glow
  // the nerd's book stack on the nightstand (he reads before bed)
  bookCols.forEach((col, i) => add(box(0.3, 0.07, 0.22), toon({ color: col }), -0.25, 0.95 + i * 0.08, 0.12, ns));
  const lamp = new THREE.PointLight('#ffe9a8', 12, 16, 2);
  lamp.position.set(-19.3, DECK + 1.5, -3.9);
  scene.add(lamp);

  // rug (bold yellow) mid-room + slippers by the bed
  add(box(2.2, 0.04, 1.4), rugM, -21.8, DECK + 0.03, 0.4, world, { cast: false });
  add(box(0.5, 0.06, 0.22), toon({ color: '#ff5a8a' }), -22.2, DECK + 0.05, -1.6, world, { cast: false });
  add(box(0.5, 0.06, 0.22), toon({ color: '#ff5a8a' }), -22.2, DECK + 0.05, -1.2, world, { cast: false });

  // shelf with books on the front wall + mint wardrobe on the right wall
  add(box(1.8, 0.08, 0.4), wood, -19.0, DECK + 2.4, 4.15, world);
  bookCols.forEach((col, i) => add(box(0.16, 0.55 - i * 0.05, 0.3), toon({ color: col }), -19.6 + i * 0.2, DECK + 2.72, 4.15, world));
  add(box(0.8, 3.4, 2.0), toon({ color: '#7ed491' }), -16.4, DECK + 1.7, 2.0, world, { cast: false }); // mint wardrobe
  add(box(0.06, 3.0, 0.08), wood, -16.0, DECK + 1.7, 2.0, world, { cast: false }); // wardrobe door seam
  add(new THREE.SphereGeometry(0.06, 10, 8), toon({ color: '#c8ccd2' }), -15.98, DECK + 1.6, 1.7, world); // knob

  // moonlight shaft: removed — the translucent quad read as a giant grey
  // slab across the frame in smoke renders. The window + moon disc carry
  // the moonlight on their own.

  return { groundY: DECK };
};

// ---------- night lane (eerie test — "The Window That Watched Back") ----------
// Outdoor night street. Floor top at y = DECK (6), x -30..-13, z -6..+6.
// Narrator walks +x along the street (z ~ 0). House facades stand on the
// back line (z = -5.5): main house x -20.8..-16.2 with the door at -18.5 and
// two upper windows at -19.7 / -17.3 (centred y = DECK+4.2). The windows
// themselves are dark meshes here; the LIT window is a card from story.js
// (actorsAt) so it can switch on/off per shot. Same for the door glow.
// Streetlamps at (-26.5, 2.6) and (-20.3, 2.6); lamp2 is the flickering one
// (its glow is an FX card, the mesh head stays dark). Bare tree at (-28.2,
// -3.8). End caps at both street ends so no void shows through the fog.
export const buildNightStreet = (ctx) => {
  const { THREE, scene, world, add, box, tbox, texM, toon, P, DECK } = ctx;
  const cobble = texM(P.stone(31, 222, 10, 26), 1, 1);
  const facadeA = toon({ color: '#2b3345' });
  const facadeB = toon({ color: '#242b3a' });
  const facadeC = toon({ color: '#1e2534' });
  const roofM = toon({ color: '#151a25' });
  const doorWood = toon({ color: '#3a2a1c' });
  const doorDark = toon({ color: '#241a12' });
  const winDark = toon({ color: '#0a0d15' });
  const iron = toon({ color: '#3c3a38' });
  const lampGlowM = new THREE.MeshBasicMaterial({ color: '#ffd9a0' });
  const trunkM = toon({ color: '#14100c' });
  const fenceM = toon({ color: '#241c14' });
  const barrelM = toon({ color: '#4a3620' });

  // street floor (cobbles) + a darker centre strip where the nerd walks
  add(tbox(17, 0.3, 12, 2), cobble, -21.5, DECK - 0.15, 0, world, { cast: false });
  add(box(17, 0.04, 1.4), toon({ color: '#232936' }), -21.5, DECK + 0.02, 0, world, { cast: false });

  // house facades on the back line (front face at z = -5.5)
  const facade = (w, h, x, y, mat) => add(tbox(w, h, 0.3, 2), mat, x, y, -5.65, world, { cast: false });
  facade(4.6, 6.4, -18.5, DECK + 3.2, facadeA); // main house
  facade(4.0, 4.2, -24.5, DECK + 2.1, facadeB); // left neighbour
  facade(2.6, 5.0, -14.4, DECK + 2.5, facadeC); // right neighbour (partial)
  // pitched roofs (4-sided cones, rotated 45 deg). Footprint exactly w x d:
  // cone base is a square of side r*sqrt(2); scale x/z to hit w and d.
  const roof = (x, y, w, d) => {
    const r = Math.max(w, d) / 2 + 0.3;
    const m = add(new THREE.ConeGeometry(r, 1.4, 4), roofM, x, y, -5.65, world);
    m.rotation.y = Math.PI / 4; m.scale.set(w / (r * 1.414), 1, d / (r * 1.414));
  };
  roof(-18.5, DECK + 7.1, 4.6, 2.2);
  roof(-24.5, DECK + 4.9, 4.0, 2.2);
  roof(-14.4, DECK + 5.7, 2.6, 2.2);
  // door (main house) + step + frame
  add(box(1.1, 2.6, 0.12), doorWood, -18.5, DECK + 1.3, -5.48, world, { cast: false });
  add(box(1.3, 0.12, 0.16), doorDark, -18.5, DECK + 2.66, -5.46, world, { cast: false });
  add(box(1.6, 0.18, 0.8), toon({ color: '#2e2a24' }), -18.5, DECK + 0.09, -5.0, world, { cast: false });
  add(new THREE.SphereGeometry(0.06, 10, 8), iron, -18.05, DECK + 1.35, -5.4, world);
  // dark windows (meshes). NOTE: the two UPPER windows of the main house
  // are NOT meshes — the lit-window CARDS from story.js are the windows
  // there (a mesh behind a billboard card occludes it at oblique angles).
  const win = (x, y, w = 1.1, h = 1.5) => {
    add(box(w, h, 0.08), winDark, x, y, -5.48, world, { cast: false });
    add(box(0.07, h, 0.1), iron, x, y, -5.44, world, { cast: false });
    add(box(w, 0.07, 0.1), iron, x, y, -5.44, world, { cast: false });
  };
  win(-17.0, DECK + 1.6, 0.9, 1.2); // ground dark window
  win(-25.6, DECK + 2.6, 0.9, 1.2); win(-23.4, DECK + 2.6, 0.9, 1.2); // left house
  win(-14.4, DECK + 3.2, 0.9, 1.2); // right house
  // door on the left house (dark, never opens)
  add(box(0.95, 2.2, 0.1), doorDark, -24.5, DECK + 1.1, -5.48, world, { cast: false });

  // streetlamps: post + arm + head; lamp2 is the flickering one
  const lamp = (x, z) => {
    add(new THREE.CylinderGeometry(0.09, 0.13, 3.4, 10), iron, x, DECK + 1.7, z, world);
    add(box(0.09, 0.09, 1.0), iron, x, DECK + 3.35, z - 0.45, world);
    add(box(0.34, 0.22, 0.34), iron, x, DECK + 3.28, z - 0.9, world);
    add(new THREE.SphereGeometry(0.17, 12, 10), lampGlowM, x, DECK + 3.1, z - 0.9, world);
  };
  lamp(-26.5, 2.6); lamp(-20.3, 2.6);
  const lamp1 = new THREE.PointLight('#ffc890', 8, 14, 2);
  lamp1.position.set(-26.5, DECK + 3.1, 1.7); scene.add(lamp1);
  const lamp2 = new THREE.PointLight('#ffc890', 20, 20, 2);
  lamp2.position.set(-20.3, DECK + 3.1, 1.7); scene.add(lamp2);

  // bare tree (silhouette): trunk + 3 modest branches, Y-shaped
  const tree = new THREE.Group(); tree.position.set(-28.2, DECK, -3.8); world.add(tree);
  add(new THREE.CylinderGeometry(0.13, 0.2, 3.6, 8), trunkM, 0, 1.8, 0, tree);
  const branch = (ry, rz, len, y0) => {
    const b = add(box(0.05, len, 0.05), trunkM, 0, y0 + len * 0.42, 0, tree);
    b.rotation.set(0, ry, rz); b.position.x = Math.sin(rz) * len * 0.42;
  };
  branch(0.3, 0.45, 1.5, 3.4);
  branch(-0.5, -0.5, 1.3, 3.5);
  branch(1.1, 0.35, 1.1, 3.6);
  add(new THREE.CylinderGeometry(0.42, 0.38, 0.9, 14), barrelM, -25.5, DECK + 0.45, -4.2, world);
  add(box(0.7, 0.7, 0.7), fenceM, -24.7, DECK + 0.35, -4.4, world);

  // low fence along the front (z = +5.5) — foreground depth for wide shots
  for (let x = -29; x <= -14; x += 1.25) add(box(0.09, 1.1, 0.09), fenceM, x, DECK + 0.55, 5.5, world, { cast: false });
  add(box(15.5, 0.09, 0.09), fenceM, -21.5, DECK + 0.95, 5.5, world, { cast: false });
  add(box(15.5, 0.09, 0.09), fenceM, -21.5, DECK + 0.5, 5.5, world, { cast: false });

  // end caps so no void shows through the fog at either street end
  add(box(1.5, 9, 12), toon({ color: '#141a26' }), -30.8, DECK + 4.5, 0, world, { cast: false });
  add(box(1.5, 9, 12), toon({ color: '#141a26' }), -12.2, DECK + 4.5, 0, world, { cast: false });

  return { groundY: DECK };
};

// ---------- bedroomPixar (kit-051-3d-v9 — FULL PIVOT, 3D PIXAR) ----------
// Warm BRIGHT Pixar bedroom. Same room + layout as the v6 cinematic-night bedroom (bed along
// the back wall, window on the left wall, nightstand + lamp, rug, wardrobe,
// shelf of books) but re-lit and re-dressed: warm cream walls, honey wood,
// rich red blanket, sunny yellow rug, bright DAY sky through the window —
// soft rounded forms (rbox helper below), saturated harmonious palette,
// no moody night anywhere. The nerd (nerd2.js) lies in this bed; the
// blanket bump matches his slimmer torso. No photo plates, no image
// backgrounds — every texture is a painted canvas or a flat colour.
export const buildBedroomPixar = (ctx) => {
  const { THREE, scene, world, add, box, tbox, std, stdM, P, DECK } = ctx;
  const sstep = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  // v9 Pixar palette: warm cream walls, honey wood, rich red blanket.
  const wallM = stdM(P.softWall(60, 36, 42, 80), 2, 1);   // warm cream plaster
  const wallLowM = stdM(P.softWall(61, 34, 38, 72), 2, 1);
  const ceilM = std({ color: '#fff8e8', roughness: 0.95 });
  const floorM = stdM(P.softWood(62, 28, 32, 64), 3, 3);   // honey wood, soft grain — v9 r2: sat 55->32, lig 58->64, r1's stripes screamed orange under the bright light
  const wood = std({ color: '#8a5a30', roughness: 0.7 });
  const woodDark = std({ color: '#6a4020', roughness: 0.7 });
  const sheetM = stdM(P.softSheet(63), 2, 2);
  const blanketM = stdM(P.blanketFolds(64, 4, 85, 48), 1, 1); // r7: PAINTED fold shading, repeat 1,1 — bands aligned to the fold geometry phases in the displaced plane below (see paint.js blanketFolds). Old softFabric(64,4,85,48) 2,2 varied only ±2 lightness and tiled off the folds, so the surface read flat red.
  const pillowM = stdM(P.softSheet(65), 1, 1);
  const lampShadeM = std({ color: '#ffd94d', roughness: 0.6 });
  const lampGlowM = new THREE.MeshBasicMaterial({ color: '#ffd94d' }); // v9 r2: saturated yellow — r1's #ffe9b0 bulb blew out to a pure-white blob on the wall
  const curtainM = stdM(P.softFabric(66, 16, 80, 62), 1, 1); // bright coral curtains
  const rugM = stdM(P.softFabric(67, 45, 85, 60), 1, 1);      // sunny yellow rug
  const bookCols = ['#c0392b', '#2f6a43', '#3f6fb5'];
  // v9: soft rounded boxes for the flat-colour furniture — Pixar forms
  // are toy-like, never sharp slabs. Rounded-rect shape + extrude with
  // a small bevel; centred on the origin like box().
  const rbox = (w, h, d, r = 0.06) => {
    const s = new THREE.Shape();
    const x = -w / 2, y = -h / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
    s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
    s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    const g = new THREE.ExtrudeGeometry(s, { depth: d - 2 * r, bevelEnabled: true, bevelThickness: r, bevelSize: r, bevelSegments: 2, curveSegments: 6 });
    g.translate(0, 0, -d / 2 + r); g.center();
    return g;
  };

  const X0 = -27, X1 = -16, Z0 = -4.5, Z1 = 4.5, TOP = DECK + 6.6;

  // floor + ceiling
  add(tbox(X1 - X0, 0.3, Z1 - Z0, 1.2), floorM, (X0 + X1) / 2, DECK - 0.15, 0, world, { cast: false });
  add(tbox(X1 - X0, 0.25, Z1 - Z0, 2), ceilM, (X0 + X1) / 2, TOP + 0.12, 0, world, { cast: false });
  // walls: muted plaster + dark wood wainscot band
  const wall = (w, h, d, x, y, z, mat) => add(tbox(w, h, d, 1.6), mat, x, y, z, world, { cast: false });
  wall(X1 - X0, 6.6, 0.3, (X0 + X1) / 2, DECK + 3.3, Z0, wallM);
  wall(X1 - X0, 6.6, 0.3, (X0 + X1) / 2, DECK + 3.3, Z1, wallM);
  wall(0.3, 6.6, Z1 - Z0, X0, DECK + 3.3, 0, wallM);
  wall(0.3, 6.6, Z1 - Z0, X1, DECK + 3.3, 0, wallM);
  wall(X1 - X0, 1.1, 0.34, (X0 + X1) / 2, DECK + 0.55, Z0, wallLowM);
  wall(X1 - X0, 1.1, 0.34, (X0 + X1) / 2, DECK + 0.55, Z1, wallLowM);
  for (const z of [Z0 + 0.18, Z1 - 0.18]) add(tbox(X1 - X0, 0.22, 0.1, 1), woodDark, (X0 + X1) / 2, DECK + 0.11, z, world, { cast: false });

  // window on the left wall (x = X0): WARM NIGHT sky canvas (r4 — the
  // VO is about lying down to sleep AT NIGHT; the day sky was a story
  // break). Deep blue + stars + a big soft moon with a warm glow.
  // The room stays BRIGHT and warm via the lamps + high hemi — Pixar
  // night, not dark cinematic.
  const nightSky = (() => {
    const c = document.createElement('canvas'); c.width = 256; c.height = 256;
    const g = c.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, 256);
    gr.addColorStop(0, '#0a1230'); gr.addColorStop(0.55, '#1d3a6e'); gr.addColorStop(1, '#2c4f86');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    // stars
    const sr = P.rng(77);
    for (let i = 0; i < 90; i++) {
      const x = sr() * 256, y = sr() * 200, r = 0.6 + sr() * 1.1;
      g.fillStyle = `rgba(255,255,255,${0.35 + sr() * 0.6})`;
      g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
    }
    // big soft moon, top-right, with a warm halo
    const mg = g.createRadialGradient(190, 70, 4, 190, 70, 52);
    mg.addColorStop(0, '#fffbe8'); mg.addColorStop(0.4, '#fdf6d8'); mg.addColorStop(0.62, 'rgba(253,246,216,0.28)'); mg.addColorStop(1, 'rgba(253,246,216,0)');
    g.fillStyle = mg; g.beginPath(); g.arc(190, 70, 52, 0, 7); g.fill();
    g.fillStyle = '#fdf6d8'; g.beginPath(); g.arc(190, 70, 22, 0, 7); g.fill();
    g.fillStyle = '#e8ddb8';
    g.beginPath(); g.arc(183, 64, 4, 0, 7); g.fill();
    g.beginPath(); g.arc(196, 76, 3, 0, 7); g.fill();
    g.beginPath(); g.arc(192, 60, 2.5, 0, 7); g.fill();
    // a couple of soft clouds catching the moonlight
    g.fillStyle = 'rgba(180,200,235,0.35)';
    const cloud = (x, y, s) => { g.beginPath(); g.arc(x, y, 14 * s, 0, 7); g.arc(x + 16 * s, y + 3 * s, 11 * s, 0, 7); g.arc(x - 16 * s, y + 4 * s, 10 * s, 0, 7); g.fill(); };
    cloud(60, 190, 1); cloud(150, 215, 0.8);
    return c;
  })();
  const daySkyM = new THREE.MeshBasicMaterial({ map: P.tex(nightSky, 1, 1) });
  const win = new THREE.Group(); win.position.set(X0 + 0.18, DECK + 3.4, 0); world.add(win);
  add(new THREE.PlaneGeometry(2.6, 2.4), daySkyM, 0, 0, 0, win, { cast: false }).rotation.y = Math.PI / 2;
  add(box(0.12, 2.6, 0.12), wood, 0, 1.25, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, -1.25, 0, win, { cast: false });
  add(box(0.12, 0.12, 2.8), wood, 0, 0, 0, win, { cast: false });
  add(box(0.12, 2.6, 0.12), wood, 0, 0, 0, win, { cast: false });
  add(box(0.3, 0.12, 3.0), wood, 0.05, -1.35, 0, win, { cast: false });
  // heavy slate curtains with real vertical folds (displaced planes)
  for (const s of [-1, 1]) {
    const cg = new THREE.PlaneGeometry(0.6, 3.0, 8, 1);
    const cp = cg.attributes.position;
    for (let i = 0; i < cp.count; i++) cp.setZ(i, 0.07 * Math.sin(cp.getY(i) * 8 + s));
    cg.computeVertexNormals();
    const cur = add(cg, curtainM, 0.16, 0, s * 1.5, win, { cast: false });
    cur.rotation.y = Math.PI / 2; cur.rotation.x = s * 0.03;
  }
  // v9: no moonlight shaft — the night shaft is gone with the night.
  // Daylight does the work via the bright scene lights + sun spill below.

  // bed along the back wall: dark frame + mattress + headboard + dented pillow + folded blanket
  const bed = new THREE.Group(); bed.position.set(-24.1, DECK, -3.2); world.add(bed);
  add(rbox(3.8, 0.35, 2.3, 0.08), wood, 0, 0.2, 0, bed);
  const sheetSideM = std({ color: '#f7f2e6', roughness: 0.9 }); // bright cream — v9's room is bright, no glare problem
  const mattressM = [sheetSideM, sheetSideM, sheetM, sheetSideM, sheetSideM, sheetSideM];
  add(box(3.6, 0.3, 2.1), mattressM, 0, 0.52, 0, bed, { cast: false });
  add(rbox(0.15, 1.3, 2.3, 0.05), woodDark, -1.95, 0.95, 0, bed);
  // r4: the headboard was a flat brown slab in the hook close-up.
  // Now it has FORM: a rounded top rail proud of the slab + two
  // proud inset panels in lighter wood, so the close-up reads layered
  // wood with real edges and shadows, not one flat plane.
  const panelWood = std({ color: '#a06a38', roughness: 0.65 });
  add(rbox(0.24, 0.14, 2.45, 0.05), wood, -1.95, 1.62, 0, bed);
  for (const pz of [-0.55, 0.55]) add(box(0.04, 0.85, 0.95), panelWood, -1.78, 0.95, pz, bed); // r5: -1.86->-1.78 — the rbox slab's bevel makes it 0.25 thick, not 0.15, so the panels were buried inside it; now proud of the real face (-1.825)
  const pillowGeo = new THREE.SphereGeometry(0.55, 48, 32);
  {
    const pp = pillowGeo.attributes.position;
    for (let i = 0; i < pp.count; i++) {
      const x = pp.getX(i), y = pp.getY(i), z = pp.getZ(i);
      const dx = (x + 0.12) / 0.34, dz = z / 0.34, d2 = dx * dx + dz * dz;
      if (y > 0) pp.setY(i, y - 0.26 * Math.exp(-d2) * Math.max(0, y / 0.55));
    }
    pillowGeo.computeVertexNormals();
  }
  const pillow = add(pillowGeo, pillowM, -1.35, 0.62, 0, bed);
  pillow.scale.set(0.85, 0.32, 0.95);
  // blanket: displaced plane — body bump where the redesigned nerd lies
  // (slimmer torso than v1: chest 0.30, legs 0.22), sine folds, foot drape
  const blGeo = new THREE.PlaneGeometry(3.0, 2.0, 48, 32);
  blGeo.rotateX(-Math.PI / 2);
  {
    const pp = blGeo.attributes.position;
    for (let i = 0; i < pp.count; i++) {
      const x = pp.getX(i), z = pp.getZ(i);
      const sx = sstep(-1.35, -1.05, x) * (1 - sstep(0.35, 0.65, x));
      const sz = Math.max(0, Math.cos((z / 0.95) * Math.PI / 2));
      const profile = 0.33 * (1 - 0.28 * sstep(-0.1, 0.35, x)); // r4: 0.36->0.33 — a LOW mound, not a big red mass; the body reads under it, not buried by it
      let y = profile * sx * sz;
      y += 0.06 * sstep(-1.35, -1.1, x) * (1 - sstep(-0.9, -0.6, x)) * sz;
      // r6: HEAD-EDGE TUCK — the plane's head edge (local x -1.2)
      // used to cut a straight red shard across the white pillow (r5
      // f60, bottom-left). Now the edge dips 0.12 m and tucks UNDER
      // the pillow's foot slope instead of slicing across it.
      y -= 0.12 * sstep(-1.05, -1.2, x) * sz;
      // r6b: the book dip (r6) is REMOVED — it exposed the mustard
      // vest beside the stack (the blanket grazes the torso everywhere,
      // so any hollow near the body shows vest). The stack is lifted
      // in nerd3d.js lie mode instead, so it rests ON the blanket.
      // r4: folds STRONGER + in TWO directions — the old single
      // x-only sine ran along the hook camera's view and read flat.
      // The z-varying term + the cross-fold make ridges read from the
      // diagonal down-the-bed angle, and the centre ridge is the
      // body's spine line under the blanket (torso at z 0).
      y += (0.05 + 0.035 * sx) * Math.sin(x * 11 + z * 3.0);
      y += 0.02 * Math.sin(x * 23 + z * 6.0 + 1.7);
      y += 0.035 * Math.sin(z * 9 + x * 2.0) * sx;
      y += 0.045 * sx * Math.max(0, Math.cos((z / 0.55) * Math.PI / 2)) * sstep(-1.3, -1.0, x) * (1 - sstep(0.1, 0.4, x));
      y -= 0.30 * sstep(1.15, 1.5, x);
      y -= 0.06 * sstep(0.9, 1.0, Math.abs(z));
      pp.setY(i, y);
    }
    blGeo.computeVertexNormals();
  }
  const blanket = add(blGeo, blanketM, 0.3, 0.70, 0, bed, { cast: false });
  blanket.material.side = THREE.DoubleSide;
  for (const [sx, sz] of [[-1, -1], [-1, 1], [1, -1], [1, 1]])
    add(box(0.14, 0.4, 0.14), woodDark, sx * 1.75, 0.2, sz * 1.0, bed);

  // nightstand + bedside lamp — REV round: moved from x -19.3 (3 m from
  // the bed, out of every wide frame) to x -22.0, beside the bed foot,
  // so the f=150 wide holds window + lamp + bed in ONE frame.
  const ns = new THREE.Group(); ns.position.set(-22.0, DECK, -4.0); world.add(ns);
  add(rbox(0.9, 0.85, 0.6, 0.06), wood, 0, 0.42, 0, ns);
  add(box(0.8, 0.08, 0.5), woodDark, 0, 0.88, 0, ns, { cast: false });
  add(new THREE.CylinderGeometry(0.09, 0.12, 0.3, 10), woodDark, 0, 1.0, 0, ns);
  add(new THREE.CylinderGeometry(0.22, 0.32, 0.4, 12), lampShadeM, 0, 1.3, 0, ns);
  add(new THREE.SphereGeometry(0.12, 10, 8), lampGlowM, 0, 1.28, 0, ns);
  // clutter on the nightstand: book stack + glass of water + alarm clock + phone
  bookCols.forEach((col, i) => add(box(0.3, 0.07, 0.22), std({ color: col, roughness: 0.7 }), -0.25, 0.95 + i * 0.08, 0.12, ns));
  const glassM = new THREE.MeshStandardMaterial({ color: '#bcd8e8', roughness: 0.05, metalness: 0, transparent: true, opacity: 0.35, envMapIntensity: 1.4 });
  add(new THREE.CylinderGeometry(0.09, 0.08, 0.22, 14), glassM, 0.28, 1.03, -0.12, ns);
  add(new THREE.CylinderGeometry(0.08, 0.08, 0.16, 14), std({ color: '#9ab8cc', roughness: 0.1 }), 0.28, 1.0, -0.12, ns, { cast: false }); // water
  const clock = new THREE.Group(); clock.position.set(0.05, 1.02, 0.18); ns.add(clock);
  add(new THREE.CylinderGeometry(0.13, 0.13, 0.06, 20), std({ color: '#2a2a30', roughness: 0.5 }), 0, 0, 0, clock).rotation.x = Math.PI / 2;
  add(new THREE.CircleGeometry(0.11, 20), std({ color: '#f5f2ea', roughness: 0.4 }), 0, 0, 0.035, clock);
  add(box(0.012, 0.07, 0.008), std({ color: '#1c1a18', roughness: 0.4 }), 0, 0.02, 0.04, clock).rotation.z = 0.5;
  add(box(0.012, 0.05, 0.008), std({ color: '#1c1a18', roughness: 0.4 }), 0.01, 0, 0.04, clock).rotation.z = -1.1;
  add(new THREE.SphereGeometry(0.035, 10, 8), std({ color: '#8a6a1f', roughness: 0.4, metalness: 0.5 }), -0.09, 0.13, 0, clock);
  add(new THREE.SphereGeometry(0.035, 10, 8), std({ color: '#8a6a1f', roughness: 0.4, metalness: 0.5 }), 0.09, 0.13, 0, clock);
  add(box(0.3, 0.02, 0.16), std({ color: '#1c1a18', roughness: 0.35 }), -0.28, 0.93, -0.18, ns); // phone
  // v9 Pixar: warm lamp + warm fill above the bed + warm SUN SPILL
  // through the window (the scene sun can't enter — the room walls are
  // solid — so a warm point light by the window plays its part). No cool
  // moonlight anywhere; the nerd must be grounded by warm light + the
  // scene shadows, not rimmed against a dark room.
  const lamp = new THREE.PointLight('#ffe9a8', 16, 12, 2); // r4: 14->16 — warm night needs the lamps to carry the brightness now the sun is gone
  lamp.position.set(-22.0, DECK + 1.5, -3.4);
  scene.add(lamp);
  const bedFill = new THREE.PointLight('#ffe9a8', 10, 9, 2); // r4: 8->10, same reason
  bedFill.position.set(-24.0, DECK + 4.2, -1.2);
  scene.add(bedFill);
  const sunSpill = new THREE.PointLight('#a8c0e8', 12, 12, 2); // r4: was a warm sun spill; now a soft cool MOON spill through the window — the night key, kept dim so the warm lamps dominate and the room stays warm, not moody
  sunSpill.position.set(-25.8, DECK + 3.2, 0);
  scene.add(sunSpill);

  // rug (muted, woven) mid-room + slippers by the bed
  const rugGeo = new THREE.CircleGeometry(1.1, 32);
  const rug = add(rugGeo, rugM, -21.8, DECK + 0.03, 0.4, world, { cast: false });
  rug.rotation.x = -Math.PI / 2;
  const rugInner = add(new THREE.CircleGeometry(0.8, 32), stdM(P.softFabric(68, 45, 70, 62), 1, 1), -21.8, DECK + 0.035, 0.4, world, { cast: false });
  rugInner.rotation.x = -Math.PI / 2;
  add(box(0.5, 0.06, 0.22), std({ color: '#ff5a8a', roughness: 0.8 }), -22.2, DECK + 0.05, -1.6, world, { cast: false });
  add(box(0.5, 0.06, 0.22), std({ color: '#ff5a8a', roughness: 0.8 }), -22.2, DECK + 0.05, -1.2, world, { cast: false });

  // poster (framed dusk landscape) on the front wall + shelf of books
  // r4: repainted for the night room — deep-blue dusk sky + moon,
  // dark hills. A bright day landscape on the wall would break the
  // night story just as the window sun did.
  const posterCv = (() => {
    const c = document.createElement('canvas'); c.width = 256; c.height = 192;
    const g = c.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, 192);
    gr.addColorStop(0, '#16294f'); gr.addColorStop(0.55, '#3a5f9e'); gr.addColorStop(1, '#e8a870');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 192);
    g.fillStyle = '#fdf6d8'; g.beginPath(); g.arc(200, 40, 14, 0, 7); g.fill();
    g.fillStyle = '#1e3a5a';
    g.beginPath(); g.moveTo(0, 192); g.lineTo(70, 80); g.lineTo(140, 192); g.fill();
    g.beginPath(); g.moveTo(90, 192); g.lineTo(170, 60); g.lineTo(256, 192); g.fill();
    g.fillStyle = '#2a4a2e'; g.fillRect(0, 160, 256, 32);
    return c;
  })();
  const poster = add(new THREE.PlaneGeometry(1.5, 1.1), new THREE.MeshStandardMaterial({ map: P.tex(posterCv, 1, 1), roughness: 0.85 }), -22.5, DECK + 3.6, 4.32, world, { cast: false });
  poster.rotation.y = Math.PI;
  add(box(1.66, 1.26, 0.06), woodDark, -22.5, DECK + 3.6, 4.36, world, { cast: false });
  // REV round: the f=150 wide's top half was a big empty dark wall — the
  // back wall above the bed had NOTHING on it. Two framed pictures above
  // the headboard + a wall shelf with books above the nightstand.
  const picCv = (seed, sky1, sky2, sunX) => {
    const c = document.createElement('canvas'); c.width = 256; c.height = 192;
    const g = c.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, 192);
    gr.addColorStop(0, sky1); gr.addColorStop(0.6, sky2); gr.addColorStop(1, '#e8a870');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 192);
    g.fillStyle = '#fdf6d8'; g.beginPath(); g.arc(sunX, 42, 13, 0, 7); g.fill();
    g.fillStyle = '#1e3a5a';
    g.beginPath(); g.moveTo(0, 192); g.lineTo(80, 90); g.lineTo(150, 192); g.fill();
    g.beginPath(); g.moveTo(100, 192); g.lineTo(180, 70); g.lineTo(256, 192); g.fill();
    g.fillStyle = '#2a4a2e'; g.fillRect(0, 164, 256, 28);
    return c;
  };
  for (const [px, seed, s1, s2, sx] of [[-24.8, 91, '#16294f', '#3a5f9e', 200], [-22.8, 92, '#1d3160', '#4a6ea8', 60]]) {
    add(new THREE.PlaneGeometry(1.3, 0.95), new THREE.MeshStandardMaterial({ map: P.tex(picCv(seed, s1, s2, sx), 1, 1), roughness: 0.85 }), px, DECK + 4.6, -4.32, world, { cast: false });
    add(box(1.44, 1.09, 0.06), woodDark, px, DECK + 4.6, -4.36, world, { cast: false });
  }
  // wall shelf with books above the nightstand (back wall, right of bed)
  add(box(1.4, 0.07, 0.32), wood, -20.6, DECK + 3.3, -4.3, world);
  bookCols.forEach((col, i) => add(box(0.15, 0.5 - i * 0.04, 0.26), std({ color: col, roughness: 0.7 }), -21.1 + i * 0.19, DECK + 3.6, -4.3, world));
  add(box(1.8, 0.08, 0.4), wood, -19.0, DECK + 2.4, 4.15, world);
  bookCols.forEach((col, i) => add(box(0.16, 0.55 - i * 0.05, 0.3), std({ color: col, roughness: 0.7 }), -19.6 + i * 0.2, DECK + 2.72, 4.15, world));
  // wardrobe (mint green, rounded) on the right wall
  add(rbox(0.8, 3.4, 2.0, 0.08), std({ color: '#6fc98e', roughness: 0.8 }), -16.4, DECK + 1.7, 2.0, world, { cast: false });
  add(box(0.06, 3.0, 0.08), wood, -16.0, DECK + 1.7, 2.0, world, { cast: false });
  add(new THREE.SphereGeometry(0.06, 10, 8), std({ color: '#c8a24a', roughness: 0.35, metalness: 0.6 }), -15.98, DECK + 1.6, 1.7, world);
  // plant in the far corner (pot + leaves)
  const plant = new THREE.Group(); plant.position.set(-16.9, DECK, -3.9); world.add(plant);
  add(new THREE.CylinderGeometry(0.28, 0.2, 0.45, 12), std({ color: '#c96a3a', roughness: 0.8 }), 0, 0.22, 0, plant);
  const leafM = std({ color: '#3f7a32', roughness: 0.8 });
  for (let i = 0; i < 7; i++) {
    const leaf = add(new THREE.SphereGeometry(0.2, 8, 6), leafM, Math.sin(i * 2.4) * 0.18, 0.8 + (i % 3) * 0.2, Math.cos(i * 2.4) * 0.18, plant);
    leaf.scale.set(0.7, 1.8, 0.7); leaf.rotation.z = Math.sin(i * 2.4) * 0.4;
  }
  // dust motes drifting in the lamp light + moonlight (static for stills)
  const moteM = new THREE.MeshBasicMaterial({ color: '#ffe9b0', transparent: true, opacity: 0.55 });
  const moteR = P.rng(81);
  for (let i = 0; i < 36; i++) {
    const nearLamp = i < 22;
    const x = nearLamp ? -22.0 + (moteR() - 0.5) * 2.2 : -25.5 + (moteR() - 0.5) * 2.5;
    const y = DECK + 0.8 + moteR() * (nearLamp ? 2.6 : 3.2);
    const z = nearLamp ? -3.9 + (moteR() - 0.5) * 2.0 : -2.2 + (moteR() - 0.5) * 2.4;
    add(new THREE.SphereGeometry(0.008 + moteR() * 0.008, 6, 4), moteM, x, y, z, world, { cast: false });
  }

  return { groundY: DECK };
};

// ---------- 3D nasal passage v2 (kit-051-3d-v2 — REDESIGN) ----------
// Zack's signature mechanism close-up, rebuilt properly. v1 failed because
// it was two smooth ellipsoids floating in a perfect cylinder. v2:
// - the PASSAGE is an irregular folded tube (custom BufferGeometry:
//   S-curved centreline, rounded-triangular cross-section with a flattened
//   floor, longitudinal folds, varying radius) — not a cylinder;
// - a SEPTUM (wavy vertical wall) divides the cavity into left/right;
// - the TURBINATES are folded SCROLLS: cylinders displaced into
//   longitudinal folds with a curled lower edge, attached along the
//   lateral wall (never floating), inferior + middle on both sides;
// - mucosa is glossy (roughness ~0.32) with mucus blobs;
// - airflow is streak particles that slow + bunch when swollen;
// - blood drains DOWN through the turbinate in the gravity shot.
// The group sits at NOSE2_Y = 60, far above the bedroom (as in v1).
// Per-frame state comes from story.js shot ranges via updateNose2(f).
const NOSE2_Y = 60;
// ---------- 3D nasal passage v10 (kit-051-3d-v10 — PIXAR FLESH TUNNEL) ----------
// Shanty 29 Nov 09:31 WIB ("Pixar 3d bro") after rejecting v9 as looking
// identical to v6: the nose must read as REAL FLESH, not a diagram.
// v9's failure was structural, not palette: a flat coronal-section PANEL
// (tombstone board + two dark arch slots + smooth pods on a cream
// backdrop) can never look fleshy, however warm the colours. v10 throws
// the panel away and builds the nose as a SPACE YOU LOOK INTO, modelled
// on the v8 endoscopy plates (VISUAL REFERENCE ONLY — no photos used,
// everything rebuilt in stylized 3D):
// - a tall fleshy FACE PLATE (extruded, bevelled, veined skin) with TWO
//   REAL HOLES — the nostrils. The nose reads at a glance (bridge ridge
//   above, two nostril mouths, septum between, lip ledge below) and the
//   plate fills the tall 9:16 frame, so there is no empty backdrop band.
// - behind each hole a real TUNNEL recedes 3.3 m into depth: folded
//   mucosa walls (vein texture, wet gloss) + 5 concentric FLESH RINGS
//   shrinking into the dark, + a dark far cap. Depth reads in one still
//   from the rings alone, exactly like the plates.
// - TURBINATES are folded SCROLLS running ALONG the outer wall of each
//   tunnel (axis z, inferior + middle both sides), veined + glossy, so
//   they read as folded living tissue, never smooth pods. Swell = the
//   scrolls fatten + bulge INWARD until the airway is a slit.
// - AIRFLOW is curved wispy tubes (rebuilt per frame, sine path travelling
//   +z) — soft volumetric streams, not stiff rods.
// - BLOOD (shot 3) drips OUT of the nostril mouths down the front of the
//   face plate into a pool on the flesh ledge below — visible in one still.
// The group sits at NOSE2_Y = 60, far above the bedroom (as in v1).
// Per-frame state comes from story.js shot ranges via updateNose2(f).
// Shot ranges: turbinates 216-456 (slim), gravity 457-696 (blood),
// swell 697-940 (fill 0.15->1), cycle 941-1155 (L/R swap at f=1048).
// ALL illustration shots use the same horizontal tunnel layout now — the
// v9 vertical restack (and the panel it served) is gone.
// NOSE2_Y declared above (kept header)
// Passage geometry (nose-local): centres x ±PCX, y PCY; mouth at ZM,
// tunnel back at ZB.
const PCX = 0.62, PCY = 0.15, ZM = -1.35, ZB = 2.0;
export const buildNose2 = (ctx) => {
  const { THREE, world, add, std, stdM, P } = ctx;
  const nose = new THREE.Group(); nose.position.set(0, NOSE2_Y, 0); world.add(nose);
  const noCast = { cast: false };
  // ---- materials: every flesh surface veined + wet (paint.mucosaVeins) ----
  // v9 used smooth softTissue everywhere — the pods' fatal flaw. Veins
  // break the surface at full-frame distance; low roughness + high
  // envMapIntensity gives the wet mucosal gloss from the plates.
  const skinM = stdM(P.mucosaVeins(73, 18, 30, 58), 0.35, 0.35); // face plate: pale peach skin, veined — r1's sat-48 base blew out to flat orange under the illustr lights
  skinM.roughness = 0.5; skinM.envMapIntensity = 0.4;
  const rimSkinM = std({ color: '#d99a76', roughness: 0.5, envMapIntensity: 0.5 }); // nostril rims / bridge — r1's #e8a87e read as giant YELLOW donuts
  const wallM = stdM(P.mucosaVeins(70, 4, 62, 40), 2, 2); // tunnel walls: deep red mucosa
  wallM.side = THREE.FrontSide; wallM.roughness = 0.30; wallM.envMapIntensity = 1.1;
  const ringM = stdM(P.mucosaVeins(71, 8, 66, 50), 1, 1); // concentric flesh rings: brighter pink-red
  ringM.roughness = 0.32; ringM.envMapIntensity = 1.0;
  const capM = stdM(P.softTissue(72, 2, 55, 24), 1, 1); capM.roughness = 0.5; // dark far end of the tunnel (depth, not void)
  const turbM = stdM(P.mucosaVeins(71, 8, 72, 48), 1, 1); // turbinates: deep coral, veined
  turbM.roughness = 0.42; turbM.envMapIntensity = 0.6; // r3: less env sheen — r2's slim scrolls blew pale on top
  turbM.side = THREE.DoubleSide; // open-ended scrolls: render both faces
  const septM = stdM(P.mucosaVeins(74, 10, 55, 60), 1, 1); // septum: pale pink flesh
  septM.roughness = 0.4; septM.envMapIntensity = 0.7;
  const septEdgeM = std({ color: '#f6c9bd', roughness: 0.5, envMapIntensity: 0.3 });

  // ---- FACE PLATE: tall extruded flesh with two real nostril holes ----
  // The "nose at a glance". Tall (y -1.55..2.25) so it fills the 9:16
  // frame; the mouths sit in the middle band, the bridge rises above,
  // the lip ledge sits below. Extrude depth 0.35 + bevel = a real 3D
  // slab with rounded rims around the holes, not a flat board.
  const faceShape = new THREE.Shape();
  faceShape.moveTo(-1.18, -1.55);
  faceShape.bezierCurveTo(-1.18, -0.6, -1.16, 0.4, -1.12, 1.2);
  faceShape.bezierCurveTo(-1.08, 1.7, -1.0, 1.95, -0.88, 2.12);
  faceShape.bezierCurveTo(-0.5, 2.25, 0.5, 2.25, 0.88, 2.12);
  faceShape.bezierCurveTo(1.0, 1.95, 1.08, 1.7, 1.12, 1.2);
  faceShape.bezierCurveTo(1.16, 0.4, 1.18, -0.6, 1.18, -1.55);
  faceShape.bezierCurveTo(0.6, -1.45, -0.6, -1.45, -1.18, -1.55);
  for (const sx of [-1, 1]) {
    const hole = new THREE.Path();
    hole.absellipse(sx * PCX, PCY, 0.48, 0.52, 0, Math.PI * 2, true); // r2: rx 0.48 (was 0.56) — the old ellipse touched the plate side edges and earcut failed to cut the right hole
    faceShape.holes.push(hole);
  }
  const faceGeo = new THREE.ExtrudeGeometry(faceShape, { depth: 0.35, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.05, bevelSegments: 2, curveSegments: 24 });
  add(faceGeo, skinM, 0, 0, -1.70, nose, noCast); // front face z -1.70, back -1.35
  // nose bridge: a proud vertical ridge rising from between the mouths
  const bridge = add(new THREE.CapsuleGeometry(0.10, 1.3, 6, 12), skinM, 0, 1.25, -1.74, nose, noCast); // r3: spans 0.6..1.9 — reaches DOWN to the rims (r2's floated with a gap) and uses the plate material so it reads as a ridge, not a separate popsicle
  bridge.scale.set(1, 1, 0.5);
  // (r2: the upper-lip mound is REMOVED — it read as a giant flat orange
  // mouth at the bottom of the frame; the bottom band + blood ledge carry
  // the lower edge now.)

  // (r3b: skin-crease ridges on the bottom band were tried and REMOVED —
  // at frame distance they read as two red bars / a cartoon mouth drawn
  // on the face, worse than the plain flesh they were meant to fix. The
  // bottom band stays plain veined flesh; the mouths carry the shot.)
  // ---- TUNNELS: one folded mucosa tube + rings + far cap per side ----
  // Custom BufferGeometry tube (same proven winding as v2: FrontSide
  // renders the interior). Strong longitudinal folds + a gentle S-curve
  // centreline so the wall reads as folded flesh, not a pipe.
  const mkTunnel = (sx) => {
    const cx = sx * PCX;
    const NZ = 24, NA = 18, Z0 = ZM, Z1 = ZB;
    const pos = [], uv = [], idx = [];
    for (let iz = 0; iz <= NZ; iz++) {
      const z = Z0 + (Z1 - Z0) * (iz / NZ);
      const ccx = cx + 0.05 * Math.sin(z * 1.3), ccy = PCY + 0.03 * Math.sin(z * 1.7 + 1);
      const rz = 1 - 0.08 * Math.sin(z * 0.6);
      for (let ia = 0; ia <= NA; ia++) {
        const a = (ia / NA) * Math.PI * 2;
        let x = 0.55 * Math.cos(a), y = 0.55 * Math.sin(a);
        if (y < -0.35) y = -0.35 - (y + 0.35) * 0.3; // flattened floor
        const fold = 0.09 * Math.sin(a * 5 + z * 1.8) + 0.05 * Math.sin(a * 3 - z * 1.1);
        const rr = rz * (1 + fold);
        pos.push(ccx + x * rr, ccy + y * rr, z);
        uv.push(ia / NA * 4, iz / NZ * 3);
      }
    }
    for (let iz = 0; iz < NZ; iz++) for (let ia = 0; ia < NA; ia++) {
      const a = iz * (NA + 1) + ia, b = a + 1, c = a + NA + 1, d = c + 1;
      idx.push(a, c, b, b, c, d);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    g.setIndex(idx); g.computeVertexNormals();
    add(g, wallM, 0, 0, 0, nose, noCast);
    // concentric flesh rings receding into depth — the depth read. Each
    // ring is a torus in the XY plane (hole along z), shrinking + thinning
    // as it goes back, following the same S-curve as the wall.
    const ringZ = [-1.2, -0.4, 0.4, 1.2, 1.85], ringR = [0.56, 0.52, 0.47, 0.42, 0.36], ringT = [0.10, 0.09, 0.08, 0.07, 0.06];
    ringZ.forEach((z, i) => {
      add(new THREE.TorusGeometry(ringR[i], ringT[i], 10, 28), ringM,
        cx + 0.05 * Math.sin(z * 1.3), PCY + 0.03 * Math.sin(z * 1.7 + 1), z, nose, noCast);
    });
    // far cap: dark tissue closing the tunnel (an open tube = black void)
    const cap = add(new THREE.CircleGeometry(0.36, 24), capM, cx + 0.05 * Math.sin(ZB * 1.3), PCY + 0.03 * Math.sin(ZB * 1.7 + 1), ZB, nose, noCast);
    cap.rotation.y = Math.PI;
    // fleshy nostril rim at the mouth
    add(new THREE.TorusGeometry(0.48, 0.09, 12, 28), rimSkinM, cx, PCY, -1.68, nose, noCast); // r2: r 0.48 / tube 0.09 to match the smaller holes
  };
  mkTunnel(-1); mkTunnel(1);

  // ---- SEPTUM: a real fleshy wedge between the tunnels (not a flat ridge) ----
  // Wavy displaced box spanning the full tunnel depth; its front edge is
  // a pale rounded capsule proud of the face plate, so the divider reads
  // as a rounded form catching light from the front AND in depth.
  const sepGeo = new THREE.BoxGeometry(0.20, 1.6, 3.4, 1, 8, 24);
  {
    const pp = sepGeo.attributes.position;
    for (let i = 0; i < pp.count; i++) {
      const y = pp.getY(i), z = pp.getZ(i);
      pp.setX(i, pp.getX(i) + 0.04 * Math.sin(y * 5 + z * 0.9));
    }
    sepGeo.computeVertexNormals();
  }
  add(sepGeo, septM, 0, 0.12, 0.2, nose, noCast); // spans z -1.5..1.9, y -0.68..0.92
  add(new THREE.CapsuleGeometry(0.09, 1.4, 6, 10), septEdgeM, 0, 0.12, -1.55, nose, noCast);

  // ---- turbinates: folded scrolls, attached to the lateral walls ----
  // Same proven scrollGeo as v9 (cylinder displaced into longitudinal
  // folds + curled lower edge, tapered ends so it merges into the wall)
  // but now the material is VEINED + wet, and the scrolls sit INSIDE the
  // tunnels on the outer walls (axis along z, the tunnel direction) —
  // inferior + middle on both sides, visible in EVERY illustration shot.
  function scrollGeo(r, len, seed) {
    const g = new THREE.CylinderGeometry(r, r, len, 24, 18, true);
    g.rotateX(Math.PI / 2); // axis along z
    const pp = g.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < pp.count; i++) {
      v.set(pp.getX(i), pp.getY(i), pp.getZ(i));
      const ang = Math.atan2(v.y, v.x);
      const tz = Math.min(1, (len / 2 - Math.abs(v.z)) / 0.5);
      const taper = 0.35 + 0.65 * tz;
      const fold = 1 + 0.26 * Math.sin(ang * 3 + v.z * 2.0) + 0.15 * Math.sin(ang * 5 - v.z * 1.2) + 0.09 * Math.sin(ang * 8 + v.z * 3.1);
      let x = v.x * fold * taper, y = v.y * fold * taper;
      if (y < 0) { const k = -y / r; x *= (1 - 0.28 * k); y *= (1 - 0.35 * k); }
      pp.setXYZ(i, x, y, v.z);
    }
    g.computeVertexNormals();
    return g;
  }
  const mkScroll = (sx, y, z, s) => {
    // outer wall of the passage is at |x| ~1.17; scroll centre 0.92 puts
    // its inner edge at ~0.69, hugging the wall with a 0.59 m airway
    // between it and the septum (x 0.10). setSwell bulges it INWARD.
    const grp = new THREE.Group(); grp.position.set(sx * 0.92, y, z); grp.userData.bx = sx * 0.92; nose.add(grp);
    const m = add(scrollGeo(0.26, 2.4, 1), turbM, 0, 0, 0, grp, noCast);
    m.scale.set(0.9 * s, 0.68 * s, 1.0 * s);
    grp.userData.mesh = m; grp.userData.s0 = s; grp.userData.sx = sx;
    return grp;
  };
  const turbInfL = mkScroll(-1, 0.30, 0.2, 1.0);    // inferior, left
  const turbInfR = mkScroll(1, 0.30, 0.2, 1.0);     // inferior, right
  const turbMidL = mkScroll(-1, 0.62, -0.1, 0.65);  // middle, left (smaller, higher)
  const turbMidR = mkScroll(1, 0.62, -0.1, 0.65);   // middle, right
  // wet sheen: gloss blobs ON the scroll ridges + mucus on the walls.
  // These sit inside the tunnels now, so they can never float in air.
  const mucM = std({ color: '#b03a3a', roughness: 0.1, envMapIntensity: 1.8 });
  const glossM = std({ color: '#e8a08e', roughness: 0.05, envMapIntensity: 2.0 });
  const mucSpots = [[1.05, 0.5, -0.8, 0.06], [-1.05, 0.5, -0.8, 0.06], [1.0, -0.2, 0.8, 0.05], [-1.0, -0.2, 0.8, 0.05], [0.95, 0.6, 1.5, 0.05], [-0.95, 0.6, 1.5, 0.05]];
  for (const [x, y, z, r] of mucSpots) { const m = add(new THREE.SphereGeometry(r, 10, 8), mucM, x, y, z, nose, noCast); m.scale.set(1, 0.6, 1); }
  const glossSpots = [[-0.85, 0.45, -0.3, 0.035], [-0.88, 0.38, 0.7, 0.03], [0.85, 0.45, -0.2, 0.035], [0.88, 0.38, 0.9, 0.03]];
  for (const [x, y, z, r] of glossSpots) { const m = add(new THREE.SphereGeometry(r, 10, 8), glossM, x, y, z, nose, noCast); m.scale.set(1, 0.5, 1); }

  // ---- v10 AIRFLOW: curved wispy streams, rebuilt per frame ----
  // v9's capsules were stiff rods. A wisp is a TubeGeometry along a sine
  // path that TRAVELS +z (air moving in) — core (pale blue, 0.012) +
  // halo (0.035, faint) so it reads as soft volumetric air like the
  // plates' wisps, not hardware. 3 per side, in the airway gap
  // (x ±0.35, between septum and scroll inner edge).
  const airCoreM = std({ color: '#7ab8ff', roughness: 0.15, envMapIntensity: 0.4, transparent: true, opacity: 0.6 });
  const airHaloM = std({ color: '#9fd0ff', roughness: 0.15, envMapIntensity: 0.4, transparent: true, opacity: 0.10 });
  const wisps = [];
  for (let i = 0; i < 6; i++) {
    const side = i % 2 ? 1 : -1;
    const core = add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 0, 1)]), 2, 0.012, 6, false), airCoreM, 0, 0, 0, nose, noCast);
    const halo = add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 0, 1)]), 2, 0.035, 6, false), airHaloM, 0, 0, 0, nose, noCast);
    wisps.push({ core, halo, side, phase: i * 1.9, yPh: i * 2.7 });
  }
  const rebuildWisp = (w, f, lenFrac, flow) => {
    const z0 = -1.3, z1 = z0 + 3.3 * lenFrac;
    const pts = [];
    for (let k = 0; k <= 7; k++) {
      const z = z0 + (z1 - z0) * (k / 7);
      pts.push(new THREE.Vector3(
        w.side * (0.35 + 0.06 * Math.sin(z * 2.0 - f * 0.10 * flow + w.phase)),
        PCY + 0.10 * Math.sin(z * 1.6 + w.yPh + f * 0.05),
        z));
    }
    const curve = new THREE.CatmullRomCurve3(pts);
    w.core.geometry.dispose(); w.core.geometry = new THREE.TubeGeometry(curve, 20, 0.012, 6, false);
    w.halo.geometry.dispose(); w.halo.geometry = new THREE.TubeGeometry(curve, 20, 0.035, 6, false);
  };

  // ---- v10 BLOOD: drips OUT of the nostril mouths, down the face plate ----
  // Shot 3 only. Threads hang from the mouth bottoms (z -1.85, IN FRONT
  // of the plate so they are never occluded by it) and grow down to the
  // pool on the flesh ledge below. Drops fall the same path.
  const ledgeM = std({ color: '#c97a5a', roughness: 0.7, envMapIntensity: 0.3 });
  const stage = add(new THREE.CylinderGeometry(0.6, 0.68, 0.14, 40), ledgeM, 0, -0.66, -1.8, nose, noCast); // top y -0.59 = pool base; r2: r 0.6 (was 0.8) — the wide disc read as a flat peach plate
  const streamBloodM = std({ color: '#a01818', roughness: 0.2, envMapIntensity: 0.8 });
  const bloodGeo = new THREE.CapsuleGeometry(0.018, 1, 4, 8);
  bloodGeo.translate(0, -0.5, 0); // top of the thread at y=0, grows down
  const bloodStreams = [];
  for (const sx of [-0.62, 0.62])
    bloodStreams.push(add(bloodGeo, streamBloodM, sx, -0.02, -1.85, nose, noCast));
  const bloodM = std({ color: '#b02020', roughness: 0.3, envMapIntensity: 0.8 });
  const blood = [];
  for (let i = 0; i < 8; i++) blood.push(add(new THREE.SphereGeometry(0.03, 10, 8), bloodM, 0, 0, 0, nose, noCast));
  const poolM = std({ color: '#8a1a1a', roughness: 0.6, envMapIntensity: 0.3 });
  const pool = add(new THREE.SphereGeometry(0.28, 20, 12), poolM, 0, -0.55, -1.8, nose, noCast);
  pool.scale.set(1, 0.18, 1); pool.visible = false;

  // ---- v10 BACKDROP: deep warm flesh, not cream paper ----
  // Mostly hidden behind the face plate now; what shows at the frame
  // margins must read as interior flesh shadow. No white bubbles.
  const bdCanvas = document.createElement('canvas'); bdCanvas.width = bdCanvas.height = 1024;
  {
    const g = bdCanvas.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, 1024);
    gr.addColorStop(0, '#5e1f14'); gr.addColorStop(0.35, '#a03a26'); gr.addColorStop(0.65, '#c06a48'); gr.addColorStop(1, '#7a2e20');
    g.fillStyle = gr; g.fillRect(0, 0, 1024, 1024);
    const glow = g.createRadialGradient(512, 480, 40, 512, 480, 460);
    glow.addColorStop(0, 'rgba(255,190,150,0.45)'); glow.addColorStop(1, 'rgba(255,190,150,0)');
    g.fillStyle = glow; g.fillRect(0, 0, 1024, 1024);
    const blob = (x, y, r, col, a) => { const rg = g.createRadialGradient(x, y, r * 0.1, x, y, r); rg.addColorStop(0, col.replace('A', a)); rg.addColorStop(1, col.replace('A', '0')); g.fillStyle = rg; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
    blob(150, 150, 190, 'rgba(217,120,100,A)', 0.35); blob(880, 900, 210, 'rgba(190,90,70,A)', 0.3);
    const vig = g.createLinearGradient(0, 0, 0, 1024);
    vig.addColorStop(0, 'rgba(60,15,8,0.35)'); vig.addColorStop(0.18, 'rgba(60,15,8,0)'); vig.addColorStop(0.82, 'rgba(60,15,8,0)'); vig.addColorStop(1, 'rgba(60,15,8,0.4)');
    g.fillStyle = vig; g.fillRect(0, 0, 1024, 1024);
  }
  const bdTex = new THREE.CanvasTexture(bdCanvas); bdTex.colorSpace = THREE.SRGBColorSpace;
  const backdrop = add(new THREE.PlaneGeometry(16, 14), new THREE.MeshBasicMaterial({ map: bdTex, fog: false, side: THREE.DoubleSide }), 0, 1, 3.8, nose, { cast: false });
  backdrop.receiveShadow = false;

  // ---- lights: raked INTO the mouths from the front, plus deep rim ----
  const pl1 = new THREE.PointLight('#ff9a8a', 3.5, 12, 2); pl1.position.set(-1.0, 0.9, -2.4); nose.add(pl1);
  const pl2 = new THREE.PointLight('#ff7a6a', 3.0, 10, 2); pl2.position.set(1.0, 0.7, -2.2); nose.add(pl2);
  const pl3 = new THREE.PointLight('#cfe0ff', 2.0, 9, 2); pl3.position.set(0, 0.4, 1.8); nose.add(pl3); // deep cool rim — the tunnel's far end glows
  const pl4 = new THREE.PointLight('#ff8a6a', 1.6, 8, 2); pl4.position.set(0, -0.6, -2.2); nose.add(pl4); // under-light for the pool ledge
  const pl5 = new THREE.PointLight('#ff9a7a', 1.5, 9, 2); pl5.position.set(1.6, 0.0, -1.2); nose.add(pl5); // cross-light from the lower right

  // per-frame updater (called from main.js renderFrame): swell + airflow + blood
  // Shot ranges from story.js: turbinates 216-456 (slim), gravity
  // 457-696 (blood drains down), swell 697-940 (fill 0.15->1), cycle
  // 941-1155 (left/right swap at f=1048).
  world.userData.updateNose2 = (f) => {
    const inIllu = f >= 216 && f <= 1155;
    nose.visible = inIllu; // the whole nose world only exists in shots 2-5
    if (!inIllu) return;
    let fillL = 0.15, fillR = 0.15, flow = 1, showBlood = false;
    if (f >= 457 && f <= 696) { fillL = fillR = 0.3; flow = 0.6; showBlood = true; }
    else if (f >= 697 && f <= 940) { const p = (f - 697) / (940 - 697); fillL = fillR = 0.15 + 0.85 * Math.pow(p, 0.6); flow = 1 - 0.8 * p; }
    else if (f >= 941 && f <= 1155) { const left = f < 1048; fillL = left ? 1.15 : 0.10; fillR = left ? 0.10 : 1.15; flow = 0.55; }
    const wob = 1 + 0.012 * Math.sin(f * 0.1);
    // swollen scrolls BULGE INWARD toward the septum (x moves 30%
    // toward centre at fill 1) and grow harder (0.65+1.0*fill) — at fill
    // 1 the airway gap narrows 0.59 m -> ~0.16 m (a visible slit); at
    // cycle fill 1.15 it nearly closes (0.08 m).
    const setSwell = (g, fill) => { const s = (0.65 + 1.0 * fill) * wob; g.scale.set(s, s, 1); g.position.x = g.userData.bx * (1 - 0.30 * fill); };
    setSwell(turbInfL, fillL); setSwell(turbInfR, fillR);
    setSwell(turbMidL, fillL * 0.8); setSwell(turbMidR, fillR * 0.8);
    // blood: threads grow downward across the gravity shot (0.12 -> 0.62
    // long = mouth bottom down to the pool) and the pool grows with them.
    stage.visible = showBlood;
    pool.visible = showBlood;
    const gp = showBlood ? (f - 457) / (696 - 457) : 0;
    bloodStreams.forEach((s, i) => { s.visible = showBlood; s.scale.set(0.85, 0.12 + 0.50 * gp, 0.85); s.rotation.z = 0.05 * Math.sin(f * 0.12 + i * 1.7); });
    if (showBlood) pool.scale.set(1 + 0.7 * gp, 0.18 + 0.12 * gp, 1 + 0.7 * gp);
    for (let i = 0; i < blood.length; i++) {
      const b = blood[i];
      const side = i % 2 ? 1 : -1;
      const y = -0.02 - ((f * 0.02 + i * 0.11) % 0.5);
      b.position.set(side * (0.62 + 0.06 * Math.sin(i * 3.1)), y, -1.85 + 0.08 * Math.sin(i * 2.2)); // r2: jittered — r1's aligned drops read as beads on a string
      b.scale.set(1, 1.6, 1);
      b.visible = showBlood;
    }
    // airflow wisps: length follows the flow (choked side = short stubs
    // near the mouths); in the cycle shot the blocked side gets NO
    // airflow at all, the open side gets long boosted streams.
    const inCycle = f >= 941 && f <= 1155;
    for (const w of wisps) {
      const fillHere = w.side < 0 ? fillL : fillR;
      const blocked = inCycle && fillHere > 0.5;
      const boost = inCycle && !blocked ? 1.35 : 1;
      const lenFrac = blocked ? 0 : Math.min(1, (0.45 + 0.55 * flow) * (1 - 0.45 * fillHere) * boost);
      const show = lenFrac > 0.12;
      w.core.visible = w.halo.visible = show;
      if (show) rebuildWisp(w, f, lenFrac, flow);
    }
  };
};
