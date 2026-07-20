/*
    Example 8 (2B) — percentage bar chart, 'Astrology has scientific truth'
    The variable is ordinal, so the categories stay in their natural order from
    'definitely true' to 'don't know' rather than being sorted by frequency.
*/
StatPlots.barChart({
    id: 'jsx-eg08-astrology-bar-chart',
    categories: ['Definitely\ntrue', 'Probably\ntrue', 'Probably\nnot true',
                 'Definitely\nnot true', "Don't know"],
    values: [4.5, 27.0, 37.5, 25.5, 5.5],
    yStep: 10,
    yLabel: 'Percentage',
    xLabel: 'Astrology has scientific truth'
});
