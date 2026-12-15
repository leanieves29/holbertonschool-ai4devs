#!/usr/bin/node
const assert = require('assert');

function findLargest (numbers) {
  let largest = numbers[0];

  for (let i = 0; i < numbers.length; i++) {
    if (numbers[i] > largest) {
      largest = numbers[i];
    }
  }
  return largest;
}

const tests = [
  { input: [3, 9, 2], expected: 9 },
  { input: [-8, -3, -12], expected: -3 },
  { input: [5], expected: 5 },
  { input: [-1, -1], expected: -1 },
  { input: [], expected: undefined }
];

for (const test of tests) {
  const actual = findLargest(test.input);
  assert.strictEqual(actual, test.expected);
  console.log(test.input, '->', actual, 'OK');
}
