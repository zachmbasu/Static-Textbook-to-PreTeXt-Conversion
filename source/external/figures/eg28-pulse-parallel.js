/*
    Example 28 (2I) — parallel boxplots
    Resting pulse rates for female and male students, on one scale so centre and
    spread can be compared by eye. The male group has outliers at 40 and 120.
*/
StatPlots.parallelBoxplots({
    id: 'jsx-eg28-pulse-parallel',
    groups: [
        {label: 'female', min: 52, q1: 65, med: 72, q3: 80, max: 100},
        {label: 'male', min: 50, q1: 60, med: 65, q3: 70, max: 85,
         outliers: [40, 120]}
    ],
    xLabel: 'Resting pulse rate'
});
