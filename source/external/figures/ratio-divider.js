/*
    Dividing a quantity in a given ratio — a parts model
    Three sliders set the ratio a : b : c and a fourth sets the total. The bar is
    cut into a+b+c equal parts and colour-grouped into the three shares.
    The point to notice: every part has the same size, so you find one part first
    (total divided by the number of parts) and then multiply by each ratio term.
    Setting c to 0 turns it into a two-term ratio.
*/

JXG.Options.text.useMathJax = true;
JXG.Options.text.fontSize = 18;

const board = JXG.JSXGraph.initBoard('jsx-ratio-divider', {
    boundingbox: [-1.6, 5.4, 11.6, -3.4],
    keepaspectratio: false,
    axis: false,
    showCopyright: false,
    showNavigation: false
});

// --- Parameters -------------------------------------------------------------
const BAR_LEFT = 0;
const BAR_RIGHT = 10;
const BAR_BOTTOM = 0;
const BAR_TOP = 1.3;

const SHARE_COLOURS = ['#ef6c00', '#2e7d32', '#1565c0'];
const SHARE_FILLS = ['#ffb74d', '#81c784', '#90caf9'];

// --- Construction (free -> constrained -> derived) --------------------------

const a = board.create('slider', [[0, 4.9], [3, 4.9], [1, 3, 8]], {
    name: 'a', snapWidth: 1, size: 4,
    strokeColor: SHARE_COLOURS[0], fillColor: SHARE_COLOURS[0]
});
const b = board.create('slider', [[4, 4.9], [7, 4.9], [1, 2, 8]], {
    name: 'b', snapWidth: 1, size: 4,
    strokeColor: SHARE_COLOURS[1], fillColor: SHARE_COLOURS[1]
});
const c = board.create('slider', [[8, 4.9], [11, 4.9], [0, 1, 8]], {
    name: 'c', snapWidth: 1, size: 4,
    strokeColor: SHARE_COLOURS[2], fillColor: SHARE_COLOURS[2]
});
const T = board.create('slider', [[0, 3.9], [7, 3.9], [12, 360, 1200]], {
    name: 'total \\($\\)', snapWidth: 12, size: 5,
    strokeColor: '#222', fillColor: '#222'
});

// Derived quantities. Everything below is a function of these, so the whole
// figure recomputes the moment any slider moves.
const terms = () => [a.Value(), b.Value(), c.Value()];
const parts = () => terms().reduce((s, t) => s + t, 0);
const partWidth = () => (BAR_RIGHT - BAR_LEFT) / parts();
const onePart = () => T.Value() / parts();

// The three share blocks. Each is drawn from its cumulative start to its end,
// both computed live from the sliders.
const cumulativeBefore = (i) => terms().slice(0, i).reduce((s, t) => s + t, 0);

for (let i = 0; i < 3; i++) {
    const x0 = () => BAR_LEFT + cumulativeBefore(i) * partWidth();
    const x1 = () => BAR_LEFT + (cumulativeBefore(i) + terms()[i]) * partWidth();

    const p1 = board.create('point', [x0, BAR_BOTTOM], { visible: false });
    const p2 = board.create('point', [x1, BAR_BOTTOM], { visible: false });
    const p3 = board.create('point', [x1, BAR_TOP], { visible: false });
    const p4 = board.create('point', [x0, BAR_TOP], { visible: false });

    board.create('polygon', [p1, p2, p3, p4], {
        fillColor: SHARE_FILLS[i], fillOpacity: 0.85,
        borders: { strokeColor: SHARE_COLOURS[i], strokeWidth: 2 },
        vertices: { visible: false },
        highlight: false
    });

    // Each share's value, centred in its own block and hidden when the term is 0.
    board.create('text', [
        () => (x0() + x1()) / 2,
        BAR_TOP + 0.3,
        () => terms()[i] === 0 ? '' :
            '\\(\\$' + (terms()[i] * onePart()).toFixed(2) + '\\)'
    ], { anchorX: 'middle', fontSize: 16, strokeColor: SHARE_COLOURS[i] });
}

// --- Decorations ------------------------------------------------------------
// Divider lines between individual parts, so the equal-parts idea is visible
// rather than asserted. Drawn for the largest possible number of parts and
// hidden when the current ratio needs fewer.
const MAX_PARTS = 24;
for (let k = 1; k < MAX_PARTS; k++) {
    board.create('segment', [
        [() => BAR_LEFT + k * partWidth(), BAR_BOTTOM],
        [() => BAR_LEFT + k * partWidth(), BAR_TOP]
    ], {
        strokeColor: '#ffffff', strokeWidth: 1.5,
        visible: () => k < parts(),
        fixed: true, highlight: false
    });
}

// --- Dynamic readouts -------------------------------------------------------

board.create('text', [-1.4, -0.9, () => {
    const t = terms();
    const label = c.Value() === 0
        ? t[0] + ' : ' + t[1]
        : t[0] + ' : ' + t[1] + ' : ' + t[2];
    return '\\(\\text{Ratio } ' + label + '\\quad\\Rightarrow\\quad ' +
           parts() + '\\text{ equal parts}\\)';
}], { anchorX: 'left', fontSize: 18 });

board.create('text', [-1.4, -1.8, () =>
    '\\(\\text{One part} = \\$' + T.Value().toFixed(0) + ' \\div ' + parts() +
    ' = \\$' + onePart().toFixed(2) + '\\)'
], { anchorX: 'left', fontSize: 18 });

board.create('text', [-1.4, -2.7, () => {
    const t = terms();
    const shares = t.filter(x => x > 0)
        .map(x => '\\$' + (x * onePart()).toFixed(2));
    return '\\(\\text{Shares: } ' + shares.join(',\\; ') +
           '\\quad(\\text{total } \\$' + T.Value().toFixed(2) + ')\\)';
}], { anchorX: 'left', fontSize: 16, strokeColor: '#555' });
