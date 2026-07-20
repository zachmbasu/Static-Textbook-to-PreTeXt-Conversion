/*
    2C — interactive histogram explorer for the 27 marks
    Replaces the print edition's "How to construct a histogram using the
    TI-Nspire / ClassPad" panels. Those panels walk through changing the column
    width to 4 and the starting point to 2; here the student simply drags both
    and watches the shape respond, which is what the keystrokes were in aid of.
*/
StatPlots.histogramExplorer({
    id: 'jsx-explore-marks-histogram',
    data: [16, 11, 4, 25, 15, 7, 14, 13, 14, 12, 15, 13, 16, 14,
           15, 12, 18, 22, 17, 18, 23, 15, 13, 17, 18, 22, 23],
    xLabel: 'marks',
    minW: 1, maxW: 6, startW: 2, snapW: 1,
    minS: 0, maxS: 6, startS: 4, snapS: 1
});
