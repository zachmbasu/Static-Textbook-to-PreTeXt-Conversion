/*
    Example 13 (2C) — histogram for grouped continuous data
    Heights of 41 basketball players. The data is continuous and grouped, so the
    columns touch: each starts at the beginning of its interval and finishes at
    the beginning of the next.
*/
StatPlots.histogram({
    id: 'jsx-eg13-heights-histogram',
    start: 170, width: 5,
    freqs: [4, 5, 13, 9, 7, 1, 2],
    yStep: 5,
    xLabel: 'Height (cm)',
    yLabel: 'Frequency'
});
