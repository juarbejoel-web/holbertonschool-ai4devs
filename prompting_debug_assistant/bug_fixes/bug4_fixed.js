#!/usr/bin/env node
// Fetch the price of each item (simulated async API) and return the total.
const assert = require("assert");

function fetchPrice(item) {
  const prices = { apple: 1.25, bread: 3.5, milk: 2.75 };
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (!(item in prices)) reject(new Error(`Unknown item: ${item}`));
      else resolve(prices[item]);
    }, 50);
  });
}

// Fix A: run requests in parallel and wait for all of them.
async function cartTotal(items) {
  const prices = await Promise.all(items.map(fetchPrice));
  return prices.reduce((sum, p) => sum + p, 0);
}

// Fix B: sequential for...of loop (await actually pauses the loop).
async function cartTotalSequential(items) {
  let total = 0;
  for (const item of items) {
    total += await fetchPrice(item);
  }
  return total;
}

(async () => {
  for (const fn of [cartTotal, cartTotalSequential]) {
    const start = Date.now();
    const total = await fn(["apple", "bread", "milk"]);
    const ms = Date.now() - start;
    assert.strictEqual(total, 7.5);
    assert.strictEqual(await fn([]), 0);
    await assert.rejects(fn(["apple", "caviar"]), /Unknown item/);
    console.log(`${fn.name}: Total: $${total.toFixed(2)} (${ms} ms) OK`);
  }
})();
