// Every home comes with its own garden. Rooms 1 to 3 belong to the first house; each flat adds one more, laid out like one of those three.
export const GARDEN_BASE = { 1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 1 };
export const GARDEN_KIND = { 1: 'Greenhouse', 2: 'Balcony', 3: 'Sunroom' };     // the name on the sign over its door, the same in the house and in the flats
export const gardenName = (room) => GARDEN_KIND[GARDEN_BASE[room]];
export const flatGarden = (aptId) => Number(aptId) + 3;
export const gardenFlat = (room) => (room > 3 ? room - 3 : null);                // the flat a garden belongs to; null = the first house
export const gardensOf = (player) => [1, 2, 3, ...(player?.ownedApartments ?? []).map(flatGarden)];

// What each flat's own garden is good at. pot / hang = flowers one harvest gives more; grow = how long growing takes.
export const GARDEN_GIFT = {
  4: { hang: 1, title: 'Breezy balcony', text: 'Hanging plants give one more flower here' },
  5: { grow: 0.8, title: 'Sun trap', text: 'Everything grows a fifth quicker here' },
  6: { pot: 1, title: 'Rich soil', text: 'Shelf flowers give one more flower here' },
};
