const input = document.getElementById("busqueda");
const sugerencias = document.getElementById("sugerencias");

input.addEventListener("keyup", function(){

    const texto = this.value;

    if(texto.length < 2){
        sugerencias.innerHTML = "";
        return;
    }

    fetch(`/buscar-productos/?q=${texto}`)
        .then(response => response.json())
        .then(data => {

            sugerencias.innerHTML = "";

            data.forEach(producto => {

                sugerencias.innerHTML += `
                    <a href="${producto.url}">
                        ${producto.codigo} - ${producto.nombre}
                    </a>
                `;

            });

        });

});

// Ocultar sugerencias cuando se hace clic fuera
document.addEventListener("click", function(e){

    if(!document.querySelector(".buscador").contains(e.target)){
        sugerencias.innerHTML = "";
    }

});