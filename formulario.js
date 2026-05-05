//document.getElementById("titulo").innerText = "trabajo formulario";
//document.getElementById("titulo2").innerText = "¡Bienvenido a mi sitio web!";
//function cambiarcolor() {
   
 //   document.getElementById("titulo").style.color = "red";
//}
//function cambiarcolor2() {

 //   document.getElementById("titulo").style.color = "blue";
//}
/*let numero1 = parseInt(prompt("ingrese un numero"))
let numero2 = parseInt(prompt("ingrese otro numero"))
let suma = numero1 + numero2
//console.log(suma)
//alert("la suma es: " + suma)
document.getElementById("suma").innerText = "la suma es: " + suma

//let multiplicacion = numero1 * numero2
//let division = numero1 / numero2

//document.getElementById("multiplicacion").innerText = "la multiplicacion es: " + multiplicacion
//document.getElementById("division").innerText = "la division es: " + division*/
function sumar() {
    let numero1 = parseInt(document.getElementById("numero1").value);
    let numero2 = parseInt(document.getElementById("numero2").value);
    let suma = numero1 + numero2;
    document.getElementById("resultado").innerText = "la suma es: " + suma;
}