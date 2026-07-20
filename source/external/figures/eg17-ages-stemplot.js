/*
    Example 17 (2E) — ordered stem plot of 23 ages
    n is odd, so the median is the single middle (12th) value: 41.
*/
StatPlots.stemPlot({
    id: 'jsx-eg17-ages-stemplot',
    stems: [
        {stem: 0, leaves: [2, 5]},
        {stem: 2, leaves: [1, 4, 5, 8]},
        {stem: 3, leaves: [0, 3, 4, 6]},
        {stem: 4, leaves: [0, 1, 2, 5, 7]},
        {stem: 5, leaves: [2, 4, 5, 8]},
        {stem: 6, leaves: [3, 5, 9, 9]}
    ],
    keyText: 'key: 1 | 2 means 12 years',
    title: 'Age (years)'
});
