
function calcularJuros() {
    const P = parseFloat(document.getElementById('capital').value) || 0;
    const PMT = parseFloat(document.getElementById('investimento_mensal').value) || 0;
    const taxaAnual = parseFloat(document.getElementById('taxa').value) || 0;
    const anos = parseFloat(document.getElementById('tempo').value) || 0;

    if (anos <= 0) {
        document.getElementById('resultado').innerText = "Por favor, insira um tempo válido.";
        return;
    }

    const i = (taxaAnual / 100) / 12; // Taxa mensal
    const n = anos * 12; // Total de meses

    // Valor Futuro do Capital Inicial
    const FV_capital = P * Math.pow((1 + i), n);

    // Valor Futuro dos Aportes Mensais (Fórmula da Anuidade)
    let FV_aportes = 0;
    if (i > 0) {
        FV_aportes = PMT * ((Math.pow((1 + i), n) - 1) / i) * (1 + i);
    } else {
        FV_aportes = PMT * n;
    }

    const total = FV_capital + FV_aportes;
    
    document.getElementById('resultado').innerText = "Total Estimado: R$ " + total.toLocaleString('pt-BR', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}
