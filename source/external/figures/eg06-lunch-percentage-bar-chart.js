/*
    Example 6 (2A) — percentage bar chart of Lunch choice
    The same data as the frequency bar chart, but the vertical axis is
    percentage frequency. The bars have the same relative heights: only the
    scale changes, which is the point of comparing the two charts.
*/
StatPlots.barChart({
    id: 'jsx-eg06-lunch-percentage-bar-chart',
    categories: ['Pie', 'Salad', 'Sandwich'],
    values: [43.3, 33.3, 23.3],
    yStep: 5,
    yLabel: 'Percentage',
    xLabel: 'Lunch choice'
});
