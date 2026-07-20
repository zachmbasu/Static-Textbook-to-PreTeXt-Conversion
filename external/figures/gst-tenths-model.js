/*
    GST as tenths — why you divide by 10 one way and by 11 the other
    One slider sets the pre-GST price. The upper bar is that price cut into ten
    equal tenths; the lower bar is the same ten tenths plus one more, which is the
    GST. The point to notice: the GST block is one tenth of the UPPER bar but one
    ELEVENTH of the LOWER bar. That single picture is the whole reason the two
    rules differ — divide by 10 when the price excludes GST, by 11 when it
    includes it.
*/

JXG.Options.text.useMathJax = true;
JXG.Options.text.fontSize = 18;

const board = JXG.JSXGraph.initBoard('jsx-gst-tenths-model', {
    boundingbox: [-2.2, 5.6, 12.8, -4.2],
    keepaspectratio: false,
    axis: false,
    showCopyright: false,
    showNavigation: false
});

// --- Parameters -------------------------------------------------------------
const UNIT = 1;              // board width of one tenth
const TOP_Y = 3.0;           // pre-GST bar
const BOT_Y = 1.1;           // GST-inclusive bar
const H = 1.0;               // bar height

const BLUE = '#1565c0', BLUE_FILL = '#90caf9';
const ORANGE = '#ef6c00', ORANGE_FILL = '#ffb74d';

// --- Construction (free -> derived) -----------------------------------------

const P = board.create('slider', [[0, 5.1], [7, 5.1], [10, 650, 3000]], {
    name: 'price before GST \\($\\)',
    snapWidth: 10, size: 5,
    strokeColor: '#222', fillColor: '#222'
});

const tenth = () => P.Value() / 10;          // = the GST
const withGst = () => P.Value() * 1.1;

/* Draw one tenth-block. `isGst` colours the eleventh block differently, since
   that block is what the two rules disagree about. */
function block(i, y, isGst) {
    const x0 = i * UNIT, x1 = (i + 1) * UNIT;
    board.create('polygon', [[x0, y], [x1, y], [x1, y + H], [x0, y + H]], {
        fillColor: isGst ? ORANGE_FILL : BLUE_FILL,
        fillOpacity: 0.85,
        borders: { strokeColor: isGst ? ORANGE : BLUE, strokeWidth: 1.5 },
        vertices: { visible: false, fixed: true },
        fixed: true, highlight: false
    });
}

// Upper bar: the price without GST, as ten tenths.
for (let i = 0; i < 10; i++) block(i, TOP_Y, false);

// Lower bar: the same ten tenths, plus the GST tenth on the end.
for (let i = 0; i < 10; i++) block(i, BOT_Y, false);
block(10, BOT_Y, true);

// --- Decorations ------------------------------------------------------------

board.create('text', [-2.0, TOP_Y + H / 2, '\\(\\text{without GST}\\)'], {
    anchorX: 'left', anchorY: 'middle', fixed: true,
    fontSize: 15, strokeColor: BLUE
});
board.create('text', [-2.0, BOT_Y + H / 2, '\\(\\text{with GST}\\)'], {
    anchorX: 'left', anchorY: 'middle', fixed: true,
    fontSize: 15, strokeColor: '#222'
});

// Label the GST block itself.
board.create('text', [10.5, BOT_Y + H + 0.35, '\\(\\text{GST}\\)'], {
    anchorX: 'middle', fixed: true, fontSize: 15, strokeColor: ORANGE
});

// Brace-style spans showing "10 parts" above and "11 parts" below.
board.create('segment', [[0, TOP_Y + H + 0.25], [10, TOP_Y + H + 0.25]], {
    strokeColor: BLUE, strokeWidth: 1.5, fixed: true, highlight: false,
    lastArrow: { type: 2, size: 5 }, firstArrow: { type: 2, size: 5 }
});
board.create('text', [5, TOP_Y + H + 0.55, '\\(10 \\text{ equal parts}\\)'], {
    anchorX: 'middle', fixed: true, fontSize: 15, strokeColor: BLUE
});

board.create('segment', [[0, BOT_Y - 0.25], [11, BOT_Y - 0.25]], {
    strokeColor: ORANGE, strokeWidth: 1.5, fixed: true, highlight: false,
    lastArrow: { type: 2, size: 5 }, firstArrow: { type: 2, size: 5 }
});
board.create('text', [5.5, BOT_Y - 0.75, '\\(11 \\text{ equal parts}\\)'], {
    anchorX: 'middle', fixed: true, fontSize: 15, strokeColor: ORANGE
});

// --- Dynamic readouts -------------------------------------------------------

board.create('text', [10.6, TOP_Y + H / 2, () =>
    '\\(\\$' + P.Value().toFixed(2) + '\\)'
], { anchorX: 'left', anchorY: 'middle', fontSize: 17, strokeColor: BLUE });

board.create('text', [11.6, BOT_Y + H / 2, () =>
    '\\(\\$' + withGst().toFixed(2) + '\\)'
], { anchorX: 'left', anchorY: 'middle', fontSize: 17, strokeColor: '#222' });

board.create('text', [-2.2, -1.4, () =>
    '\\(\\text{GST} = \\dfrac{\\text{cost without GST}}{10} = \\dfrac{' +
    P.Value().toFixed(2) + '}{10} = \\$' + tenth().toFixed(2) + '\\)'
], { anchorX: 'left', fontSize: 18, strokeColor: BLUE });

board.create('text', [-2.2, -2.4, () =>
    '\\(\\text{GST} = \\dfrac{\\text{cost with GST}}{11} = \\dfrac{' +
    withGst().toFixed(2) + '}{11} = \\$' + tenth().toFixed(2) + '\\)'
], { anchorX: 'left', fontSize: 18, strokeColor: ORANGE });

board.create('text', [-2.2, -3.5,
    '\\(\\text{Same GST, two rules — because the tenth is counted against a different whole.}\\)'
], { anchorX: 'left', fixed: true, fontSize: 15, strokeColor: '#555' });
