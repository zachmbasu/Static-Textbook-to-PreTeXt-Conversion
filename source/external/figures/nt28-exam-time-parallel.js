/*
    Now try this 28 (2I) — parallel boxplots
    Time spent in an exam by female and male students. The female group has an
    outlier at 40 minutes.
*/
StatPlots.parallelBoxplots({
    id: 'jsx-nt28-exam-time-parallel',
    groups: [
        {label: 'Female', min: 70, q1: 105, med: 120, q3: 150, max: 200,
         outliers: [40]},
        {label: 'Male', min: 60, q1: 100, med: 115, q3: 140, max: 200}
    ],
    xLabel: 'Time spent in exam (minutes)'
});
