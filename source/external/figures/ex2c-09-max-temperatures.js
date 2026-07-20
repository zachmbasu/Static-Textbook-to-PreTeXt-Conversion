/*
    Exercise 2C Q9 — maximum temperatures in capital cities
    The printed question asks for a histogram with column width 2 starting at 0,
    then to redraw it with width 5. Dragging between those two settings is the
    point of the question: the same data, two different pictures.
*/
StatPlots.histogramExplorer({
    id: 'jsx-ex2c-09-max-temperatures',
    data: [17, 26, 36, 32, 17, 12, 32, 2, 16, 15, 18, 25,
           30, 23, 33, 33, 17, 23, 28, 36, 45, 17, 19, 37],
    xLabel: 'Max temp',
    minW: 2, maxW: 10, startW: 2, snapW: 1,
    minS: 0, maxS: 6, startS: 0, snapS: 1
});
