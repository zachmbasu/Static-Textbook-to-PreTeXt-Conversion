/*
    Example 27 (2I) — back-to-back stem plot
    Male life expectancy in several countries, 1970 (left) vs 2010 (right).
    One stem, two sets of leaves; left-side leaves read outward.
*/
StatPlots.backToBackStem({
    id: 'jsx-eg27-life-expectancy-b2b',
    stems: [
        {stem: 3, left: [8], right: []},
        {stem: 4, left: [], right: []},
        {stem: 5, left: [9, 4, 2], right: [8]},
        {stem: 6, left: [9, 9, 9, 8, 7, 7, 1, 0], right: [9]},
        {stem: 7, left: [4], right: [1, 2, 4, 4, 6, 8, 9, 9]},
        {stem: 8, left: [], right: [0, 0, 0]}
    ],
    leftTitle: '1970', rightTitle: '2010',
    keyLeft: '8|3 = 38 years', keyRight: '5|8 = 58 years',
    title: 'Male life expectancy (in years)'
});
