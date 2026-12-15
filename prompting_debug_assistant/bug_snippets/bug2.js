#!/usr/bin/node

function findLargest (numbers) {
  let largest = 0;

  for (let i = 0; i < numbers.length; i++) {
    if (numbers[i] > largest) {
      largest = numbers[i];
    }
  }
  return largest;
}

console.log(findLargest([3, 9, 2]));
console.log(findLargest([-8, -3, -12]));
