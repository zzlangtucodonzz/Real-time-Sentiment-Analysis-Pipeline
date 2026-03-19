/**
 * script.js — Chart.js Initialization & Data Layer for SentimentPipeline Dashboard
 *
 * Charts start with empty datasets and are populated via fetchDashboardData().
 * Wire fetchDashboardData() to your backend API when ready.
 */

const CHART_COLORS = {
    positive: '#10b981',
    negative: '#f43f5e',
    neutral: '#64748b',
    brand: '#6366f1',
    brandLight: '#818cf8',
    gridLine: 'rgba(51, 65, 85, 0.3)',
    tickLabel: '#94a3b8',
};

const SHARED_SCALE_OPTIONS = {
    grid: { color: CHART_COLORS.gridLine, drawBorder: false },
    ticks: { color: CHART_COLORS.tickLabel, font: { size: 11, family: 'Inter' } },
};

/* ── Chart instances (updated by fetchDashboardData) ── */
let donutChartInstance = null;
let trendChartInstance = null;
let sourceChartInstance = null;

/* ── Donut Chart (Dashboard Tab) ── */
function initDonutChart(data = { positive: 0, negative: 0, neutral: 0 }) {
    const ctx = document.getElementById('donutChart');
    if (!ctx) return;

    if (donutChartInstance) donutChartInstance.destroy();

    donutChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Positive', 'Negative', 'Neutral'],
            datasets: [{
                data: [data.positive, data.negative, data.neutral],
                backgroundColor: [CHART_COLORS.positive, CHART_COLORS.negative, CHART_COLORS.neutral],
                borderWidth: 0,
                hoverOffset: 6,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            cutout: '72%',
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: '#1e293b',
                    titleColor: '#e2e8f0',
                    bodyColor: '#94a3b8',
                    borderColor: '#334155',
                    borderWidth: 1,
                    padding: 10,
                    cornerRadius: 8,
                },
            },
        },
    });
}

/* ── Sentiment Trend Line Chart (Analytics Tab) ── */
function initTrendChart(positiveData = [], negativeData = []) {
    const ctx = document.getElementById('trendChart');
    if (!ctx) return;

    if (trendChartInstance) trendChartInstance.destroy();

    const hours = Array.from({ length: 24 }, (_, i) => `${String(i).padStart(2, '0')}:00`);

    trendChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
            labels: hours,
            datasets: [
                {
                    label: 'Positive',
                    data: positiveData,
                    borderColor: CHART_COLORS.positive,
                    backgroundColor: 'rgba(16, 185, 129, 0.08)',
                    fill: true,
                    tension: 0.4,
                    borderWidth: 2,
                    pointRadius: 0,
                    pointHoverRadius: 5,
                    pointHoverBackgroundColor: CHART_COLORS.positive,
                },
                {
                    label: 'Negative',
                    data: negativeData,
                    borderColor: CHART_COLORS.negative,
                    backgroundColor: 'rgba(244, 63, 94, 0.08)',
                    fill: true,
                    tension: 0.4,
                    borderWidth: 2,
                    pointRadius: 0,
                    pointHoverRadius: 5,
                    pointHoverBackgroundColor: CHART_COLORS.negative,
                },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: { mode: 'index', intersect: false },
            scales: {
                x: { ...SHARED_SCALE_OPTIONS, border: { display: false } },
                y: { ...SHARED_SCALE_OPTIONS, border: { display: false }, beginAtZero: true },
            },
            plugins: {
                legend: { labels: { color: CHART_COLORS.tickLabel, usePointStyle: true, pointStyle: 'circle', padding: 16, font: { size: 11, family: 'Inter' } } },
                tooltip: { backgroundColor: '#1e293b', titleColor: '#e2e8f0', bodyColor: '#94a3b8', borderColor: '#334155', borderWidth: 1, padding: 10, cornerRadius: 8 },
            },
        },
    });
}

/* ── Sentiment by Source Bar Chart (Analytics Tab) ── */
function initSourceChart(sources = [], positiveData = [], negativeData = [], neutralData = []) {
    const ctx = document.getElementById('sourceChart');
    if (!ctx) return;

    if (sourceChartInstance) sourceChartInstance.destroy();

    sourceChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: sources,
            datasets: [
                { label: 'Positive', data: positiveData, backgroundColor: CHART_COLORS.positive, borderRadius: 4, barPercentage: 0.6 },
                { label: 'Negative', data: negativeData, backgroundColor: CHART_COLORS.negative, borderRadius: 4, barPercentage: 0.6 },
                { label: 'Neutral',  data: neutralData,  backgroundColor: CHART_COLORS.neutral,  borderRadius: 4, barPercentage: 0.6 },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                x: { ...SHARED_SCALE_OPTIONS, border: { display: false }, stacked: true },
                y: { ...SHARED_SCALE_OPTIONS, border: { display: false }, stacked: true, beginAtZero: true },
            },
            plugins: {
                legend: { labels: { color: CHART_COLORS.tickLabel, usePointStyle: true, pointStyle: 'circle', padding: 16, font: { size: 11, family: 'Inter' } } },
                tooltip: { backgroundColor: '#1e293b', titleColor: '#e2e8f0', bodyColor: '#94a3b8', borderColor: '#334155', borderWidth: 1, padding: 10, cornerRadius: 8 },
            },
        },
    });
}

/* ── Data Fetching Stub ── */

/**
 * Fetch live dashboard data from the backend API.
 * Replace the endpoint URL with your actual API base URL.
 *
 * Expected response shape:
 * {
 *   stats: { totalProcessed, sentimentScore, modelAccuracy, todaysRuns, ... },
 *   distribution: { positive, negative, neutral },
 *   trend: { positive: number[], negative: number[] },
 *   sourceBreakdown: { sources: string[], positive: number[], negative: number[], neutral: number[] },
 *   headlines: [{ title, source, sentiment, timeAgo }],
 *   logs: [{ timestamp, level, message }]
 * }
 */
async function fetchDashboardData() {
    const API_BASE_URL = ''; // TODO: Set your backend API URL here

    if (!API_BASE_URL) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/api/dashboard`);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();

        updateStatCards(data.stats);
        updatePipelineLog(data.logs);
        updateHeadlines(data.headlines);

        initDonutChart(data.distribution);
        initTrendChart(data.trend.positive, data.trend.negative);
        initSourceChart(
            data.sourceBreakdown.sources,
            data.sourceBreakdown.positive,
            data.sourceBreakdown.negative,
            data.sourceBreakdown.neutral,
        );
    } catch (error) {
        const logContainer = document.getElementById('pipeline-log');
        if (logContainer) {
            logContainer.innerHTML = `<p class="text-rose-400">Failed to fetch dashboard data: ${error.message}</p>`;
        }
    }
}

/** Populate the 4 stat cards on the Dashboard tab. */
function updateStatCards(stats = {}) {
    const mapping = {
        'stat-total-processed': stats.totalProcessed,
        'stat-total-processed-delta': stats.totalProcessedDelta,
        'stat-sentiment-score': stats.sentimentScore,
        'stat-sentiment-trend': stats.sentimentTrend,
        'stat-model-accuracy': stats.modelAccuracy,
        'stat-todays-runs': stats.todaysRuns,
        'stat-last-run': stats.lastRun,
    };

    for (const [id, value] of Object.entries(mapping)) {
        const element = document.getElementById(id);
        if (element && value !== undefined) {
            element.textContent = value;
        }
    }
}

/** Render live pipeline log entries. */
function updatePipelineLog(logs = []) {
    const container = document.getElementById('pipeline-log');
    if (!container || logs.length === 0) return;

    const LEVEL_COLORS = {
        INFO: 'text-emerald-400',
        FETCH: 'text-blue-400',
        MODEL: 'text-purple-400',
        DB: 'text-amber-400',
        ERROR: 'text-rose-400',
    };

    container.innerHTML = logs
        .map(({ timestamp, level, message }) => {
            const colorClass = LEVEL_COLORS[level] || 'text-slate-400';
            return `<p><span class="text-slate-600">[${timestamp}]</span> <span class="${colorClass}">${level}</span> ${message}</p>`;
        })
        .join('');
}

/** Render live headline rows. */
function updateHeadlines(headlines = []) {
    const container = document.getElementById('headlines-list');
    if (!container || headlines.length === 0) return;

    const SENTIMENT_ICONS = {
        positive: 'fa-arrow-trend-up text-emerald-400',
        negative: 'fa-arrow-trend-down text-rose-400',
        neutral: 'fa-minus text-slate-500',
    };

    container.innerHTML = headlines
        .map(({ title, source, sentiment, timeAgo }) => {
            const iconClass = SENTIMENT_ICONS[sentiment] || SENTIMENT_ICONS.neutral;
            return `<div class="headline-row">
                <i class="fa-solid ${iconClass} w-5"></i>
                <span class="flex-1 text-sm text-slate-300">${title}</span>
                <span class="text-xs text-slate-500">${source}</span>
                <span class="text-xs text-slate-600">${timeAgo}</span>
            </div>`;
        })
        .join('');
}

/* ── Run Pipeline Button ── */
function initRunPipelineButton() {
    const button = document.getElementById('run-pipeline-btn');
    if (!button) return;

    button.addEventListener('click', async () => {
        button.disabled = true;
        button.innerHTML = '<i class="fa-solid fa-spinner fa-spin text-[10px]"></i> Running…';

        try {
            await fetchDashboardData();
        } finally {
            button.disabled = false;
            button.innerHTML = '<i class="fa-solid fa-play text-[10px]"></i> Run Pipeline';
        }
    });
}

/* ── Initialize on DOM Ready ── */
document.addEventListener('DOMContentLoaded', () => {
    initDonutChart();
    initTrendChart();
    initSourceChart();
    initRunPipelineButton();
    fetchDashboardData();
});
