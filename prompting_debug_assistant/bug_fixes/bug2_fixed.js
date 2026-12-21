#!/usr/bin/env node
// Return the top 3 scores, highest first, without mutating the input.
const assert = require("assert");

function topThree(scores) {
  return [...scores].sort((a, b) => b - a).slice(0, 3);
}

// Alternative fix (Node 20+): toSorted() returns a new array.
function topThreeToSorted(scores) {
  return scores.toSorted((a, b) => b - a).slice(0, 3);
}

for (const fn of [topThree, topThreeToSorted]) {
  const scores = [5, 100, 25, 9, 80, 1000];
  const result = fn(scores);
  assert.deepStrictEqual(result, [1000, 100, 80]);
  assert.deepStrictEqual(scores, [5, 100, 25, 9, 80, 1000]);
  assert.deepStrictEqual(fn([3, 1]), [3, 1]);
  assert.deepStrictEqual(fn([]), []);
  assert.deepStrictEqual(fn([-1, -10, 2]), [2, -1, -10]);
  console.log(`${fn.name}:`, result, "| input untouched:", scores, "OK");
}
