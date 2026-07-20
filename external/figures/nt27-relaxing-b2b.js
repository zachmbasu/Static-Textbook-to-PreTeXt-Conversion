/*
    Now try this 27 (2I) — back-to-back stem plot
    Hours per week spent relaxing: 17 males (left) vs 16 females (right).
*/
StatPlots.backToBackStem({
    id: 'jsx-nt27-relaxing-b2b',
    stems: [
        {stem: 0, left: [9, 7], right: [1, 8, 9]},
        {stem: 1, left: [8, 1], right: [4, 7]},
        {stem: 2, left: [5, 3, 1, 1], right: [3, 4, 4, 5]},
        {stem: 3, left: [9, 5, 3, 1, 1, 0, 0], right: [0, 1, 2, 7, 8, 9]},
        {stem: 4, left: [5, 4], right: [7]}
    ],
    leftTitle: 'Males', rightTitle: 'Females',
    keyLeft: '1|2 = 21 hours', keyRight: '1|6 = 16 hours',
    title: 'Number of hours per week spent relaxing'
});
