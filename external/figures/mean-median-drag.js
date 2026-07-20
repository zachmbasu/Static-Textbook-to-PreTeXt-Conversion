/*
    2E — mean vs median, live
    Nine data points sit as draggable gliders on a number line. The triangle
    tracks the mean, the bar tracks the median, and both readouts update as any
    point moves. The intended experiment: drag the largest point far to the
    right and watch the mean chase it while the median barely moves — the whole
    argument for preferring the median on skewed data, made kinetic.
*/

JXG.Options.text.useMathJax = true;
JXG.Options.text.fontSize = 18;

const board = JXG.JSXGraph.initBoard('jsx-mean-median-drag', {
    boundingbox: [-2.5, 4.2, 42.5, -3.4],
    keepaspectratio: false,
    axis: false,
    showCopyright: false,
    showNavigation: false,
    pan: { enabled: false }, zoom: { enabled: false }
});

// --- Parameters -------------------------------------------------------------
const X0 = 0, X1 = 40;         // number-line span
const Y = 0;                   // line height
const START = [4, 6, 7, 8, 10, 11, 12, 13, 26];

// --- Construction (free -> derived) -----------------------------------------
board.create('segment', [[X0, Y], [X1, Y]], {
    strokeColor: '#222', strokeWidth: 2, fixed: true, highlight: false,
    lastArrow: { type: 2, size: 6 }
});
for (let v = X0; v <= X1; v += 5) {
    board.create('segment', [[v, Y - 0.18], [v, Y + 0.18]], {
        strokeColor: '#222', strokeWidth: 1.2, fixed: true, highlight: false
    });
    board.create('text', [v, Y - 0.45, String(v)], {
        anchorX: 'middle', anchorY: 'top', fixed: true,
        fontSize: 13, strokeColor: '#444'
    });
}

// FREE — the data points, constrained to the line.
const track = board.create('segment', [[X0, Y + 0.85], [X1, Y + 0.85]], {
    visible: false
});
const pts = START.map(function (v) {
    return board.create('glider', [v, Y + 0.85, track], {
        name: '', size: 5, strokeColor: '#1565c0', fillColor: '#1565c0',
        showInfobox: false
    });
});

const values = function () {
    return pts.map(function (p) { return p.X(); })
              .sort(function (a, b) { return a - b; });
};
const mean = function () {
    const v = values();
    return v.reduce(function (s, x) { return s + x; }, 0) / v.length;
};
const median = function () {
    const v = values();                 // n = 9, odd: the 5th ordered value
    return v[(v.length - 1) / 2];
};

// --- Decorations: the two markers ------------------------------------------
// Mean: a red triangle "balancing" under the line (the mean is the balance
// point of the data).
board.create('point', [mean, Y - 1.15], {
    name: '', face: '^', size: 6,
    strokeColor: '#c62828', fillColor: '#c62828',
    fixed: true, showInfobox: false, highlight: false
});
board.create('segment', [[mean, Y - 1.0], [mean, Y + 0.4]], {
    strokeColor: '#c62828', strokeWidth: 1.5, dash: 2, highlight: false
});

// Median: a green bar through the line.
board.create('segment', [[median, Y - 0.6], [median, Y + 1.5]], {
    strokeColor: '#2e7d32', strokeWidth: 3, highlight: false
});

// --- Dynamic readouts -------------------------------------------------------
board.create('text', [X0, 3.4, function () {
    return '\(\bar{x} = ' + mean().toFixed(2) + '\)';
}], { anchorX: 'left', fontSize: 20, strokeColor: '#c62828' });

board.create('text', [X0 + 12, 3.4, function () {
    return '\(M = ' + median().toFixed(1) + '\)';
}], { anchorX: 'left', fontSize: 20, strokeColor: '#2e7d32' });

board.create('text', [X0, 2.5, function () {
    const gap = Math.abs(mean() - median());
    return gap < 1.2
        ? 'Mean and median agree closely: the data is roughly symmetric.'
        : 'The mean has been pulled ' + (mean() > median() ? 'right' : 'left')
          + ' of the median: the tail is dragging it.';
}], { anchorX: 'left', fontSize: 15, strokeColor: '#555' });

board.create('text', [X0, -2.6,
    'Drag any point. Try pulling the largest value far to the right: the red '
    + 'triangle (mean) chases it; the green bar (median) stays put.'], {
    anchorX: 'left', fixed: true, fontSize: 14, strokeColor: '#777'
});
