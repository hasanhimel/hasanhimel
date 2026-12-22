                                           

/**
 * Dither illustrations. Each one is drawn in grayscale (white = ink) into a tiny
 * 64×40 virtual canvas, then DotArt screens it through Bayer 8×8 into square dots,
 * so every illustration shares the hero portrait's exact dot language.
 * `t` is a 0..1 loop used only while the card is hovered.
 */
const ART_W = 64;
const ART_H = 40;

                                                             

const g = (v        ) => `rgb(${Math.round(v * 255)},${Math.round(v * 255)},${Math.round(v * 255)})`;

function rrect(c                          , x        , y        , w        , h        , r        ) {
  c.beginPath();
  c.roundRect(x, y, w, h, r);
}

function screen(c                          , x        , y        , w        , h        ) {
  rrect(c, x, y, w, h, 1.5);
  c.fillStyle = g(0.18);
  c.fill();
  c.lineWidth = 1.2;
  c.strokeStyle = g(1);
  c.stroke();
}

function eye(c                          , cx        , cy        , rx        , look        , open = 1) {
  const ry = rx * 0.55 * open;
  c.beginPath();
  c.moveTo(cx - rx, cy);
  c.quadraticCurveTo(cx, cy - ry * 2, cx + rx, cy);
  c.quadraticCurveTo(cx, cy + ry * 2, cx - rx, cy);
  c.fillStyle = g(0.5);
  c.fill();
  c.lineWidth = 1;
  c.strokeStyle = g(1);
  c.stroke();
  if (open > 0.3) {
    c.beginPath();
    c.arc(cx + look * rx * 0.35, cy, rx * 0.36, 0, Math.PI * 2);
    c.fillStyle = g(1);
    c.fill();
    c.beginPath();
    c.arc(cx + look * rx * 0.35, cy, rx * 0.15, 0, Math.PI * 2);
    c.fillStyle = g(0);
    c.fill();
  }
}

function cursor(c                          , x        , y        , s = 1) {
  c.beginPath();
  c.moveTo(x, y);
  c.lineTo(x, y + 7 * s);
  c.lineTo(x + 2 * s, y + 5.2 * s);
  c.lineTo(x + 4.6 * s, y + 5.2 * s);
  c.closePath();
  c.fillStyle = g(1);
  c.fill();
}

function lines(c                          , x        , y        , w        , n        , gap        , v = 0.55) {
  c.fillStyle = g(v);
  for (let i = 0; i < n; i++) c.fillRect(x, y + i * gap, w * (i % 3 === 2 ? 0.6 : 1), 1);
}

const loop = (t        ) => (Math.sin(t * Math.PI * 2) + 1) / 2;

const ART                        = {
  meridius: (c, t) => {
    // A screen being understood: an eye over the work, and an agent cursor that is not yours.
    screen(c, 12, 4, 40, 26);
    lines(c, 16, 9, 14, 5, 3.4, 0.45);
    eye(c, 41, 15, 7, Math.sin(t * Math.PI * 2));
    c.fillStyle = g(1);
    c.fillRect(29, 31, 6, 2);
    c.fillRect(22, 33, 20, 1.2);
    cursor(c, 30 + loop(t) * 12, 18 + loop(t + 0.25) * 6, 0.9);
  },
  lumina: (c, t) => {
    screen(c, 8, 5, 48, 30);
    c.fillStyle = g(0.8);
    c.fillRect(8, 9, 48, 1);
    lines(c, 12, 13, 32, 6, 3.6, 0.4);
    const lx = 22 + loop(t) * 16;
    const ly = 21;
    c.save();
    c.beginPath();
    c.arc(lx, ly, 7, 0, Math.PI * 2);
    c.clip();
    c.fillStyle = g(0.12);
    c.fillRect(lx - 8, ly - 8, 16, 16);
    lines(c, 12, 13, 32, 6, 3.6, 1);
    c.restore();
    c.beginPath();
    c.arc(lx, ly, 7, 0, Math.PI * 2);
    c.lineWidth = 1.4;
    c.strokeStyle = g(1);
    c.stroke();
    c.lineWidth = 2.2;
    c.beginPath();
    c.moveTo(lx + 5, ly + 5);
    c.lineTo(lx + 10, ly + 10);
    c.stroke();
  },
  scalify: (c, t) => {
    // Nine-step pipeline climbing: each step lights in order, bars show the reach growing.
    const pts                     = [];
    for (let i = 0; i < 9; i++) pts.push([6 + i * 6.5, 30 - Math.pow(i / 8, 1.6) * 24]);
    const lit = t === 0 ? 9 : Math.floor(((t * 1.15) % 1) * 10);
    pts.forEach(([x, y], i) => {
      c.fillStyle = g(i < lit ? 0.42 : 0.18);
      c.fillRect(x - 2, y, 4, 36 - y);
    });
    c.lineWidth = 1.3;
    c.strokeStyle = g(0.9);
    c.beginPath();
    pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
    c.stroke();
    pts.forEach(([x, y], i) => {
      c.beginPath();
      c.arc(x, y, 2.6, 0, Math.PI * 2);
      c.fillStyle = g(i < lit ? 1 : 0.35);
      c.fill();
    });
  },
  fazr: (c, t) => {
    rrect(c, 22, 2, 20, 36, 3);
    c.fillStyle = g(0.15);
    c.fill();
    c.lineWidth = 1.2;
    c.strokeStyle = g(1);
    c.stroke();
    // crescent
    c.beginPath();
    c.arc(32, 14, 5.5, 0, Math.PI * 2);
    c.fillStyle = g(1);
    c.fill();
    c.beginPath();
    c.arc(34.6, 12.6, 4.8, 0, Math.PI * 2);
    c.fillStyle = g(0.15);
    c.fill();
    // day ring
    c.beginPath();
    c.arc(32, 28, 5, 0, Math.PI * 2);
    c.lineWidth = 1;
    c.strokeStyle = g(0.35);
    c.stroke();
    c.beginPath();
    c.arc(32, 28, 5, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (0.25 + 0.7 * loop(t)));
    c.lineWidth = 1.6;
    c.strokeStyle = g(1);
    c.stroke();
    // widgets beside the phone
    c.fillStyle = g(0.55);
    rrect(c, 6, 10, 12, 10, 2);
    c.fill();
    rrect(c, 46, 20, 12, 10, 2);
    c.fill();
  },
  rise: (c, t) => {
    // A sun climbing over the horizon behind an alarm clock whose hand sweeps round.
    const cx = 32, cy = 22, r = 10;
    const sy = 34 - loop(t) * 10;
    c.save();
    c.beginPath();
    c.rect(0, 0, ART_W, 34);
    c.clip();
    c.beginPath();
    c.arc(50, sy, 6, 0, Math.PI * 2);
    c.fillStyle = g(0.5);
    c.fill();
    c.restore();
    c.fillStyle = g(0.6);
    c.fillRect(4, 34, 56, 1);
    // Bells and feet.
    c.fillStyle = g(1);
    [-1, 1].forEach((s) => {
      c.beginPath();
      c.arc(cx + s * 7.5, cy - 9, 3.4, Math.PI, 0);
      c.fill();
      c.fillRect(cx + s * 7 - 0.6, cy + 9, 1.4, 3.5);
    });
    c.beginPath();
    c.arc(cx, cy, r, 0, Math.PI * 2);
    c.fillStyle = g(0.16);
    c.fill();
    c.lineWidth = 1.4;
    c.strokeStyle = g(1);
    c.stroke();
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      c.fillStyle = g(i % 3 === 0 ? 0.9 : 0.4);
      c.fillRect(cx + Math.cos(a) * 7.6 - 0.5, cy + Math.sin(a) * 7.6 - 0.5, 1, 1);
    }
    const a = t * Math.PI * 2 - Math.PI / 2;
    c.lineCap = "round";
    c.lineWidth = 1.4;
    c.beginPath();
    c.moveTo(cx, cy);
    c.lineTo(cx + Math.cos(a) * 6.5, cy + Math.sin(a) * 6.5);
    c.stroke();
    c.lineWidth = 1.8;
    c.beginPath();
    c.moveTo(cx, cy);
    c.lineTo(cx + 3.6, cy - 2);
    c.stroke();
    // Sound waves on the beat.
    const ring = (t * 2) % 1;
    c.lineWidth = 1;
    c.strokeStyle = g(1 - ring);
    [-1, 1].forEach((s) => {
      c.beginPath();
      c.arc(cx, cy, r + 3 + ring * 5, s > 0 ? -0.5 : Math.PI - 0.5, s > 0 ? 0.5 : Math.PI + 0.5);
      c.stroke();
    });
  },
  nexar: (c, t) => {
    // Messages from many apps flowing into one neat stack of study cards.
    const src                     = [[8, 6], [8, 16], [8, 26], [8, 35]];
    src.forEach(([x, y], i) => {
      rrect(c, x - 4, y - 3, 8, 6, 1.5);
      c.fillStyle = g(0.55 + (i % 2) * 0.2);
      c.fill();
    });
    c.lineWidth = 0.8;
    c.strokeStyle = g(0.35);
    src.forEach(([x, y]) => {
      c.beginPath();
      c.moveTo(x + 4, y);
      c.bezierCurveTo(26, y, 26, 20, 38, 20);
      c.stroke();
    });
    // One dot travelling along each path, staggered.
    src.forEach(([x, y], i) => {
      const k = (t + i * 0.25) % 1;
      const u = 1 - k;
      const px = u * u * u * (x + 4) + 3 * u * u * k * 26 + 3 * u * k * k * 26 + k * k * k * 38;
      const py = u * u * u * y + 3 * u * u * k * y + 3 * u * k * k * 20 + k * k * k * 20;
      c.beginPath();
      c.arc(px, py, 1.4, 0, Math.PI * 2);
      c.fillStyle = g(1);
      c.fill();
    });
    [2, 1, 0].forEach((k) => {
      rrect(c, 40 + k * 2, 9 + k * 2, 18, 22, 2);
      c.fillStyle = g(k === 0 ? 0.2 : 0.1 + k * 0.08);
      c.fill();
      c.lineWidth = 1;
      c.strokeStyle = g(k === 0 ? 1 : 0.5);
      c.stroke();
    });
    lines(c, 43, 15, 12, 4, 3.6, 0.7);
  },
  music: (c, t) => {
    // A waveform under a small graph of sound, both lighting up with the beat.
    const n = 28;
    for (let i = 0; i < n; i++) {
      const x = 4 + i * 2;
      const h = 2 + 8 * Math.abs(Math.sin(i * 0.9 + t * Math.PI * 2) * Math.cos(i * 0.37));
      c.fillStyle = g(0.35 + 0.65 * (i / n < loop(t) ? 1 : 0));
      c.fillRect(x, 30 - h / 2, 1.2, h);
    }
    const nodes                     = [[12, 9], [24, 4], [32, 13], [44, 6], [54, 12]];
    c.lineWidth = 0.8;
    c.strokeStyle = g(0.5);
    for (let i = 0; i < nodes.length; i++)
      for (let k = i + 1; k < nodes.length; k++) {
        if (k - i > 2) continue;
        c.beginPath();
        c.moveTo(nodes[i][0], nodes[i][1]);
        c.lineTo(nodes[k][0], nodes[k][1]);
        c.stroke();
      }
    const lit = Math.floor(t * nodes.length);
    nodes.forEach(([x, y], i) => {
      c.beginPath();
      c.arc(x, y, i === lit ? 2.6 : 2, 0, Math.PI * 2);
      c.fillStyle = g(i === lit ? 1 : 0.6);
      c.fill();
    });
  },
  team: (c, t) => {
    // Three people at a table; the one in the middle (new on the team) gives a little wave.
    const person = (x        , v        , lift = 0) => {
      c.beginPath();
      c.arc(x, 14 - lift, 4, 0, Math.PI * 2);
      c.fillStyle = g(v);
      c.fill();
      c.beginPath();
      c.arc(x, 29 - lift, 8, Math.PI, 0);
      c.fill();
    };
    person(16, 0.45);
    person(48, 0.45);
    const bob = loop(t) * 1.5;
    person(32, 1, bob);
    // Waving hand.
    const a = -0.9 + Math.sin(t * Math.PI * 4) * 0.35;
    c.lineCap = "round";
    c.lineWidth = 2;
    c.strokeStyle = g(1);
    c.beginPath();
    c.moveTo(38, 24 - bob);
    c.lineTo(38 + Math.cos(a) * 8, 24 - bob + Math.sin(a) * 8);
    c.stroke();
    c.fillStyle = g(0.7);
    c.fillRect(6, 29, 52, 1.4);
    c.fillStyle = g(0.3);
    c.fillRect(10, 30.4, 1.2, 6);
    c.fillRect(52.8, 30.4, 1.2, 6);
  },
  sky: (c, t) => {
    // The sun's path over the horizon, with the day's prayers pinned along it.
    const cx = 32, cy = 33, r = 24;
    c.fillStyle = g(0.55);
    c.fillRect(4, cy, 56, 1);
    c.beginPath();
    c.arc(cx, cy, r, Math.PI, Math.PI * 2);
    c.lineWidth = 1;
    c.strokeStyle = g(0.4);
    c.stroke();
    const sun = Math.PI + loop(t) * Math.PI;
    // Tahajjud and Fajr before dawn, Dhuhr, Asr, Maghrib at dusk, Isha after.
    [Math.PI * 1.02, Math.PI * 1.18, Math.PI * 1.5, Math.PI * 1.72, Math.PI * 1.98].forEach((a) => {
      const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
      c.beginPath();
      c.arc(x, y, 1.9, 0, Math.PI * 2);
      c.fillStyle = g(a <= sun ? 1 : 0.45);
      c.fill();
    });
    const sx = cx + Math.cos(sun) * r, sy = cy + Math.sin(sun) * r;
    c.beginPath();
    c.arc(sx, sy, 4, 0, Math.PI * 2);
    c.fillStyle = g(1);
    c.fill();
    // Location pin: the times come from where you are.
    c.beginPath();
    c.arc(54, 7, 3, Math.PI, 0);
    c.lineTo(54, 14);
    c.closePath();
    c.fillStyle = g(0.85);
    c.fill();
    c.beginPath();
    c.arc(54, 7, 1.1, 0, Math.PI * 2);
    c.fillStyle = g(0);
    c.fill();
  },
  slots: (c, t) => {
    // A timeline of prayers, with tasks slotting in between them.
    c.fillStyle = g(0.45);
    c.fillRect(13, 5, 1, 30);
    [5, 20, 35].forEach((y) => {
      c.beginPath();
      c.arc(13.5, y, 3.2, 0, Math.PI * 2);
      c.fillStyle = g(1);
      c.fill();
      c.fillStyle = g(0.8);
      c.fillRect(20, y - 1, 12, 2);
    });
    const tasks                     = [[10, 30], [14, 22], [25, 34], [29, 18]];
    const k = Math.min(3, Math.floor(t * 4));
    const grow = Math.min(1, ((t * 4) % 1) * 1.6);
    tasks.forEach(([y, w], i) => {
      rrect(c, 22, y - 1.3, w * (i === k ? grow : i < k ? 1 : 0.35), 2.6, 1.2);
      c.fillStyle = g(i < k ? 0.6 : i === k ? 1 : 0.25);
      c.fill();
    });
    // The reminder dot beside the task being added.
    c.beginPath();
    c.arc(18, tasks[k][0], 1.3, 0, Math.PI * 2);
    c.fillStyle = g(1);
    c.fill();
  },
  heatmap: (c, t) => {
    // A month of prayers: one square each, brighter when it went better.
    const cols = 10, rows = 5, s = 4.4, gap = 1.3;
    const x0 = (ART_W - (cols * s + (cols - 1) * gap)) / 2;
    const y0 = (ART_H - (rows * s + (rows - 1) * gap)) / 2;
    const active = Math.floor(t * cols * rows * 0.999);
    for (let r = 0; r < rows; r++)
      for (let q = 0; q < cols; q++) {
        const i = r * cols + q;
        const lvl = Math.floor(Math.abs((Math.sin(i * 12.9898) * 43758.5453) % 1) * 4); // none, basic, good, excellent
        const v = i === active ? 1 : i > active ? 0.12 : 0.22 + lvl * 0.24;
        rrect(c, x0 + q * (s + gap), y0 + r * (s + gap), s, s, 0.8);
        c.fillStyle = g(v);
        c.fill();
      }
  },
  score: (c, t) => {
    // A daily ring out of 100, fed by weighted bars: ×3, ×2, ×1.
    const cx = 20, cy = 20, r = 13;
    c.beginPath();
    c.arc(cx, cy, r, 0, Math.PI * 2);
    c.lineWidth = 3;
    c.strokeStyle = g(0.22);
    c.stroke();
    c.beginPath();
    c.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (0.2 + 0.75 * loop(t)));
    c.strokeStyle = g(1);
    c.stroke();
    c.fillStyle = g(0.85);
    c.fillRect(cx - 4, cy - 1, 8, 2);
    [3, 2, 1].forEach((w, i) => {
      const x = 40 + i * 7;
      const h = w * 8 * (0.55 + 0.45 * loop(t + i * 0.12));
      c.fillStyle = g(0.2);
      c.fillRect(x, 8, 4, 24);
      c.fillStyle = g(1 - i * 0.2);
      c.fillRect(x, 32 - h, 4, h);
    });
    c.fillStyle = g(0.55);
    c.fillRect(38, 33.5, 22, 1);
  },
  widgets: (c, t) => {
    // Home Screen widgets: the month's heatmap, today's date and today's score.
    const tile = (x        , y        , w        , h        ) => {
      rrect(c, x, y, w, h, 3);
      c.fillStyle = g(0.16);
      c.fill();
      c.lineWidth = 1;
      c.strokeStyle = g(0.9);
      c.stroke();
    };
    tile(6, 3, 52, 16);
    const lit = Math.floor(t * 21);
    for (let i = 0; i < 21; i++) {
      c.fillStyle = g(i <= lit ? 0.35 + ((i * 7) % 3) * 0.3 : 0.25);
      c.fillRect(10 + (i % 7) * 6.6, 6 + Math.floor(i / 7) * 4, 4.6, 2.8);
    }
    tile(6, 22, 23, 15);
    c.fillStyle = g(0.6);
    c.fillRect(10, 25.5, 9, 1.5);
    c.fillStyle = g(1);
    c.fillRect(10, 29, 4, 5);
    c.fillRect(15.5, 29, 4, 5);
    tile(35, 22, 23, 15);
    c.beginPath();
    c.arc(46.5, 29.5, 4.6, 0, Math.PI * 2);
    c.lineWidth = 1.6;
    c.strokeStyle = g(0.3);
    c.stroke();
    c.beginPath();
    c.arc(46.5, 29.5, 4.6, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (0.3 + 0.6 * loop(t)));
    c.strokeStyle = g(1);
    c.stroke();
  },
  observe: (c, t) => {
    eye(c, 32, 20, 18, Math.sin(t * Math.PI * 2), t > 0.48 && t < 0.52 ? 0.1 : 1);
  },
  remember: (c, t) => {
    const nodes                             = [
      [32, 20, 4], [16, 10, 2.5], [48, 9, 2.5], [12, 30, 2.5], [50, 31, 2.5], [32, 4, 2], [26, 34, 2], [58, 19, 2], [6, 19, 2],
    ];
    c.strokeStyle = g(0.5);
    c.lineWidth = 0.8;
    nodes.slice(1).forEach(([x, y]) => {
      c.beginPath();
      c.moveTo(32, 20);
      c.lineTo(x, y);
      c.stroke();
    });
    const pulse = Math.floor(t * 8) + 1;
    nodes.forEach(([x, y, r], i) => {
      c.beginPath();
      c.arc(x, y, r, 0, Math.PI * 2);
      c.fillStyle = g(i === 0 || i === pulse ? 1 : 0.55);
      c.fill();
    });
  },
  anticipate: (c, t) => {
    const cx = 32, cy = 20;
    [17, 11, 5].forEach((r) => {
      c.beginPath();
      c.arc(cx, cy, r, 0, Math.PI * 2);
      c.lineWidth = 1.1;
      c.strokeStyle = g(0.62);
      c.stroke();
    });
    const a = t * Math.PI * 2 - Math.PI / 2 + 2.2;
    const grd = c.createConicGradient(a - 1.2, cx, cy);
    grd.addColorStop(0, g(0));
    grd.addColorStop(0.19, g(0.85));
    grd.addColorStop(0.2, g(0));
    c.fillStyle = grd;
    c.beginPath();
    c.arc(cx, cy, 17, 0, Math.PI * 2);
    c.fill();
    c.beginPath();
    c.arc(42, 12, 2.2, 0, Math.PI * 2);
    c.fillStyle = g(1);
    c.fill();
  },
  act: (c, t) => {
    screen(c, 6, 4, 26, 18);
    screen(c, 20, 12, 26, 18);
    screen(c, 34, 20, 24, 16);
    c.fillStyle = g(1);
    c.fillRect(24, 18, 2, 1);
    c.fillRect(27, 18, 8, 1);
    lines(c, 37, 25, 16, 3, 3, 0.6);
    cursor(c, 38 + loop(t) * 12, 24 + loop(t + 0.3) * 6, 0.8);
  },
  medpass: (c, t) => {
    // a capsule, and three doses that get ticked one after another
    c.save();
    c.translate(20, 20);
    c.rotate(-0.7);
    rrect(c, -15, -6.5, 30, 13, 6.5);
    c.fillStyle = g(0.22);
    c.fill();
    c.save();
    c.clip();
    c.fillStyle = g(0.85);
    c.fillRect(0, -7, 16, 14);
    c.restore();
    c.lineWidth = 1.2;
    c.strokeStyle = g(1);
    rrect(c, -15, -6.5, 30, 13, 6.5);
    c.stroke();
    c.restore();
    const done = Math.floor(t * 4);
    for (let i = 0; i < 3; i++) {
      const y = 8 + i * 9;
      rrect(c, 38, y, 6, 6, 1.2);
      c.fillStyle = g(i < done ? 1 : 0.15);
      c.fill();
      c.lineWidth = 1;
      c.strokeStyle = g(1);
      c.stroke();
      c.fillStyle = g(i < done ? 0.9 : 0.45);
      c.fillRect(47, y + 2, i === 1 ? 10 : 13, 2);
    }
  },
  verify: (c, t) => {
    c.beginPath();
    c.arc(32, 20, 15, 0, Math.PI * 2);
    c.fillStyle = g(0.2);
    c.fill();
    c.lineWidth = 1.2;
    c.strokeStyle = g(1);
    c.stroke();
    const k = Math.min(1, 0.35 + loop(t) * 0.9);
    c.lineWidth = 3;
    c.lineCap = "round";
    c.lineJoin = "round";
    c.beginPath();
    c.moveTo(24, 20);
    const p1 = [30, 26], p2 = [41, 13];
    if (k < 0.4) c.lineTo(24 + (p1[0] - 24) * (k / 0.4), 20 + (p1[1] - 20) * (k / 0.4));
    else {
      c.lineTo(p1[0], p1[1]);
      const q = (k - 0.4) / 0.6;
      c.lineTo(p1[0] + (p2[0] - p1[0]) * q, p1[1] + (p2[1] - p1[1]) * q);
    }
    c.stroke();
  },
};

function drawArt(name         , c                          , t        ) {
  ART[name](c, t);
}

window.drawArt=drawArt;window.ART_W=ART_W;window.ART_H=ART_H;
