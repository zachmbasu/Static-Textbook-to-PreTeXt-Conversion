/*
    The unitary method — a double number line
    The upper line counts items, the lower line counts dollars. Drag the red
    marker to choose how many items you want; the sliders set the known purchase
    (how many items, for how much).
    The point to notice: the "1 item" mark is the hinge. You divide to get down to
    one, then multiply back up to whatever number you need — which is exactly the
    two steps of the unitary method, made visible.
*/

JXG.Options.text.useMathJax = true;
JXG.Options.text.fontSize = 18;

const board = JXG.JSXGraph.initBoard('jsx-unitary-double-number-line', {
    boundingbox: [-1.8, 4.6, 12.4, -4.4],
    keepaspectratio: false,
    axis: false,
    showCopyright: false,
    showNavigation: false
});

// --- Parameters -------------------------------------------------------------
const X0 = 0;                // left end of both number lines
const X1 = 10;               // right end
const ITEMS_Y = 2.2;         // upper line: number of items
const COST_Y = 0.0;          // lower line: cost in dollars
const MAX_ITEMS = 20;        // right-hand end of the item line

const BLUE = '#1565c0', RED = '#c62828', GREY = '#666';

// --- Construction (free -> constrained -> derived) --------------------------

// The known purchase: n items for $c.
const n = board.create('slider', [[0, 4.1], [4, 4.1], [2, 8, 20]], {
    name: 'items bought', snapWidth: 1, size: 4,
    strokeColor: BLUE, fillColor: BLUE
});
const c = board.create('slider', [[6, 4.1], [10, 4.1], [4, 32, 200]], {
    name: 'total cost \\($\\)', snapWidth: 2, size: 4,
    strokeColor: BLUE, fillColor: BLUE
});

// The derived rate. This single number is what the whole method turns on.
const unitCost = () => c.Value() / n.Value();
const xOf = (items) => X0 + (items / MAX_ITEMS) * (X1 - X0);

// Both number lines.
board.create('segment', [[X0, ITEMS_Y], [X1, ITEMS_Y]], {
    strokeColor: '#222', strokeWidth: 2, fixed: true, highlight: false,
    lastArrow: { type: 2, size: 6 }
});
board.create('segment', [[X0, COST_Y], [X1, COST_Y]], {
    strokeColor: '#222', strokeWidth: 2, fixed: true, highlight: false,
    lastArrow: { type: 2, size: 6 }
});

board.create('text', [X1 + 0.25, ITEMS_Y, '\\(\\text{items}\\)'], {
    anchorX: 'left', anchorY: 'middle', fixed: true, fontSize: 15
});
board.create('text', [X1 + 0.25, COST_Y, '\\(\\text{dollars}\\)'], {
    anchorX: 'left', anchorY: 'middle', fixed: true, fontSize: 15
});

// FREE (constrained to the line) — how many items the student wants to price.
const track = board.create('segment', [[X0, ITEMS_Y], [X1, ITEMS_Y]], { visible: false });
const M = board.create('glider', [xOf(12), ITEMS_Y, track], {
    name: '', size: 7,
    strokeColor: RED, fillColor: RED,
    showInfobox: false
});

// Snap the marker to whole items — you cannot buy 3.7 pens.
const wanted = () => Math.max(1, Math.round((M.X() - X0) / (X1 - X0) * MAX_ITEMS));

// --- Decorations ------------------------------------------------------------

// Tick marks at every item, with numbers every five.
for (let k = 0; k <= MAX_ITEMS; k++) {
    const x = xOf(k);
    const major = (k % 5 === 0);
    board.create('segment', [[x, ITEMS_Y - (major ? 0.18 : 0.09)],
                             [x, ITEMS_Y + (major ? 0.18 : 0.09)]], {
        strokeColor: '#222', strokeWidth: major ? 1.5 : 1,
        fixed: true, highlight: false
    });
    if (major) {
        board.create('text', [x, ITEMS_Y + 0.45, '\\(' + k + '\\)'], {
            anchorX: 'middle', fixed: true, fontSize: 14, strokeColor: '#444'
        });
    }
}

// The "1 item" hinge, marked on both lines.
board.create('segment', [[xOf(1), COST_Y - 0.3], [xOf(1), ITEMS_Y + 0.3]], {
    strokeColor: GREY, strokeWidth: 1.5, dash: 2, fixed: true, highlight: false
});
board.create('text', [xOf(1), COST_Y - 0.55, () =>
    '\\(\\$' + unitCost().toFixed(2) + '\\)'
], { anchorX: 'middle', anchorY: 'top', fontSize: 15, strokeColor: GREY });

// The known purchase, marked in blue on both lines.
board.create('segment', [
    [() => xOf(n.Value()), COST_Y - 0.3],
    [() => xOf(n.Value()), ITEMS_Y + 0.3]
], { strokeColor: BLUE, strokeWidth: 2, dash: 1, highlight: false });
board.create('text', [() => xOf(n.Value()), COST_Y - 0.55, () =>
    '\\(\\$' + c.Value().toFixed(2) + '\\)'
], { anchorX: 'middle', anchorY: 'top', fontSize: 15, strokeColor: BLUE });

// The answer, marked in red on both lines.
board.create('segment', [
    [() => xOf(wanted()), COST_Y - 0.3],
    [() => xOf(wanted()), ITEMS_Y + 0.3]
], { strokeColor: RED, strokeWidth: 2, highlight: false });
board.create('text', [() => xOf(wanted()), COST_Y - 0.55, () =>
    '\\(\\$' + (wanted() * unitCost()).toFixed(2) + '\\)'
], { anchorX: 'middle', anchorY: 'top', fontSize: 16, strokeColor: RED });
board.create('text', [() => xOf(wanted()), ITEMS_Y + 0.9, () =>
    '\\(' + wanted() + '\\text{ items}\\)'
], { anchorX: 'middle', fontSize: 16, strokeColor: RED });

// --- Dynamic readouts -------------------------------------------------------

board.create('text', [-1.7, -1.9, () =>
    '\\(\\text{Step 1 (divide): } \\$' + c.Value().toFixed(2) + ' \\div ' +
    n.Value() + ' = \\$' + unitCost().toFixed(2) + '\\text{ for one item}\\)'
], { anchorX: 'left', fontSize: 18, strokeColor: GREY });

board.create('text', [-1.7, -2.9, () =>
    '\\(\\text{Step 2 (multiply): } \\$' + unitCost().toFixed(2) + ' \\times ' +
    wanted() + ' = \\$' + (wanted() * unitCost()).toFixed(2) + '\\)'
], { anchorX: 'left', fontSize: 18, strokeColor: RED });

board.create('text', [-1.7, -3.9,
    '\\(\\text{Divide down to one, then multiply up to as many as you need.}\\)'
], { anchorX: 'left', fixed: true, fontSize: 15, strokeColor: '#555' });
