const nombres = ['Charlie', 'Camila', 'Ricardo', 'Alddrin', 'Maria', 'Tais', 'Mateo'];

// Primer paso: Recorrer el array
for (let index = 0; index < nombres.length; index++) {
    console.log(nombres[index]);
    if(nombres[index] === 'Maria') {
        console.log(`Encontré a Maria en la posición ${index}`);
        break;
    }
}

