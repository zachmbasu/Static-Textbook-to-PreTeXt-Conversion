/*
    Percentage of a quantity — a bar model
    Drag the red handle to set the percentage, and use the slider to set the whole
    amount. The shaded part of the bar is the percentage; the readout shows the
    same calculation written as a fraction out of 100 times the quantity.
    The point to notice: the percentage is a fixed *proportion* of the bar, but the
    dollar value it stands for changes as soon as the whole amount changes.
*/

JXG.Options.text.useMathJax = true;
JXG.Options.text.fontSize = 18;

const board = JXG.JSXGraph.initBoard('jsx-percentage-bar', {
    boundingbox: [-1.4, 4.2, 11.4, -2.6],
    keepaspectratio: false,
    axis: false,
    showCopyright: false,
    showNavigation: false
});

// --- Parameters -------------------------------------------------------------
const BAR_LEFT = 0;
const BAR_RIGHT = 10;      // the full bar is 100%
const BAR_BOTTOM = 0;
const BAR_TOP = 1.4;
const START_PC = 30;

// --- Construction (free -> constrained -> derived) --------------------------

// The whole quantity. A slider, because it is a single number.
const W = board.create('slider', [[0, 3.6], [5, 3.6], [10, 90, 500]], {
    name: 'whole amount \\($\\)',
    snapWidth: 5, size: 5,
    strokeColor: '#1565c0', fillColor: '#1565c0'
});

// The baseline the handle slides along: this is what makes the percentage
// draggable rather than typed.
const track = board.create('segment', [[BAR_LEFT, BAR_BOTTOM], [BAR_RIGHT, BAR_BOTTOM]], {
    visible: false
});

// FREE (constrained to the bar) — the handle sets the percentage.
const H = board.create('glider', [BAR_LEFT + START_PC / 10, BAR_BOTTOM, track], {
    name: '', size: 6,
    strokeColor: '#c62828', fillColor: '#c62828',
    showInfobox: false
});

// Derived: the percentage the handle currently marks.
const pc = () => (H.X() - BAR_LEFT) / (BAR_RIGHT - BAR_LEFT) * 100;

// The shaded part of the bar. Corner points are functions, so the shading
// tracks the handle instead of freezing at its starting position.
const s1 = board.create('point', [BAR_LEFT, BAR_BOTTOM], { visible: false, fixed: true });
const s2 = board.create('point', [() => H.X(), BAR_BOTTOM], { visible: false });
const s3 = board.create('point', [() => H.X(), BAR_TOP], { visible: false });
const s4 = board.create('point', [BAR_LEFT, BAR_TOP], { visible: false });

board.create('polygon', [s1, s2, s3, s4], {
    fillColor: '#ffb74d', fillOpacity: 0.75,
    borders: { strokeColor: '#ef6c00', strokeWidth: 1 },
    vertices: { visible: false },
    highlight: false
});

// The outline of the whole bar, drawn over the shading.
board.create('polygon', [
    [BAR_LEFT, BAR_BOTTOM], [BAR_RIGHT, BAR_BOTTOM],
    [BAR_RIGHT, BAR_TOP], [BAR_LEFT, BAR_TOP]
], {
    fillColor: 'none',
    borders: { strokeColor: '#222', strokeWidth: 2 },
    vertices: { visible: false, fixed: true },
    highlight: false
});

// --- Decorations ------------------------------------------------------------

// Ten division marks, so the bar reads as "out of 100" in tens.
for (let i = 1; i < 10; i++) {
    board.create('segment', [[i, BAR_BOTTOM], [i, BAR_TOP]], {
        strokeColor: '#999', strokeWidth: 1, dash: 2,
        fixed: true, highlight: false
    });
}

board.create('text', [BAR_LEFT, BAR_TOP + 0.35, '\\(0\\%\\)'], {
    anchorX: 'middle', fixed: true, fontSize: 15, strokeColor: '#555'
});
board.create('text', [BAR_RIGHT, BAR_TOP + 0.35, '\\(100\\%\\)'], {
    anchorX: 'middle', fixed: true, fontSize: 15, strokeColor: '#555'
});

// The percentage label rides with the handle.
board.create('text', [() => H.X(), BAR_BOTTOM - 0.55,
    () => '\\(' + pc().toFixed(0) + '\\%\\)'], {
    anchorX: 'middle', fontSize: 17, strokeColor: '#c62828'
});

// --- Dynamic readouts -------------------------------------------------------
// The whole point of the figure: the arithmetic, rewritten live.

board.create('text', [-1.2, -1.5, () => {
    const p = pc();
    const w = W.Value();
    const v = p / 100 * w;
    return '\\(' + p.toFixed(0) + '\\%\\ \\text{of}\\ \\$' + w.toFixed(0) +
           ' \\;=\\; \\dfrac{' + p.toFixed(0) + '}{100} \\times ' + w.toFixed(0) +
           ' \\;=\\; \\$' + v.toFixed(2) + '\\)';
}], { anchorX: 'left', fontSize: 19 });

board.create('text', [-1.2, -2.3, () => {
    const rest = (100 - pc()) / 100 * W.Value();
    return '\\(\\text{The unshaded } ' + (100 - pc()).toFixed(0) +
           '\\% \\text{ is } \\$' + rest.toFixed(2) + '\\)';
}], { anchorX: 'left', fontSize: 15, strokeColor: '#666' });
