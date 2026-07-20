/* 2D — positively skewed: short tail left, long tail right */
StatPlots.histogram({
    id: 'jsx-shape-posskew', start: 0, width: 1,
    freqs: [1, 4, 9, 7, 5, 4, 3, 2, 2, 1, 1],
    xLabel: 'positively skewed', yLabel: 'Frequency', yStep: 5
});
