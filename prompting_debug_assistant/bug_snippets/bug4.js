#!/usr/bin/env node
// Fetch the price of each item (simulated async API) and return the total.

function fetchPrice(item) {
  const prices = { apple: 1.25, bread: 3.5, milk: 2.75 };
  return new Promise((resolve) => {
    setTimeout(() => resolve(prices[item]), 50);
  });
}

async function cartTotal(items) {
  let total = 0;
  items.forEach(async (item) => {
    const price = await fetchPrice(item);
    total += price;
  });
  return total;
}

cartTotal(["apple", "bread", "milk"]).then((total) => {
  console.log(`Total: $${total.toFixed(2)}`); // expected Total: $7.50
});
