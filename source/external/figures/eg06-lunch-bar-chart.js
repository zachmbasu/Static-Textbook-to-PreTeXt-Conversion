/*
    Example 6 (2A) — bar chart of Lunch choice
    Frequencies from the Example 5 frequency table. Categories are listed in
    decreasing order of frequency, as the book does for nominal variables.
*/
StatPlots.barChart({
    id: 'jsx-eg06-lunch-bar-chart',
    categories: ['Pie', 'Salad', 'Sandwich'],
    values: [13, 10, 7],
    yStep: 5,
    yLabel: 'Frequency',
    xLabel: 'Lunch choice'
});
