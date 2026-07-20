/*
    2H — interactive boxplot explorer for the school-project hours
    Replaces the print edition's TI-Nspire / ClassPad boxplot panels. The
    five-number summary is computed from the raw data, and the fence multiplier
    is draggable: at 1.5 (the convention) 264 is an outlier; drag the multiplier
    and watch the classification — and the whisker — change.
*/
StatPlots.boxplotExplorer({
    id: 'jsx-explore-project-boxplot',
    data: [2, 3, 4, 9, 9, 13, 19, 24, 27, 35, 36,
           37, 40, 48, 56, 59, 71, 76, 86, 90, 92, 97,
           102, 102, 108, 111, 146, 147, 147, 166, 181, 226, 264],
    xLabel: 'Number of hours'
});
