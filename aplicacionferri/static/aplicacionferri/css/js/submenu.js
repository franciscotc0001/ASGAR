const btn_empresa = document.querySelector(".btn_despliegue")
const grupo_empresa = document.querySelector(".grupo_empresa")

btn_empresa.addEventListener("click", function (evento) {
    evento.preventDefault();
    grupo_empresa.classList.toggle("abierto")
})
