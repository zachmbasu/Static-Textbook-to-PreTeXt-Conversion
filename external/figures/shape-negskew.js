/* 2D — negatively skewed: long tail left, short tail right */
StatPlots.histogram({
    id: 'jsx-shape-negskew', start: 0, width: 1,
    freqs: [1, 1, 2, 2, 3, 4, 5, 7, 9, 4, 1],
    xLabel: 'negatively skewed', yLabel: 'Frequency', yStep: 5
});
