/* Charts.js - ECharts chart rendering helpers */

const COLORS = ['#1890ff', '#13c2c2', '#52c41a', '#faad14', '#f5222d',
                '#722ed1', '#eb2f96', '#2f54eb', '#fa541c', '#a0d911'];

function initChart(domId) {
    const el = document.getElementById(domId);
    if (!el) return null;
    const chart = echarts.init(el);
    window.addEventListener('resize', () => chart.resize());
    return chart;
}

function renderLineChart(domId, title, xData, series, opts = {}) {
    const chart = initChart(domId);
    if (!chart) return;
    chart.setOption({
        title: { text: title, left: 'center', textStyle: { fontSize: 15, color: '#333' } },
        tooltip: { trigger: 'axis' },
        legend: opts.legend ? { data: opts.legend, bottom: 0 } : undefined,
        grid: { left: '8%', right: '5%', top: '18%', bottom: opts.legend ? '12%' : '8%' },
        xAxis: { type: 'category', data: xData, boundaryGap: false },
        yAxis: { type: 'value' },
        series: series.map((s, i) => ({
            name: s.name, type: 'line', data: s.data,
            smooth: true, color: s.color || COLORS[i],
            areaStyle: opts.area ? { opacity: 0.1 } : undefined,
        })),
    });
}

function renderBarChart(domId, title, xData, series, opts = {}) {
    const chart = initChart(domId);
    if (!chart) return;
    chart.setOption({
        title: { text: title, left: 'center', textStyle: { fontSize: 14 } },
        tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
        grid: { left: '15%', right: '10%', top: '18%', bottom: '5%' },
        xAxis: opts.horizontal ? { type: 'value' } : { type: 'category', data: xData, axisLabel: { rotate: opts.rotate || 0 } },
        yAxis: opts.horizontal ? { type: 'category', data: xData, inverse: true } : { type: 'value' },
        series: series.map((s, i) => ({
            name: s.name, type: 'bar', data: s.data,
            color: s.color || COLORS[i],
            barMaxWidth: 40,
            label: opts.showLabel ? { show: true, position: 'right' } : undefined,
        })),
    });
}

function renderPieChart(domId, title, data, opts = {}) {
    const chart = initChart(domId);
    if (!chart) return;
    chart.setOption({
        title: { text: title, left: 'center', textStyle: { fontSize: 14 } },
        tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
        legend: { orient: 'vertical', right: 5, top: 'middle', textStyle: { fontSize: 11 } },
        series: [{
            type: 'pie',
            radius: opts.radius || ['35%', '55%'],
            center: opts.center || ['40%', '55%'],
            data: data.map(d => ({ name: d.name, value: d.value })),
            label: { formatter: '{b}\n{d}%' },
            itemStyle: { borderRadius: 4, borderColor: '#fff', borderWidth: 2 },
        }],
    });
}

function renderMapChart(domId, title, data) {
    const chart = initChart(domId);
    if (!chart) return;
    const maxVal = Math.max(...data.map(d => d.value || d.sales || 0), 1);
    chart.setOption({
        title: { text: title, left: 'center', textStyle: { fontSize: 15 } },
        tooltip: { trigger: 'item' },
        visualMap: {
            min: 0, max: maxVal,
            left: 'left', bottom: 10,
            text: ['高', '低'], inRange: { color: ['#e0f3f8', '#abd9e9', '#74add1', '#4575b4', '#313695'] },
        },
        series: [{
            type: 'map', map: 'china', roam: true,
            label: { show: true, fontSize: 9 },
            data: data.map(d => ({ name: d.name, value: d.sales || d.value || 0 })),
        }],
    });
}

function renderScatterChart(domId, title, data, opts = {}) {
    const chart = initChart(domId);
    if (!chart) return;
    chart.setOption({
        title: { text: title, left: 'center', textStyle: { fontSize: 14 } },
        tooltip: {
            trigger: 'item',
            formatter: p => `用户${p.value[4]||''}<br/>最近: ${p.value[0]}天<br/>消费: ¥${p.value[1]}<br/>频率: ${p.value[2]}次`,
        },
        grid: { left: '12%', right: '5%', top: '18%', bottom: '8%' },
        xAxis: { type: 'value', name: '最近购买(天)', nameTextStyle: { fontSize: 11 } },
        yAxis: { type: 'value', name: '消费金额(元)', nameTextStyle: { fontSize: 11 } },
        series: [{
            type: 'scatter',
            data: data.map(d => [d.recency, d.monetary, d.frequency, d.monetary / 1000, d.user_id]),
            symbolSize: d => Math.sqrt(d[2]) * 8,
            itemStyle: { opacity: 0.6 },
        }],
    });
}

function renderHistogram(domId, title, data) {
    const chart = initChart(domId);
    if (!chart) return;
    chart.setOption({
        title: { text: title, left: 'center', textStyle: { fontSize: 14 } },
        tooltip: { trigger: 'axis' },
        grid: { left: '10%', right: '5%', top: '18%', bottom: '5%' },
        xAxis: { type: 'category', data: data.map(d => d.name) },
        yAxis: { type: 'value', name: '用户数' },
        series: [{
            type: 'bar', data: data.map(d => d.value),
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: '#83bff6' }, { offset: 1, color: '#188df0' },
            ]),
            barWidth: '50%',
        }],
    });
}
