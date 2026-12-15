#!/usr/bin/node

function getTotal (prices) {
  let total = 0;

  for (const price of prices) {
    total = total + price;
  }
  return total;
}

const cart = ['10', '2.50', '5'];
console.log('Total: $' + getTotal(cart));
