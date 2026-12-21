#!/usr/bin/env node
// Return the top 3 scores, highest first.

function topThree(scores) {
  const sorted = scores.sort();
  sorted.reverse();
  return sorted.slice(0, 3);
}

const scores = [5, 100, 25, 9, 80, 1000];
console.log(topThree(scores)); // expected [ 1000, 100, 80 ]
console.log(scores);           // expected original order untouched
