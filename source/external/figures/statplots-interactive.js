/*
    statplots-interactive.js — draggable explorers, built on statplots.js
    Load AFTER statplots.js.

    These replace the print edition's "use a CAS calculator to construct a
    histogram with column width w and starting point s" and "use a CAS calculator
    to construct a boxplot" exercises. Rather than following calculator
    keystrokes, the student drags the parameter and watches the display respond —
    which is what those exercises were really about, and the thing neither a
    static page nor a calculator screenshot can show.

    Two explorers:
      histogramExplorer  — drag column width and starting point
      boxplotExplorer    — drag the fence multiplier and watch outliers appear

    Implementation note: JSXGraph cannot create and destroy elements as a slider
    moves, so a fixed maximum number of bars is created once with *functional*
    coordinates, and each bar hides itself when the current settings put it past
    the end of the data.
*/

(function (global) {
    'use strict';

    const S = global.StatPlots;
    if (!S) { throw new Error('statplots-interactive.js requires statplots.js'); }
    const C = S.colors;
    const MAX_BINS = 40;

    function makeBoard(id, bb) {
        return JXG.JSXGraph.initBoard(id, {
            boundingbox: bb, keepaspectratio: false, axis: false,
            showCopyright: false, showNavigation: false,
            pan: { enabled: false }, zoom: { enabled: false }
        });
    }

    function niceStep(maxVal, targetTicks) {
        const raw = maxVal / (targetTicks || 5);
        const mag = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10));
        const norm = raw / mag;
        return (norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 5 ? 5 : 10) * mag;
    }

    function fmt(v) {
        return Math.abs(v - Math.round(v)) < 1e-9
            ? String(Math.round(v)) : v.toFixed(1);
    }

    function rect(board, x0, x1, y0, y1, fill, edge) {
        return board.create('polygon',
            [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], {
                fillColor: fill, fillOpacity: 1,
                borders: { strokeColor: edge, strokeWidth: 1.5 },
                vertices: { visible: false, fixed: true },
                fixed: true, highlight: false
            });
    }

    // =======================================================================
    // histogramExplorer
    // cfg: {id, data, xLabel, yLabel, minW, maxW, startW, startS, minS, maxS,
    //       snapW, snapS}
    // =======================================================================
    function histogramExplorer(cfg) {
        const data = cfg.data.slice().sort(function (a, b) { return a - b; });
        const n = data.length;
        const dMin = data[0], dMax = data[n - 1];
        const range = dMax - dMin || 1;

        const minW = cfg.minW !== undefined ? cfg.minW : Math.max(range / 20, 0.5);
        const maxW = cfg.maxW !== undefined ? cfg.maxW : Math.max(range / 3, minW * 2);
        const w0 = cfg.startW !== undefined ? cfg.startW : (minW + maxW) / 2;
        const minS = cfg.minS !== undefined ? cfg.minS : dMin - maxW;
        const maxS = cfg.maxS !== undefined ? cfg.maxS : dMin;
        const s0 = cfg.startS !== undefined ? cfg.startS : dMin;

        const countIn = function (a, b) {
            let c = 0;
            for (let i = 0; i < n; i++) if (data[i] >= a && data[i] < b) c++;
            return c;
        };

        /* Worst-case tallest bar across the slider ranges, so the vertical scale
           can stay FIXED while the sliders move. A rescaling y-axis would hide
           the very effect being taught — bars must visibly grow as bins widen. */
        let tallest = 1;
        const probe = (maxS - minS) / 8 || 1;
        for (let s = minS; s <= maxS + 1e-9; s += probe) {
            for (let k = 0; k < MAX_BINS; k++) {
                const a = s + k * maxW;
                if (a > dMax) break;
                tallest = Math.max(tallest, countIn(a, a + maxW));
            }
        }
        const yStep = niceStep(tallest, 5);
        const yTop = Math.ceil(tallest / yStep) * yStep;

        const xLo = minS, xHi = dMax + maxW;
        const spanX = xHi - xLo;
        const H = 6, sc = H / yTop;
        const board = makeBoard(cfg.id,
            [xLo - spanX * 0.17, H + 3.6, xHi + spanX * 0.04, -H * 0.32]);

        // --- Controls (JSXGraph-native, so they stay part of the diagram) ----
        const wS = board.create('slider',
            [[xLo, H + 2.7], [xLo + spanX * 0.40, H + 2.7], [minW, w0, maxW]], {
                name: 'column width', snapWidth: cfg.snapW || minW, size: 5,
                strokeColor: C.boxEdge, fillColor: C.boxEdge
            });
        const sS = board.create('slider',
            [[xLo + spanX * 0.58, H + 2.7], [xHi, H + 2.7], [minS, s0, maxS]], {
                name: 'starting point', snapWidth: cfg.snapS || minW, size: 5,
                strokeColor: '#c62828', fillColor: '#c62828'
            });

        const width = function () { return wS.Value(); };
        const binLo = function (k) { return sS.Value() + k * width(); };
        const live = function (k) { return binLo(k) <= dMax; };

        // --- Bars -------------------------------------------------------------
        for (let k = 0; k < MAX_BINS; k++) {
            const a = function () { return binLo(k); };
            const b = function () { return binLo(k) + width(); };
            const h = function () { return countIn(binLo(k), binLo(k) + width()) * sc; };
            const p1 = board.create('point', [a, 0], { visible: false });
            const p2 = board.create('point', [b, 0], { visible: false });
            const p3 = board.create('point', [b, h], { visible: false });
            const p4 = board.create('point', [a, h], { visible: false });
            board.create('polygon', [p1, p2, p3, p4], {
                fillColor: C.bar, fillOpacity: 1,
                borders: { strokeColor: C.barEdge, strokeWidth: 1.5 },
                vertices: { visible: false }, highlight: false,
                visible: function () {
                    return live(k) && countIn(binLo(k), binLo(k) + width()) > 0;
                }
            });
            board.create('text', [a, -H * 0.06, function () { return fmt(binLo(k)); }], {
                anchorX: 'middle', anchorY: 'top', fontSize: 11, strokeColor: C.text,
                visible: function () { return live(k) && width() >= spanX / 26; }
            });
        }

        // --- Axes -------------------------------------------------------------
        board.create('segment', [[xLo, 0], [xHi, 0]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        board.create('segment', [[xLo, 0], [xLo, H]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        for (let v = 0; v <= yTop + 1e-9; v += yStep) {
            const y = v * sc;
            board.create('text', [xLo - spanX * 0.013, y, String(v)], {
                anchorX: 'right', anchorY: 'middle', fixed: true,
                fontSize: 12, strokeColor: C.text
            });
            if (v > 0) {
                board.create('segment', [[xLo, y], [xHi, y]], {
                    strokeColor: C.grid, strokeWidth: 1, fixed: true, highlight: false
                });
            }
        }
        board.create('text', [xLo - spanX * 0.11, H / 2, cfg.yLabel || 'Frequency'], {
            anchorX: 'middle', anchorY: 'middle', fixed: true, fontSize: 13,
            strokeColor: C.label,
            cssStyle: 'writing-mode:vertical-rl;transform:rotate(180deg)'
        });
        if (cfg.xLabel) {
            board.create('text', [(xLo + xHi) / 2, -H * 0.19, cfg.xLabel], {
                anchorX: 'middle', anchorY: 'top', fixed: true, fontSize: 13,
                strokeColor: C.label, cssStyle: 'font-style:italic'
            });
        }

        // --- Live readouts: exactly what the CAS exercises ask for ------------
        board.create('text', [xLo, H + 1.55, function () {
            let best = 0, bestK = 0;
            for (let k = 0; k < MAX_BINS && live(k); k++) {
                const c = countIn(binLo(k), binLo(k) + width());
                if (c > best) { best = c; bestK = k; }
            }
            return 'Modal interval: ' + fmt(binLo(bestK)) + ' to less than '
                 + fmt(binLo(bestK) + width()) + '  (frequency ' + best + ')';
        }], { anchorX: 'left', fontSize: 15, strokeColor: '#333' });

        board.create('text', [xLo, H + 0.75, function () {
            let bins = 0;
            for (let k = 0; k < MAX_BINS && live(k); k++) bins++;
            const wv = width();
            return n + ' values in ' + bins + ' intervals of width '
                 + (Math.abs(wv - Math.round(wv)) < 1e-9 ? Math.round(wv) : wv.toFixed(2));
        }], { anchorX: 'left', fontSize: 14, strokeColor: '#555' });

        return board;
    }

    // =======================================================================
    // boxplotExplorer
    // cfg: {id, data, xLabel, ticks}
    // The print edition states the 1.5 x IQR rule as a definition. Dragging the
    // multiplier shows why a given point is or is not called an outlier — and
    // that "outlier" is a convention, not a property of the data.
    // =======================================================================
    function medianOf(a) {
        const m = a.length;
        if (!m) return 0;
        return m % 2 ? a[(m - 1) / 2] : (a[m / 2 - 1] + a[m / 2]) / 2;
    }
    function r2(v) { return String(Math.round(v * 100) / 100); }

    function boxplotExplorer(cfg) {
        const data = cfg.data.slice().sort(function (a, b) { return a - b; });
        const n = data.length;
        const med = medianOf(data);
        const half = Math.floor(n / 2);
        const Q1 = medianOf(data.slice(0, half));
        const Q3 = medianOf(data.slice(n % 2 === 0 ? half : half + 1));
        const IQR = Q3 - Q1;

        const lo = data[0], hi = data[n - 1], span = (hi - lo) || 1;
        const board = makeBoard(cfg.id,
            [lo - span * 0.20, 3.9, hi + span * 0.12, -1.9]);

        const kS = board.create('slider',
            [[lo - span * 0.14, 3.3], [lo + span * 0.42, 3.3], [0.5, 1.5, 3.0]], {
                name: 'fence multiplier', snapWidth: 0.1, size: 5,
                strokeColor: '#c62828', fillColor: '#c62828'
            });
        const lowerF = function () { return Q1 - kS.Value() * IQR; };
        const upperF = function () { return Q3 + kS.Value() * IQR; };
        const isOut = function (v) { return v < lowerF() || v > upperF(); };

        // Whiskers stop at the extreme values that are NOT currently outliers.
        const whiskLo = function () {
            for (let i = 0; i < n; i++) if (!isOut(data[i])) return data[i];
            return data[0];
        };
        const whiskHi = function () {
            for (let i = n - 1; i >= 0; i--) if (!isOut(data[i])) return data[i];
            return data[n - 1];
        };
        const Y = 1.0, HH = 0.42;

        board.create('segment', [[whiskLo, Y], [Q1, Y]], {
            strokeColor: C.boxEdge, strokeWidth: 1.5, highlight: false
        });
        board.create('segment', [[Q3, Y], [whiskHi, Y]], {
            strokeColor: C.boxEdge, strokeWidth: 1.5, highlight: false
        });
        [whiskLo, whiskHi].forEach(function (fn) {
            board.create('segment', [[fn, Y - HH * 0.55], [fn, Y + HH * 0.55]], {
                strokeColor: C.boxEdge, strokeWidth: 1.5, highlight: false
            });
        });
        rect(board, Q1, Q3, Y - HH, Y + HH, C.box, C.boxEdge);
        board.create('segment', [[med, Y - HH], [med, Y + HH]], {
            strokeColor: C.boxEdge, strokeWidth: 2.5, fixed: true, highlight: false
        });

        [lowerF, upperF].forEach(function (fn) {
            board.create('segment', [[fn, Y - HH * 2.0], [fn, Y + HH * 2.0]], {
                strokeColor: '#c62828', strokeWidth: 1.5, dash: 2, highlight: false
            });
        });

        // Only values currently outside the fences are drawn individually.
        data.forEach(function (v) {
            board.create('point', [v, Y], {
                name: '', size: 2.6, face: 'o', fillColor: 'white',
                strokeColor: '#c62828', strokeWidth: 1.6,
                fixed: true, showInfobox: false, highlight: false,
                visible: function () { return isOut(v); }
            });
        });

        const ticks = cfg.ticks || (function () {
            const st = niceStep(hi - lo, 8), t = [];
            for (let v = Math.ceil(lo / st) * st; v <= hi + 1e-9; v += st) {
                t.push(Math.round(v * 1e6) / 1e6);
            }
            return t;
        })();
        board.create('segment', [[lo - span * 0.03, 0], [hi + span * 0.03, 0]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        ticks.forEach(function (v) {
            board.create('segment', [[v, 0], [v, -0.12]], {
                strokeColor: C.axis, strokeWidth: 1, fixed: true, highlight: false
            });
            board.create('text', [v, -0.22, String(v)], {
                anchorX: 'middle', anchorY: 'top', fixed: true,
                fontSize: 12, strokeColor: C.text
            });
        });
        if (cfg.xLabel) {
            board.create('text', [(lo + hi) / 2, -0.95, cfg.xLabel], {
                anchorX: 'middle', anchorY: 'top', fixed: true, fontSize: 13,
                strokeColor: C.label, cssStyle: 'font-style:italic'
            });
        }

        board.create('text', [lo - span * 0.18, 2.55,
            'Q1 = ' + r2(Q1) + ',  M = ' + r2(med) + ',  Q3 = ' + r2(Q3)
            + ',  IQR = ' + r2(IQR)], {
            anchorX: 'left', fixed: true, fontSize: 15, strokeColor: '#333'
        });
        board.create('text', [lo - span * 0.18, 2.0, function () {
            const outs = data.filter(isOut);
            return 'fences ' + r2(lowerF()) + ' and ' + r2(upperF()) + ':  '
                 + outs.length + (outs.length === 1 ? ' outlier' : ' outliers')
                 + (outs.length ? ' (' + outs.join(', ') + ')' : '');
        }], { anchorX: 'left', fontSize: 14, strokeColor: '#c62828' });

        return board;
    }

    S.histogramExplorer = histogramExplorer;
    S.boxplotExplorer = boxplotExplorer;
})(typeof window !== 'undefined' ? window : globalThis);
