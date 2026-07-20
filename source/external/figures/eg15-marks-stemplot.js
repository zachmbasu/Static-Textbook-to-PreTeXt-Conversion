/*
    Example 15 (2D) — ordered stem plot of 25 test marks
    Stem = tens digit, leaf = units digit. The long tail toward high marks makes
    the distribution positively skewed.
*/
StatPlots.stemPlot({
    id: 'jsx-eg15-marks-stemplot',
    stems: [
        {stem: 0, leaves: [2, 5, 7]},
        {stem: 1, leaves: [5, 7, 8, 9, 9, 9, 9]},
        {stem: 2, leaves: [4, 4, 5, 5, 7, 8, 8]},
        {stem: 3, leaves: [0, 3, 7]},
        {stem: 4, leaves: [2, 5]},
        {stem: 5, leaves: [2, 5]},
        {stem: 6, leaves: [0]}
    ],
    keyText: 'key: 1 | 5 = 15 marks',
    title: 'Marks'
});
