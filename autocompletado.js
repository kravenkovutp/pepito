function sumaDeDosNumeros(a, b) {
    return a + b;
}

function restaDeDosNumeros(a, b) {
    return a - b;
}

function calculateFibonacci(n) {
    if (n <= 0) {
        return [];
    } else if (n === 1) {
        return [0];
    } else if (n === 2) {
        return [0, 1];
    }

    const fibSequence = [0, 1];
    for (let i = 2; i < n; i++) {
        const nextValue = fibSequence[fibSequence.length - 1] + fibSequence[fibSequence.length - 2];
        fibSequence.push(nextValue);
    }

    return fibSequence;
}

function validarEmails(listaEmails) {
    const patron = /^[\w.-]+@[\w.-]+\.\w+$/;
    return listaEmails.filter(email => patron.test(email));
}

function ordenarLista(listaNumeros) {
    /**
     * Ordena una lista de números de menor a mayor.
     * 
     * Args:
     *     listaNumeros: Lista de números a ordenar
     * 
     * Returns:
     *     Lista ordenada de números
     */
    if (!listaNumeros || listaNumeros.length === 0) {
        return [];
    }

    // Crear una copia para no modificar la lista original
    const listaCopia = [...listaNumeros];

    // Ordenar usando el algoritmo de burbuja
    const n = listaCopia.length;
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < n - i - 1; j++) {
            if (listaCopia[j] > listaCopia[j + 1]) {
                [listaCopia[j], listaCopia[j + 1]] = [listaCopia[j + 1], listaCopia[j]];
            }
        }
    }

    console.log("Lista ordenada:", listaCopia);
    return listaCopia;
}

// Ejemplo de uso:
// const numeros = [64, 34, 25, 12, 22, 11, 90];
// console.log(ordenarLista(numeros));  // [11, 12, 22, 25, 34, 64, 90]
