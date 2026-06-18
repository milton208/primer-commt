let fuente = document.getElementById("fuente");
let Texto = document.getElementById("texto");
let tamaño = document.getElementById("tamaño");
let color = document.getElementById("color");

fuente.addEventListener("change", function() {
    Texto.style.fontFamily = fuente.value;
}
);
tamaño.addEventListener("change", function() {
    Texto.style.fontSize = tamaño.value;
});
color.addEventListener("change", function() {
    Texto.style.color = color.value;
});
