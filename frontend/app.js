const API_URL = "http://127.0.0.1:8000/api";

async function carregarDashboard() {
    const resposta = await fetch( '${API_URL}/visao-geral');
    const dados = await resposta.json();

    renderizarCards(dados.ultimo_registro);
    renderizarGrafico(dados.meses, dados.graficos);

}

function renderizarCards(ultimo) {
    const container = document.getElementById("cards-kpi");

    if (!ultimo) {
        container.innerHTML = '<div class="card-kpi">Nenhum dado cadastrado no sistema ainda.</div>';
        return;
    }
    container.innerHTML = `
    <div class="card-kpi">
      <div>Giro de Leitos (${ultimo.mes_referencia})</div>
      <div class="valor-kpi">${ultimo.giro_leitos}</div>
    </div>
    <div class="card-kpi">
      <div>TMP PS (${ultimo.mes_referencia})</div>
      <div class="valor-kpi">${ultimo.tmp_ps} <small>dias</small></div>
    </div>
    <div class="card-kpi">
      <div>Fator de Utilização (${ultimo.mes_referencia})</div>
      <div class="valor-kpi">${ultimo.fator_utilizacao} <small>%</small></div>
    </div>
  `;
}

function renderizarGrafico(meses, graficos) {
    const chart = echarts.init(document.getElementById("grafico-principal"));
    chart.setOption({
        tooltip: { trigger: "axis"},
        legend: { bottom: 0},
        dataZoom: [{ type: "inside" }],
        xAxis: { type: "category", data: meses},
        yAxis: [
            { type: "value", name: "tempo (min)" },
            { type: "value", name: "NEDOCS (pontos)" }
        ],
        series: [
            {name: "LOS com internacao", type: "bar", data: graficos.los_com_internacao, itemStyle: {color: "#0b4f6c"}},
            {name: "LOS sem internacao", type: "bar", data: graficos.los_sem_internacao, itemStyle: { color: "#0ea5e9"}},
            {name: "Mediana NEDOCS", type: "line", yAxisIndex: 1, data: graficos.nedocs, itemStyle: { color: "#f59e0b"}}
        ]
    });
}
    function mudarAba(aba) {
        document.querySelectorAll(".aba").forEach(btn => btn.classList.remove("ativa"));
        event.target.classList.add("ativa");

    }
    carregarDashboard();
