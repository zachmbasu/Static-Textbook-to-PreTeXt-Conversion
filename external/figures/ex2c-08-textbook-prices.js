/*
    Exercise 2C Q8 — textbook prices
    The printed question says "use a CAS calculator to construct a histogram
    with a column width of 10 and a starting point of 10". Those are the
    explorer's starting settings; the student can then vary them to answer the
    parts about the third interval and the modal interval.
*/
StatPlots.histogramExplorer({
    id: 'jsx-ex2c-08-textbook-prices',
    data: [41.65, 34.95, 32.80, 27.95, 32.50, 53.99, 63.99, 17.80, 13.50,
           18.99, 42.98, 38.50, 59.95, 13.20, 18.90, 57.15, 24.55, 21.95,
           77.60, 65.99, 14.50],
    xLabel: 'Price',
    minW: 5, maxW: 20, startW: 10, snapW: 5,
    minS: 0, maxS: 15, startS: 10, snapS: 5
});
