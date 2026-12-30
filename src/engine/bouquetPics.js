// The flower mixes customers ask for, on kraft ('k') and on floral ('f') paper. The bouquet itself is drawn by components/BouquetArt.

// 'k' = kraft paper, 'f' = floral (layered) paper
const PICS = {
  k: [
    { id: 'p1_k', flowers: ['daisy', 'daisy', 'daisy'] },
    { id: 'p2_k', flowers: ['rose', 'rose', 'rose'] },
    { id: 'p3_k', flowers: ['jasmine', 'peony', 'snapdragon'] },
    { id: 'p4_k', flowers: ['daisy', 'rose', 'snapdragon'] },
    { id: 'p5_k', flowers: ['rose', 'rose', 'marigold'] },
    { id: 'p6_k', flowers: ['rose', 'rose', 'marigold'] },
    { id: 'p8_k', flowers: ['hydrenga', 'hydrenga', 'hydrenga'] },
    { id: 'p9_k', flowers: ['jasmine', 'jasmine', 'jasmine'] },
  ],
  f: [
    { id: 'p1_f', flowers: ['peony', 'peony', 'peony'] },
    { id: 'p2_f', flowers: ['rose', 'rose', 'rose'] },
    { id: 'p3_f', flowers: ['rose', 'marigold', 'hydrenga'] },
    { id: 'p4_f', flowers: ['marigold', 'peony', 'petunia'] },
    { id: 'p5_f', flowers: ['marigold', 'marigold', 'rose'] },
    { id: 'p6_f', flowers: ['rose', 'rose', 'marigold'] },
    { id: 'p8_f', flowers: ['hydrenga', 'hydrenga', 'hydrenga'] },
    { id: 'p9_f', flowers: ['poppy', 'poppy', 'poppy'] },
  ],
};

// Which flowers have a bouquet picture on this paper (customers only ask for those).
export function picturedFlowers(paper) {
  const set = PICS[paper === 'layered' ? 'f' : 'k'];
  return [...new Set(set.flatMap((p) => p.flowers))];
}

// every picture on a paper: [{ id, flowers, img }]
export function picturesFor(paper) {
  return PICS[paper === 'layered' ? 'f' : 'k'];
}

export function pictureById(id) {
  return [...PICS.k, ...PICS.f].find((p) => p.id === id) ?? null;
}
