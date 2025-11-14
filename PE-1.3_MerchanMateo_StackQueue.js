// ============================================
// Nombre: Mateo S. Merchán Coronel
// Fecha: 12/11/2025
// Práctica: PE 1.3 - Stack y Queue en JavaScript
// ============================================

// Creamos la clase Stack con todos los métodos necesarios
class Stack {
  constructor() {
    this.items = [];
  }

  // Agregar un elemento al final de la pila
  push(element) {
    this.items.push(element);
  }

  // Eliminar el último elemento de la pila
  pop() {
    if (this.isEmpty()) throw new Error("La pila está vacía");
    else return this.items.pop();
  }

  // Método para comprobar si la pila está vacía
  isEmpty() {
    return this.size() === 0;
  }

  // Ver el último elemento de la pila sin eliminarlo
  peek() {
    if (this.isEmpty()) throw new Error("La pila está vacía");
    else return this.items[this.size() - 1];
  }

  // Método para obtener el tamaño de la pila
  size() {
    return this.items.length;
  }

  // Vaciar la pila
  clear() {
    this.items = [];
  }
}

// Ahora se van a utilizar los todos los métodos de la clase Stack
console.log("----- Eejcución de métodos de Pila -----");
const stack = new Stack();
stack.push("Mateo");
stack.push("María");
stack.push("Juan");
console.log("Elementos en la pila: ");
console.log(stack.items);
console.log("Tamaño de la pila: ");
console.log(stack.size());
stack.pop();
console.log("Elementos en la pila después de un pop: ");
console.log(stack.items);
console.log("Tamaño de la pila después de un pop: ");
console.log(stack.size());

// Invertir cadena de texto
// Opción 1: funcion tradicional
// function invertirTexto(str) {
// }
// Opción 2: función anónimo
// const invertirTexto = function(str) {
// }
// Opción 3: función flecha
// const invertirTexto = (str) => {
// }

// Usamos la opción 3
// Creamos una función para invertir una cadena de texto utilizando la clase Stack
const invertirTexto = (texto) => {
  const stack = new Stack();
  for (let char of texto) stack.push(char);
  console.log(texto);
  let resultadoInvertido = "";
  while (!stack.isEmpty()) resultadoInvertido += stack.pop();
  return resultadoInvertido;
};

console.log("------ Ejecución de la función para invertir texto -----");
console.log(invertirTexto("Hola mi nombre es Mateo Merchán"));

// Creamos la clase Queue con todos los métodos necesarios
class Queue {
  constructor() {
    this.items = [];
  }

  // Se agrega un elemento al final de la cola
  enqueue(element) {
    this.items.push(element);
  }

  // Se elimina el primer elemento de la cola
  dequeue() {
    if (this.isEmpty()) throw new Error("La cola está vacía");
    else return this.items.shift();
  }

  // Se comprueba si la cola está vacía
  isEmpty() {
    return this.size() === 0;
  }

  // Se obtiene el primer elemento de la cola
  size() {
    return this.items.length;
  }

  // Se vacia la cola
  clear() {
    this.items = [];
  }

  // Ver el primer elemento de la cola sin eliminarlo
  peek() {
    if (this.isEmpty()) throw new Error("La cola está vacía");
    else return this.items[0];
  }
}

// Ahora se van a utilizar los métodos enqueue y dequeue de la clase Queue
console.log("----- Eejcución de métodos de Cola -----");
const queue = new Queue();
queue.enqueue("Mateo");
queue.enqueue("María");
queue.enqueue("Juan");
console.log("Elementos en la cola: ");
console.log(queue.items);
console.log("Tamaño de la cola: ");
console.log(queue.size());
queue.dequeue();
console.log("Elementos en la cola después de un dequeue: ");
console.log(queue.items);
console.log("Tamaño de la cola después de un dequeue: ");
console.log(queue.size());

console.log("----- Tests -----");
// Test de reversibilidad
function testStackContract() {
  console.log("Test de Stack (Pila): ");
  const stack = new Stack();

  // Push-Pop reversibilidad
  stack.push(42);
  const popped = stack.pop();
  console.assert(popped === 42, "Error: debe retornar 42");
  console.assert(stack.isEmpty(), "Error: stack debe estar vacía");

  // Orden LIFO
  stack.push(1);
  stack.push(2);
  stack.push(3);
  console.assert(stack.pop() === 3);
  console.assert(stack.pop() === 2);
  console.assert(stack.pop() === 1);

  console.log("✓ Tests pasados");
}

// Test de orden FIFO
function testQueueContract() {
  console.log("Test de Queue (Cola): ");
  const queue = new Queue();

  // Orden FIFO
  queue.enqueue("primero");
  queue.enqueue("segundo");
  queue.enqueue("tercero");

  console.assert(queue.dequeue() === "primero", "Error: debe retornar primero");
  console.assert(queue.dequeue() === "segundo", "Error: debe retornar segundo");
  console.assert(queue.dequeue() === "tercero", "Error: debe retornar tercero");
  console.assert(queue.isEmpty(), "Error: cola debe estar vacía");

  console.log("✓ Tests pasados");
}

// Ejecutar los tests
testStackContract();
testQueueContract();
