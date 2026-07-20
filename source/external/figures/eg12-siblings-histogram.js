/*
    Example 12 (2C) — histogram for ungrouped discrete data
    Number of siblings for 30 Year 11 students. The data is discrete, so each
    column is centred on its data value and runs from half a unit below to half
    a unit above it.
*/
StatPlots.histogram({
    id: 'jsx-eg12-siblings-histogram',
    start: 0, width: 1, discrete: true,
    freqs: [6, 7, 6, 5, 3, 2, 1],
    yStep: 2,
    xLabel: 'Number of siblings',
    yLabel: 'Frequency'
});
