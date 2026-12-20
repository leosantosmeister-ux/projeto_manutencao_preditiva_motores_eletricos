
// ENDEREÇO DO BACKEND
const API_BASE_URL = "http://127.0.0.1:5000";


// IDENTIFICAÇÃO DAS TELAS
const telas = {
    inicial: document.getElementById("tela-inicial"),
    nominais: document.getElementById("tela-dados-nominais"),
    sensores: document.getElementById("tela-dados-sensores"),
    carregamento: document.getElementById("tela-carregamento"),
    resultado: document.getElementById("tela-resultado"),
    avaliacao: document.getElementById("tela-avaliacao"),
    historico: document.getElementById("tela-historico")
};


// DADOS DA ANÁLISE ATUAL
let dadosAnalise = null;


// FUNÇÃO PARA EXIBIR UMA TELA
function mostrarTela(telaSelecionada) {
    Object.values(telas).forEach(function (tela) {
        tela.hidden = true;
    });

    telaSelecionada.hidden = false;
}


// FUNÇÃO PARA OBTER VALORES NUMÉRICOS
function obterNumero(id) {
    const valor = document.getElementById(id).value;

    return valor === "" ? null : Number(valor);
}


// NAVEGAÇÃO DA TELA INICIAL
document.getElementById("btn-nova-analise")
    .addEventListener("click", function () {
        dadosAnalise = null;

        document.getElementById("formulario-nominais").reset();
        document.getElementById("formulario-sensores").reset();
        document.getElementById("classificacao_tecnico").value = "";
        document.getElementById("observacao_tecnico").value = "";

        mostrarTela(telas.nominais);
    });


// NAVEGAÇÃO PARA O HISTÓRICO
document.getElementById("btn-historico")
    .addEventListener("click", async function () {
        mostrarTela(telas.historico);
        await carregarHistorico();
    });


// NAVEGAÇÃO DOS DADOS NOMINAIS
document.getElementById("btn-voltar-inicial")
    .addEventListener("click", function () {
        mostrarTela(telas.inicial);
    });

document.getElementById("btn-proximo")
    .addEventListener("click", function () {
        mostrarTela(telas.sensores);
    });


// NAVEGAÇÃO DOS DADOS DOS SENSORES
document.getElementById("btn-anterior")
    .addEventListener("click", function () {
        mostrarTela(telas.nominais);
    });


// EXECUTAR PREVISÃO DO MODELO
document.getElementById("formulario-sensores")
    .addEventListener("submit", async function (evento) {
        evento.preventDefault();

        const dados = {
            potencia_nominal_kw: obterNumero("potencia_nominal_kw"),
            tensao_nominal_v: obterNumero("tensao_nominal_v"),
            corrente_nominal_a: obterNumero("corrente_nominal_a"),
            frequencia_hz: obterNumero("frequencia_hz"),
            rotacao_rpm: obterNumero("rotacao_rpm"),
            voltage_v: obterNumero("voltage_v"),
            current_a: obterNumero("current_a"),
            temperature_c: obterNumero("temperature_c"),
            vibration_mm_s: obterNumero("vibration_mm_s")
        };

        mostrarTela(telas.carregamento);

        let quantidadePontos = 1;

        const animacao = document.getElementById("animacao-carregamento");

        const intervalo = setInterval(function () {
            quantidadePontos = quantidadePontos % 3 + 1;
            animacao.textContent = ".".repeat(quantidadePontos);
        }, 400);

        try {
            const [resposta] = await Promise.all([
                fetch(`${API_BASE_URL}/prever`, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(dados)
                }),
                new Promise(function (resolve) {
                    setTimeout(resolve, 3000);
                })
            ]);

            const resultado = await resposta.json();

            if (!resposta.ok) {
                throw new Error(resultado.erro || "Erro ao realizar previsão.");
            }

            dadosAnalise = resultado.dados_analise;

            exibirResultado(resultado);

            mostrarTela(telas.resultado);

        } catch (erro) {
            alert(erro.message);
            mostrarTela(telas.sensores);

        } finally {
            clearInterval(intervalo);
        }
    });


// EXIBIR RESULTADO DA INTELIGÊNCIA ARTIFICIAL
function exibirResultado(resultado) {
    const areaResultado = document.getElementById("resultado");

    const classificacoes = {
        normal: "Normal",
        low: "Baixo risco",
        moderate: "Risco moderado",
        high: "Alto risco"
    };

    areaResultado.innerHTML = "";

    const titulo = document.createElement("h3");

    titulo.textContent = classificacoes[resultado.classificacao]
        || resultado.classificacao;

    areaResultado.appendChild(titulo);
}


// SALVAR ANÁLISE NO BANCO
async function salvarAnalise(dados) {
    const resposta = await fetch(`${API_BASE_URL}/analises`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(dados)
    });

    const resultado = await resposta.json();

    if (!resposta.ok) {
        throw new Error(resultado.erro || "Erro ao salvar análise.");
    }

    alert("Análise salva com sucesso! ID: " + resultado.id_analise);

    mostrarTela(telas.inicial);
}

// CONFIRMAR ANÁLISE
document.getElementById("btn-confirmar")
    .addEventListener("click", async function () {
        if (!dadosAnalise) {
            alert("Não existe uma previsão para salvar.");
            return;
        }

        try {
            await salvarAnalise({
                dados_analise: dadosAnalise,
                classificacao_tecnico: dadosAnalise.classificacao_prevista,
                observacao_tecnico: "Resultado confirmado pelo técnico."
            });

        } catch (erro) {
            alert(erro.message);
        }
    });


// REPROVAR ANÁLISE
document.getElementById("btn-reprovar")
    .addEventListener("click", function () {
        mostrarTela(telas.avaliacao);
    });


// VOLTAR AO RESULTADO
document.getElementById("btn-voltar-resultado")
    .addEventListener("click", function () {
        mostrarTela(telas.resultado);
    });


// SALVAR AVALIAÇÃO DO TÉCNICO
document.getElementById("btn-salvar-avaliacao")
    .addEventListener("click", async function () {
        if (!dadosAnalise) {
            alert("Não existe uma previsão para avaliar.");
            return;
        }

        const classificacaoTecnico =
            document.getElementById("classificacao_tecnico").value;

        const observacaoTecnico =
            document.getElementById("observacao_tecnico").value.trim();

        if (!classificacaoTecnico) {
            alert("Selecione a classificação do técnico.");
            return;
        }

        if (!observacaoTecnico) {
            alert("Informe a observação do técnico.");
            return;
        }

        try {
            await salvarAnalise({
                dados_analise: dadosAnalise,
                classificacao_tecnico: classificacaoTecnico,
                observacao_tecnico: observacaoTecnico
            });

            document.getElementById("classificacao_tecnico").value = "";
            document.getElementById("observacao_tecnico").value = "";

        } catch (erro) {
            alert(erro.message);
        }
    });


// FORMATAR VALORES DO HISTÓRICO
function formatarValor(valor) {
    if (valor === null || valor === undefined || valor === "") {
        return "Não informado";
    }

    if (typeof valor === "number") {
        return valor.toLocaleString("pt-BR");
    }

    return valor;
}


// CRIAR CAMPO DO HISTÓRICO
function criarCampoHistorico(rotulo, valor) {
    const campo = document.createElement("div");
    campo.className = "campo-historico";

    const titulo = document.createElement("strong");
    titulo.textContent = rotulo + ": ";

    const conteudo = document.createElement("span");
    conteudo.textContent = formatarValor(valor);

    campo.appendChild(titulo);
    campo.appendChild(conteudo);

    return campo;
}


// CARREGAR HISTÓRICO DE ANÁLISES
async function carregarHistorico() {
    const lista = document.getElementById("lista-analises");

    lista.innerHTML = "<p>Carregando histórico...</p>";

    const classificacoes = {
        normal: "Normal",
        low: "Baixo risco",
        moderate: "Risco moderado",
        high: "Alto risco"
    };

    try {
        const resposta = await fetch(`${API_BASE_URL}/analises`);
        const resultado = await resposta.json();

        if (!resposta.ok) {
            throw new Error(resultado.erro || "Erro ao consultar histórico.");
        }

        lista.innerHTML = "";

        if (resultado.analises.length === 0) {
            lista.textContent = "Nenhuma análise foi registrada.";
            return;
        }

        resultado.analises.forEach(function (analise) {

            const cartao = document.createElement("article");
            cartao.className = "cartao-analise";

            const titulo = document.createElement("h3");
            titulo.textContent = `Análise #${analise.id}`;

            // DADOS NOMINAIS DO MOTOR
            const dadosNominais = document.createElement("div");
            dadosNominais.className = "grupo-historico";

            const tituloNominais = document.createElement("h4");
            tituloNominais.textContent = "Dados nominais do motor";

            dadosNominais.appendChild(tituloNominais);

            dadosNominais.appendChild(criarCampoHistorico(
                "Potência nominal (kW)",
                analise.potencia_nominal_kw
            ));

            dadosNominais.appendChild(criarCampoHistorico(
                "Tensão nominal (V)",
                analise.tensao_nominal_v
            ));

            dadosNominais.appendChild(criarCampoHistorico(
                "Corrente nominal (A)",
                analise.corrente_nominal_a
            ));

            dadosNominais.appendChild(criarCampoHistorico(
                "Frequência (Hz)",
                analise.frequencia_hz
            ));

            dadosNominais.appendChild(criarCampoHistorico(
                "Rotação (RPM)",
                analise.rotacao_rpm
            ));


            // DADOS MEDIDOS PELOS SENSORES
            const dadosSensores = document.createElement("div");
            dadosSensores.className = "grupo-historico";

            const tituloSensores = document.createElement("h4");
            tituloSensores.textContent = "Dados medidos pelos sensores";

            dadosSensores.appendChild(tituloSensores);

            dadosSensores.appendChild(criarCampoHistorico(
                "Tensão medida (V)",
                analise.voltage_v
            ));

            dadosSensores.appendChild(criarCampoHistorico(
                "Corrente medida (A)",
                analise.current_a
            ));

            dadosSensores.appendChild(criarCampoHistorico(
                "Temperatura (°C)",
                analise.temperature_c
            ));

            dadosSensores.appendChild(criarCampoHistorico(
                "Vibração (mm/s)",
                analise.vibration_mm_s
            ));


            // COMPARAÇÃO ENTRE MACHINE LEARNING E TÉCNICO
            const comparacao = document.createElement("div");
            comparacao.className = "comparacao-classificacoes";


            // CARTÃO DA INTELIGÊNCIA ARTIFICIAL
            const previsao = document.createElement("div");
            previsao.className = "classificacao-historico";

           const tituloPrevisao = document.createElement("h4");
           tituloPrevisao.textContent = "Machine Learning";

           previsao.appendChild(tituloPrevisao);

           previsao.appendChild(criarCampoHistorico(
               "Classificação",
               classificacoes[analise.classificacao_prevista]
                   || analise.classificacao_prevista
            ));

           previsao.appendChild(criarCampoHistorico(
               "Data e hora da análise",
               analise.data_hora_previsao
            ));


            // CARTÃO DA AVALIAÇÃO DO TÉCNICO
            const avaliacao = document.createElement("div");
            avaliacao.className = "classificacao-historico";

            const tituloAvaliacao = document.createElement("h4");
            tituloAvaliacao.textContent = "Avaliação do técnico";

            avaliacao.appendChild(tituloAvaliacao);

            avaliacao.appendChild(criarCampoHistorico(
                "Classificação",
                analise.classificacao_tecnico
                    ? classificacoes[analise.classificacao_tecnico]
                    : "Não avaliada"
            ));

            avaliacao.appendChild(criarCampoHistorico(
                "Data e hora",
                analise.data_hora_avaliacao
                    ? analise.data_hora_avaliacao
                    : "Não registrada"
            ));

            avaliacao.appendChild(criarCampoHistorico(
                "Observação",
                analise.observacao_tecnico
            ));


            // MONTAR COMPARAÇÃO
            comparacao.appendChild(previsao);
            comparacao.appendChild(avaliacao);


            // MONTAR CARTÃO COMPLETO
            cartao.appendChild(titulo);
            cartao.appendChild(dadosNominais);
            cartao.appendChild(dadosSensores);
            cartao.appendChild(comparacao);

            lista.appendChild(cartao);
        });

    } catch (erro) {
        lista.textContent = erro.message;
    }
}


// VOLTAR AO INÍCIO
document.getElementById("btn-voltar-historico")
    .addEventListener("click", function () {
        mostrarTela(telas.inicial);
    });


// VALIDAÇÃO DOS CAMPOS EM PORTUGUÊS
document.querySelectorAll("input[required], select[required], textarea[required]")
    .forEach(function (campo) {

        campo.addEventListener("invalid", function () {
            if (campo.validity.valueMissing) {
                campo.setCustomValidity("Por favor, preencha este campo.");
            }
        });

        campo.addEventListener("input", function () {
            campo.setCustomValidity("");
        });

        campo.addEventListener("change", function () {
            campo.setCustomValidity("");
        });

    });
