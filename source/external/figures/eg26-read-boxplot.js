/*
    Example 26 (2H) — estimating percentages from a boxplot
    The five-number summary is 50, 60, 65, 80, 120(outlier), whisker to 90.
*/
StatPlots.boxPlot({
    id: 'jsx-eg26-read-boxplot',
    min: 50, q1: 60, med: 65, q3: 80, max: 90,
    outliers: [120],
    from: 45, to: 125,
    xLabel: 'Values'
});
