// Arreglo de ejemplo y objetivo a buscar
const arr = [
  "Charlie",
  "Tais",
  "Mateo",
  "Ricardo",
  "Camila",
  "Aidan",
  "Anderson",
  "Evelyn",
  "Juan",
  "Virginia",
  "Savier",
  "Mateo C",
  "Christian",
];
const target = "Savier";

// Búsqueda secuencial (o lineal)
function busquedaLineal(arr, target) {
  for (let i = 0; i < arr.length; i++) {
    if (arr[i] === target) {
      return i;
    }
  }
  // Imprimimos el valor del encontrado elemento
//   console.log(target);
  return -1;
}


arregloEdades = [10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30];
objetivoEdades = 25;

// Búsqueda binaria
function busquedaBinaria(arr, target) {
  let left = 0, right = arr.length - 1;
  while (left <= right) {
    const mid = Math.floor((left + right) / 2);
    if (arr[mid] === target) return mid;
    if (arr[mid] < target) {
      left = mid + 1;
    } else {
      right = mid - 1;
    }
  }
  return -1;
}

console.log(
  "Búsqueda Secuencial: El elemento se encuentra en el índice:",
  busquedaLineal(arr, target)
);
console.log(
  "Búsqueda Binaria: El elemento se encuentra en el índice:",
  busquedaBinaria(arr, target)
);


function benchmark(algoritmo, arr, target, iteraciones = 10) {
  const tiempos = [];
  for (let i = 0; i < iteraciones; i++) {
    const inicio = performance.now();
    algoritmo(arr, target);
    const fin = performance.now();
    tiempos.push(fin - inicio);
  }
  return tiempos.reduce((a, b) => a + b) / tiempos.length;
}

// Ejemplo de uso
const tamanos = [100, 1000, 10000, 100000];
for (const n of tamanos) {
  const arr = Array.from({length: n}, (_, i) => i); // [0, 1, 2, ..., n-1]
  const target = Math.floor(n / 2);  // Buscar elemento del medio

  const tLineal = benchmark(busquedaLineal, arr, target);
  const tBinaria = benchmark(busquedaBinaria, arr, target);

  console.log(`n=${n}: Lineal=${tLineal.toFixed(6)}ms, Binaria=${tBinaria.toFixed(6)}ms`);

}
