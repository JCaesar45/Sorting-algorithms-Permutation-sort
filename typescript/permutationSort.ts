export function permutationSort<T extends number | string>(input: readonly T[]): T[] {
  const a = [...input];
  const sorted = (): boolean => a.every((v, i) => i === 0 || a[i - 1] <= v);
  const swap = (i: number, j: number): void => {
    [a[i], a[j]] = [a[j], a[i]];
  };

  while (!sorted()) {
    let i = a.length - 2;
    while (i >= 0 && a[i] >= a[i + 1]) i--;
    if (i >= 0) {
      let j = a.length - 1;
      while (a[j] <= a[i]) j--;
      swap(i, j);
    }
    for (let l = i + 1, r = a.length - 1; l < r; l++, r--) swap(l, r);
  }
  return a;
}
