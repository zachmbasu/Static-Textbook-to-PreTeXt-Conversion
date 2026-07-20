/*
    Example 18 (2E) — ordered stem plot of 18 ages
    n is even, so the median averages the 9th and 10th values: (34+39)/2 = 36.5.
*/
StatPlots.stemPlot({
    id: 'jsx-eg18-ages-stemplot',
    stems: [
        {stem: 0, leaves: [5, 9]},
        {stem: 2, leaves: [1, 3, 5, 8]},
        {stem: 3, leaves: [0, 0, 4, 9, 9]},
        {stem: 4, leaves: [0, 4, 5, 8]},
        {stem: 5, leaves: [3, 7]},
        {stem: 6, leaves: [3]}
    ],
    keyText: 'key: 1 | 2 represents 12 years',
    title: 'Age (years)'
});
