const formulario = document.getElementById("formProblema");
const botao = document.getElementById("btnCalcularJs");

// 1. ouvir o clique do botão
botao.addEventListener("click", () => {
	// mostra os avisos do navegador se faltar campo ou a nota for inválida
	if (!formulario.reportValidity()) {
		return;
	}

	// 2. receber os valores do formulário
	const nome = document.getElementById("nome").value;
	const nota1 = Number(document.getElementById("nota1").value);
	const nota2 = Number(document.getElementById("nota2").value);
	const nota3 = Number(document.getElementById("nota3").value);

	// 3. fazer a conta
	const media = (nota1 + nota2 + nota3) / 3;
	const aprovado = media >= 7;

	// 4. adicionar um elemento HTML (só na primeira vez)
	let resultado = document.getElementById("resultado");
	if (!resultado) {
		resultado = document.createElement("div");
		resultado.id = "resultado";
		resultado.classList.add("resultado");
		formulario.after(resultado);
	}

	// 5. escrever o resultado no elemento adicionado
	const situacao = aprovado ? "Aprovado" : "Reprovado";
	resultado.textContent = `${nome}: média ${media.toFixed(2)} - ${situacao}`;

	// 6. apagar a classe CSS anterior e adicionar a nova
	resultado.classList.remove("aprovado", "reprovado");
	resultado.classList.add(aprovado ? "aprovado" : "reprovado");
});
