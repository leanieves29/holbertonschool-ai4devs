#!/usr/bin/node
const assert = require('assert');

function getTotal (prices) {
  let total = 0;

  for (const price of prices) {
    total = total + Number(price);
  }
  return total;
}

const tests = [
  { input: ['10', '2.50', '5'], expected: 17.5 },
  { input: ['1', '2', '3'], expected: 6 },
  { input: [], expected: 0 },
  { input: [4, '6'], expected: 10 }
];

for (const test of tests) {
  const actual = getTotal(test.input);
  assert.strictEqual(actual, test.expected);
  console.log(test.input, '->', actual, 'OK');
}

console.log('Total: $' + getTotal(['10', '2.50', '5']));
