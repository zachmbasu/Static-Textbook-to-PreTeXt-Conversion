/*
    Example 24 (2H) — simple boxplot from a five-number summary
    Monthly rainfall for a year in Melbourne.
*/
StatPlots.boxPlot({
    id: 'jsx-eg24-rainfall-boxplot',
    min: 48, q1: 49.5, med: 57, q3: 59, max: 67,
    xLabel: 'Rainfall (mm)'
});
