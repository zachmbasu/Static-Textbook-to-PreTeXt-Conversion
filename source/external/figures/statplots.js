/*
    statplots.js — a small JSXGraph 1.8.0 library of statistical displays
    for Chapter 2 (Investigating and comparing data distributions).

    Chapter 2 of the print edition contains around thirty charts: bar charts,
    percentage bar charts, histograms, dot plots, stem plots, boxplots (with and
    without outliers), parallel boxplots, back-to-back stem plots, and the
    68-95-99.7 normal curves. Hand-writing thirty separate figures would repeat
    the same axis, bar and label code thirty times, so each display type is
    written once here and each figure file becomes a few lines of data plus a
    call.

    Every builder returns the objects it created so a figure can decorate or
    animate them, and every builder computes its own bounding box from the data
    so figures do not have to be hand-tuned.

    House style follows references/style-and-idioms.md: no HTML chrome, labels
    placed clear of the geometry, live values as dynamic MathJax text.
*/

(function (global) {
    'use strict';

    // --- Palette (matches the print edition's plot colours) -----------------
    const C = {
        bar: '#f5d76e',          // the book's pale-yellow bars
        barEdge: '#8a6d1f',
        box: '#7ea6d8',          // the book's blue boxplot fill
        boxEdge: '#2c5c8f',
        dot: '#2c5c8f',
        axis: '#333',
        grid: '#d6e4f0',
        text: '#333',
        label: '#1a4a73',
        outlier: '#2c5c8f',
        alt: '#b8d4a8'
    };

    function makeBoard(id, bb, opts) {
        return JXG.JSXGraph.initBoard(id, Object.assign({
            boundingbox: bb,
            keepaspectratio: false,
            axis: false,
            showCopyright: false,
            showNavigation: false,
            pan: { enabled: false },
            zoom: { enabled: false }
        }, opts || {}));
    }

    /* Draw a horizontal axis with ticks and numeric labels.
       `vals` are the positions to tick; `fmt` renders each label. */
    function xAxis(board, x0, x1, y, vals, fmt, labelText) {
        board.create('segment', [[x0, y], [x1, y]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        (vals || []).forEach(function (v) {
            board.create('segment', [[v, y], [v, y - 0.12]], {
                strokeColor: C.axis, strokeWidth: 1, fixed: true, highlight: false
            });
            board.create('text', [v, y - 0.22, (fmt || String)(v)], {
                anchorX: 'middle', anchorY: 'top', fixed: true,
                fontSize: 13, strokeColor: C.text
            });
        });
        if (labelText) {
            board.create('text', [(x0 + x1) / 2, y - 0.75, labelText], {
                anchorX: 'middle', anchorY: 'top', fixed: true,
                fontSize: 14, strokeColor: C.label, cssStyle: 'font-style:italic'
            });
        }
    }

    /* Vertical axis with ticks, labels and optional horizontal gridlines. */
    function yAxis(board, x, y0, y1, step, labelText, gridTo) {
        board.create('segment', [[x, y0], [x, y1]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        for (let v = y0; v <= y1 + 1e-9; v += step) {
            const vv = Math.round(v * 1e6) / 1e6;
            board.create('text', [x - 0.15, vv, String(vv)], {
                anchorX: 'right', anchorY: 'middle', fixed: true,
                fontSize: 13, strokeColor: C.text
            });
            if (gridTo !== undefined && vv > y0) {
                board.create('segment', [[x, vv], [gridTo, vv]], {
                    strokeColor: C.grid, strokeWidth: 1, fixed: true, highlight: false
                });
            }
        }
        if (labelText) {
            board.create('text', [x - 1.0, (y0 + y1) / 2, labelText], {
                anchorX: 'middle', anchorY: 'middle', fixed: true,
                fontSize: 14, strokeColor: C.label, rotate: 90,
                cssStyle: 'writing-mode:vertical-rl;transform:rotate(180deg)'
            });
        }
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

    function niceStep(maxVal, targetTicks) {
        const raw = maxVal / (targetTicks || 5);
        const mag = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10));
        const norm = raw / mag;
        const step = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 5 ? 5 : 10;
        return step * mag;
    }

    // =======================================================================
    // Bar chart (categorical). cfg: {id, categories, values, yLabel, xLabel,
    //                               percent, gap}
    // Bars are drawn with gaps, because the categories are separate.
    // =======================================================================
    function barChart(cfg) {
        const cats = cfg.categories, vals = cfg.values;
        const n = cats.length;
        const maxV = Math.max.apply(null, vals);
        const step = cfg.yStep || niceStep(maxV, 5);
        const top = Math.ceil(maxV / step) * step;
        const gap = cfg.gap === undefined ? 0.35 : cfg.gap;
        const H = 6;                       // board height for the value axis
        const sc = H / top;                // value -> board units
        const board = makeBoard(cfg.id, [-2.2, H + 1.2, n + 0.4, -2.0]);

        for (let i = 0; i < n; i++) {
            rect(board, i + gap / 2, i + 1 - gap / 2, 0, vals[i] * sc, C.bar, C.barEdge);
            board.create('text', [i + 0.5, -0.22, cats[i]], {
                anchorX: 'middle', anchorY: 'top', fixed: true,
                fontSize: 13, strokeColor: C.text
            });
        }
        board.create('segment', [[0, 0], [n, 0]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        // value axis, drawn in data units then scaled
        board.create('segment', [[0, 0], [0, H]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        for (let v = 0; v <= top + 1e-9; v += step) {
            const y = v * sc;
            board.create('text', [-0.12, y, String(Math.round(v * 100) / 100)], {
                anchorX: 'right', anchorY: 'middle', fixed: true,
                fontSize: 13, strokeColor: C.text
            });
            if (v > 0) {
                board.create('segment', [[0, y], [n, y]], {
                    strokeColor: C.grid, strokeWidth: 1, fixed: true, highlight: false
                });
            }
        }
        if (cfg.yLabel) {
            board.create('text', [-1.5, H / 2, cfg.yLabel], {
                anchorX: 'middle', anchorY: 'middle', fixed: true, fontSize: 14,
                strokeColor: C.label,
                cssStyle: 'writing-mode:vertical-rl;transform:rotate(180deg)'
            });
        }
        if (cfg.xLabel) {
            board.create('text', [n / 2, -1.15, cfg.xLabel], {
                anchorX: 'middle', anchorY: 'top', fixed: true, fontSize: 14,
                strokeColor: C.label, cssStyle: 'font-style:italic'
            });
        }
        return board;
    }

    // =======================================================================
    // Histogram. cfg: {id, start, width, freqs, xLabel, yLabel, discrete}
    // For grouped data the columns touch; for ungrouped discrete data the
    // column is centred on the data value (the book's convention).
    // =======================================================================
    function histogram(cfg) {
        const f = cfg.freqs, n = f.length, w = cfg.width;
        const x0 = cfg.start;
        const maxV = Math.max.apply(null, f);
        const step = cfg.yStep || niceStep(maxV, 5);
        const top = Math.ceil(maxV / step) * step;
        const xEnd = x0 + n * w;
        const spanX = xEnd - x0;
        const H = 6, sc = H / top;
        const padL = spanX * 0.18, padR = spanX * 0.06;
        const board = makeBoard(cfg.id,
            [x0 - padL, H + 1.2, xEnd + padR, -0.22 * H - 1.4]);

        for (let i = 0; i < n; i++) {
            if (f[i] <= 0) continue;
            const a = cfg.discrete ? x0 + i * w - w / 2 : x0 + i * w;
            rect(board, a, a + w, 0, f[i] * sc, C.bar, C.barEdge);
        }
        // axes
        const ticks = [];
        for (let i = 0; i <= n; i++) ticks.push(x0 + i * w);
        board.create('segment', [[x0 - w * 0.15, 0], [xEnd + w * 0.1, 0]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        ticks.forEach(function (t) {
            board.create('segment', [[t, 0], [t, -H * 0.02]], {
                strokeColor: C.axis, strokeWidth: 1, fixed: true, highlight: false
            });
            board.create('text', [t, -H * 0.045, String(Math.round(t * 1000) / 1000)], {
                anchorX: 'middle', anchorY: 'top', fixed: true,
                fontSize: 12, strokeColor: C.text
            });
        });
        board.create('segment', [[x0 - w * 0.15, 0], [x0 - w * 0.15, H]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        for (let v = 0; v <= top + 1e-9; v += step) {
            const y = v * sc;
            board.create('text', [x0 - w * 0.25, y, String(Math.round(v * 100) / 100)], {
                anchorX: 'right', anchorY: 'middle', fixed: true,
                fontSize: 12, strokeColor: C.text
            });
            if (v > 0) {
                board.create('segment', [[x0 - w * 0.15, y], [xEnd + w * 0.1, y]], {
                    strokeColor: C.grid, strokeWidth: 1, fixed: true, highlight: false
                });
            }
        }
        if (cfg.yLabel) {
            board.create('text', [x0 - padL * 0.72, H / 2, cfg.yLabel], {
                anchorX: 'middle', anchorY: 'middle', fixed: true, fontSize: 13,
                strokeColor: C.label,
                cssStyle: 'writing-mode:vertical-rl;transform:rotate(180deg)'
            });
        }
        if (cfg.xLabel) {
            board.create('text', [(x0 + xEnd) / 2, -H * 0.16, cfg.xLabel], {
                anchorX: 'middle', anchorY: 'top', fixed: true, fontSize: 13,
                strokeColor: C.label, cssStyle: 'font-style:italic'
            });
        }
        return board;
    }

    // =======================================================================
    // Dot plot. cfg: {id, data, xLabel, min, max}
    // Equal values stack, which is what makes the shape readable.
    // =======================================================================
    function dotPlot(cfg) {
        const data = cfg.data.slice().sort(function (a, b) { return a - b; });
        const lo = cfg.min !== undefined ? cfg.min : data[0];
        const hi = cfg.max !== undefined ? cfg.max : data[data.length - 1];
        const counts = {};
        let tallest = 0;
        data.forEach(function (v) {
            counts[v] = (counts[v] || 0) + 1;
            tallest = Math.max(tallest, counts[v]);
        });
        const span = Math.max(hi - lo, 1);
        const dy = span / 22;                       // vertical dot spacing
        const height = (tallest + 2) * dy;
        const board = makeBoard(cfg.id,
            [lo - span * 0.10, height, hi + span * 0.10, -height * 0.55]);

        xAxis(board, lo - span * 0.05, hi + span * 0.05, 0,
            (function () {
                const t = [];
                for (let v = Math.ceil(lo); v <= hi; v++) t.push(v);
                return t.length <= 25 ? t : null;
            })() || [lo, hi],
            String, cfg.xLabel);

        const seen = {};
        data.forEach(function (v) {
            seen[v] = (seen[v] || 0) + 1;
            board.create('point', [v, seen[v] * dy], {
                name: '', size: 2.5, fixed: true,
                strokeColor: C.dot, fillColor: C.dot,
                showInfobox: false, highlight: false
            });
        });
        return board;
    }

    // =======================================================================
    // Boxplot. cfg: {id, min,q1,med,q3,max, outliers, xLabel, from, to, y}
    // Whiskers stop at the extreme non-outlying values; outliers are drawn
    // individually, which is the book's "boxplot with outliers".
    // =======================================================================
    function boxPlot(cfg) {
        const out = cfg.outliers || [];
        const lo = cfg.from !== undefined ? cfg.from
            : Math.min(cfg.min, out.length ? Math.min.apply(null, out) : cfg.min);
        const hi = cfg.to !== undefined ? cfg.to
            : Math.max(cfg.max, out.length ? Math.max.apply(null, out) : cfg.max);
        const span = hi - lo;
        const board = makeBoard(cfg.id, [lo - span * 0.08, 2.4, hi + span * 0.08, -1.5]);
        drawBox(board, cfg, 1.0, 0.5);
        const ticks = cfg.ticks || defaultTicks(lo, hi);
        xAxis(board, lo, hi, 0, ticks, String, cfg.xLabel);
        return board;
    }

    function defaultTicks(lo, hi) {
        const step = niceStep(hi - lo, 8);
        const t = [];
        for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-9; v += step) {
            t.push(Math.round(v * 1e6) / 1e6);
        }
        return t;
    }

    /* Draw one box-and-whisker at height `y` with half-height `h`. */
    function drawBox(board, s, y, h) {
        const out = s.outliers || [];
        board.create('segment', [[s.min, y], [s.q1, y]], {
            strokeColor: C.boxEdge, strokeWidth: 1.5, fixed: true, highlight: false
        });
        board.create('segment', [[s.q3, y], [s.max, y]], {
            strokeColor: C.boxEdge, strokeWidth: 1.5, fixed: true, highlight: false
        });
        [s.min, s.max].forEach(function (x) {
            board.create('segment', [[x, y - h * 0.55], [x, y + h * 0.55]], {
                strokeColor: C.boxEdge, strokeWidth: 1.5, fixed: true, highlight: false
            });
        });
        rect(board, s.q1, s.q3, y - h, y + h, s.fill || C.box, C.boxEdge);
        board.create('segment', [[s.med, y - h], [s.med, y + h]], {
            strokeColor: C.boxEdge, strokeWidth: 2.5, fixed: true, highlight: false
        });
        out.forEach(function (o) {
            board.create('point', [o, y], {
                name: '', size: 2.5, face: 'o', fixed: true,
                strokeColor: C.outlier, fillColor: 'white', strokeWidth: 1.5,
                showInfobox: false, highlight: false
            });
        });
    }

    // =======================================================================
    // Parallel boxplots. cfg: {id, groups:[{label,min,q1,med,q3,max,outliers}],
    //                          xLabel, from, to}
    // =======================================================================
    function parallelBoxplots(cfg) {
        const gs = cfg.groups;
        let lo = cfg.from, hi = cfg.to;
        if (lo === undefined || hi === undefined) {
            const all = [];
            gs.forEach(function (g) {
                all.push(g.min, g.max);
                (g.outliers || []).forEach(function (o) { all.push(o); });
            });
            lo = (lo === undefined) ? Math.min.apply(null, all) : lo;
            hi = (hi === undefined) ? Math.max.apply(null, all) : hi;
        }
        const span = hi - lo;
        const rowH = 1.6;
        const topY = gs.length * rowH;
        const board = makeBoard(cfg.id,
            [lo - span * 0.26, topY + 0.6, hi + span * 0.08, -span * 0.0 - 1.6]);

        gs.forEach(function (g, i) {
            const y = topY - i * rowH - rowH * 0.5;
            drawBox(board, g, y, 0.42);
            board.create('text', [lo - span * 0.04, y, g.label], {
                anchorX: 'right', anchorY: 'middle', fixed: true,
                fontSize: 13, strokeColor: C.label
            });
        });
        const ticks = cfg.ticks || defaultTicks(lo, hi);
        xAxis(board, lo, hi, 0, ticks, String, cfg.xLabel);
        return board;
    }

    // =======================================================================
    // Stem plot. cfg: {id, stems:[{stem, leaves:[...]}], keyText, title}
    // Rendered as text rows with a rule, matching the printed layout.
    // =======================================================================
    function stemPlot(cfg) {
        const rows = cfg.stems;
        const n = rows.length;
        const widest = Math.max.apply(null,
            rows.map(function (r) { return r.leaves.length; })) || 1;
        const board = makeBoard(cfg.id,
            [-2.6, n + 2.0, Math.max(widest * 0.62 + 1.6, 6), -0.8]);

        if (cfg.title) {
            board.create('text', [-2.3, n + 1.5, cfg.title], {
                anchorX: 'left', fixed: true, fontSize: 15, strokeColor: C.label,
                cssStyle: 'font-style:italic'
            });
        }
        if (cfg.keyText) {
            board.create('text', [Math.max(widest * 0.62 + 1.4, 5.6), n + 1.5, cfg.keyText], {
                anchorX: 'right', fixed: true, fontSize: 13, strokeColor: C.text
            });
        }
        board.create('segment', [[0, 0.4], [0, n + 0.6]], {
            strokeColor: C.boxEdge, strokeWidth: 2, fixed: true, highlight: false
        });
        rows.forEach(function (r, i) {
            const y = n - i;
            board.create('text', [-0.3, y, String(r.stem)], {
                anchorX: 'right', anchorY: 'middle', fixed: true,
                fontSize: 15, strokeColor: C.label
            });
            r.leaves.forEach(function (leaf, j) {
                board.create('text', [0.35 + j * 0.62, y, String(leaf)], {
                    anchorX: 'middle', anchorY: 'middle', fixed: true,
                    fontSize: 15, strokeColor: C.label
                });
            });
        });
        return board;
    }

    // =======================================================================
    // Back-to-back stem plot.
    // cfg: {id, stems:[{stem,left:[],right:[]}], leftTitle, rightTitle,
    //       leftKey, rightKey, title}
    // Left leaves read outward from the stem, which is the printed convention.
    // =======================================================================
    function backToBackStem(cfg) {
        const rows = cfg.stems, n = rows.length;
        const wl = Math.max.apply(null, rows.map(function (r) { return r.left.length; })) || 1;
        const wr = Math.max.apply(null, rows.map(function (r) { return r.right.length; })) || 1;
        const left = -(wl * 0.62 + 1.4), right = wr * 0.62 + 1.4;
        const board = makeBoard(cfg.id, [left - 1.6, n + 2.6, right + 1.6, -0.8]);

        if (cfg.title) {
            board.create('text', [0, n + 2.2, cfg.title], {
                anchorX: 'middle', fixed: true, fontSize: 15, strokeColor: C.label,
                cssStyle: 'font-style:italic'
            });
        }
        if (cfg.leftTitle) {
            board.create('text', [left * 0.5, n + 1.6, cfg.leftTitle], {
                anchorX: 'middle', fixed: true, fontSize: 14, strokeColor: C.label
            });
        }
        if (cfg.rightTitle) {
            board.create('text', [right * 0.5, n + 1.6, cfg.rightTitle], {
                anchorX: 'middle', fixed: true, fontSize: 14, strokeColor: C.label
            });
        }
        if (cfg.leftKey) {
            board.create('text', [left - 1.4, n + 1.0, cfg.leftKey], {
                anchorX: 'left', fixed: true, fontSize: 12, strokeColor: C.text
            });
        }
        if (cfg.rightKey) {
            board.create('text', [right + 1.4, n + 1.0, cfg.rightKey], {
                anchorX: 'right', fixed: true, fontSize: 12, strokeColor: C.text
            });
        }
        [-0.45, 0.45].forEach(function (x) {
            board.create('segment', [[x, 0.4], [x, n + 0.6]], {
                strokeColor: C.boxEdge, strokeWidth: 2, fixed: true, highlight: false
            });
        });
        rows.forEach(function (r, i) {
            const y = n - i;
            board.create('text', [0, y, String(r.stem)], {
                anchorX: 'middle', anchorY: 'middle', fixed: true,
                fontSize: 15, strokeColor: C.label
            });
            r.left.forEach(function (leaf, j) {
                board.create('text', [-0.95 - j * 0.62, y, String(leaf)], {
                    anchorX: 'middle', anchorY: 'middle', fixed: true,
                    fontSize: 15, strokeColor: C.label
                });
            });
            r.right.forEach(function (leaf, j) {
                board.create('text', [0.95 + j * 0.62, y, String(leaf)], {
                    anchorX: 'middle', anchorY: 'middle', fixed: true,
                    fontSize: 15, strokeColor: C.label
                });
            });
        });
        return board;
    }

    // =======================================================================
    // Normal curve with a shaded central band, for the 68-95-99.7% rule.
    // cfg: {id, mean, sd, sds, pctLabel, tailLabel, xTickLabels}
    // =======================================================================
    function normalCurve(cfg) {
        const mu = cfg.mean === undefined ? 0 : cfg.mean;
        const sd = cfg.sd === undefined ? 1 : cfg.sd;
        const k = cfg.sds || 1;
        const lo = mu - 4 * sd, hi = mu + 4 * sd;
        const board = makeBoard(cfg.id, [lo - sd * 0.3, 1.28, hi + sd * 0.3, -0.55]);
        const f = function (x) {
            return Math.exp(-0.5 * Math.pow((x - mu) / sd, 2));
        };
        // shaded central band
        board.create('curve', [
            function (t) { return t; }, f, mu - k * sd, mu + k * sd
        ], {
            strokeWidth: 0, fillColor: C.bar, fillOpacity: 0.85,
            withLabel: false, fixed: true, highlight: false
        });
        board.create('curve', [
            [mu - k * sd, mu - k * sd, mu + k * sd, mu + k * sd],
            [0, f(mu - k * sd), f(mu + k * sd), 0]
        ], {
            strokeWidth: 0, fillColor: C.bar, fillOpacity: 0.85,
            fixed: true, highlight: false
        });
        board.create('functiongraph', [f, lo, hi], {
            strokeColor: '#c0392b', strokeWidth: 2.5, fixed: true, highlight: false
        });
        board.create('segment', [[lo, 0], [hi, 0]], {
            strokeColor: C.axis, strokeWidth: 1.5, fixed: true, highlight: false
        });
        [-k, k].forEach(function (s) {
            const x = mu + s * sd;
            board.create('segment', [[x, 0], [x, f(x)]], {
                strokeColor: C.boxEdge, strokeWidth: 1.5, dash: 2,
                fixed: true, highlight: false
            });
        });
        if (cfg.pctLabel) {
            board.create('text', [mu, f(mu) * 0.45, cfg.pctLabel], {
                anchorX: 'middle', fixed: true, fontSize: 16, strokeColor: '#333'
            });
        }
        const labs = cfg.xTickLabels || [
            'mean − ' + k + ' SD', 'mean', 'mean + ' + k + ' SD'
        ];
        [[mu - k * sd, labs[0]], [mu, labs[1]], [mu + k * sd, labs[2]]]
            .forEach(function (p) {
                board.create('text', [p[0], -0.10, p[1]], {
                    anchorX: 'middle', anchorY: 'top', fixed: true,
                    fontSize: 13, strokeColor: C.text
                });
            });
        return board;
    }

    global.StatPlots = {
        barChart: barChart,
        histogram: histogram,
        dotPlot: dotPlot,
        boxPlot: boxPlot,
        parallelBoxplots: parallelBoxplots,
        stemPlot: stemPlot,
        backToBackStem: backToBackStem,
        normalCurve: normalCurve,
        colors: C
    };
})(typeof window !== 'undefined' ? window : globalThis);
