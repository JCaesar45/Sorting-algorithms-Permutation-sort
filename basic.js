function permutationSort(arr) {
  const inOrder = a => a.every((v, i) => i === 0 || a[i - 1] <= v);

  function nextPermutation(a) {
    // Find the rightmost element smaller than the one after it
    let i = a.length - 2;
    while (i >= 0 && a[i] >= a[i + 1]) i--;

    // Swap it with the rightmost element larger than it
    if (i >= 0) {
      let j = a.length - 1;
      while (a[j] <= a[i]) j--;
      [a[i], a[j]] = [a[j], a[i]];
    }

    // Reverse everything after position i
    for (let l = i + 1, r = a.length - 1; l < r; l++, r--) {
      [a[l], a[r]] = [a[r], a[l]];
    }
  }

  while (!inOrder(arr)) nextPermutation(arr);
  return arr;
}
