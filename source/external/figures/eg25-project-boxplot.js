/*
    Example 25 (2H) — boxplot showing an outlier
    Hours spent on a school project by 33 students. The whisker stops at 226,
    the largest value inside the upper fence; 264 is plotted separately.
*/
StatPlots.boxPlot({
    id: 'jsx-eg25-project-boxplot',
    min: 2, q1: 25.5, med: 71, q3: 109.5, max: 226,
    outliers: [264],
    xLabel: 'Number of hours'
});
