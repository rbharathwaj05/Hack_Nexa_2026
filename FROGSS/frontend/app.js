/* ================================
   Frontend app.js — Wired to backend
   Uses endpoints: /message, /analytics/summary, /analytics/alerts, /actions/log, /test-nlp
   ================================ */

// Detect API URL based on environment
const API_BASE_URL = window.location.hostname === 'localhost' 
    ? 'http://localhost:8000' 
    : `http://${window.location.hostname}:8000`;

// DOM refs (match ids in index.html)
const chatDisplay = document.getElementById('chatDisplay');
const customerIdEl = document.getElementById('customerId');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const testNlpBtn = document.getElementById('testNlpBtn');
const nlpResultsEl = document.getElementById('nlpResults');
const activeOrdersEl = document.getElementById('activeOrders');
const totalRevenueEl = document.getElementById('totalRevenue');
const productCountEl = document.getElementById('productCount');
const criticalAlertsEl = document.getElementById('criticalAlerts');
const totalEventsEl = document.getElementById('totalEvents');
const criticalCountEl = document.getElementById('criticalCount');
const highCountEl = document.getElementById('highCount');
const mediumCountEl = document.getElementById('mediumCount');
const lowCountEl = document.getElementById('lowCount');
const alertsListEl = document.getElementById('alertsList');
const actionLogTable = document.getElementById('actionLogTable');
// Voice settings - Always enabled by default
const autoVoiceEnabled = true; // Always true - voice is always on
let currentUtterance = null;

// initialize
document.addEventListener('DOMContentLoaded', () => {
    bindEvents();
    addSystemMessage('🤖 Connected to FROGSS backend');
    pollAnalytics();
    fetchActionLog();
    setInterval(pollAnalytics, 5000);
    setInterval(fetchActionLog, 7000);
    
    // Load voices
    if ('speechSynthesis' in window) {
        loadVoices();
        window.speechSynthesis.onvoiceschanged = loadVoices;
    }
});

function bindEvents() {
    if (sendBtn) sendBtn.addEventListener('click', sendMessage);
    if (messageInput) messageInput.addEventListener('keypress', (e) => { 
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    if (testNlpBtn) testNlpBtn.addEventListener('click', testNLP);
}

// =============================
// Voice Functions
// =============================

let availableVoices = [];

function loadVoices() {
    if ('speechSynthesis' in window) {
        availableVoices = window.speechSynthesis.getVoices();
        console.log('Available voices:', availableVoices.map(v => v.name).join(', '));
    }
}

// Voice is always enabled - no toggle needed

function speakText(text, force = false) {
    if (!('speechSynthesis' in window)) {
        console.log('Speech synthesis not supported in this browser');
        return;
    }
    
    // Voice is always enabled, so we always speak (unless force is false and text is empty)
    
    // Clean text - remove HTML tags and special characters
    const cleanText = text.replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').trim();
    
    if (!cleanText || cleanText.length < 3) {
        return;
    }
    
    // Cancel any ongoing speech
    window.speechSynthesis.cancel();
    
    const utterance = new SpeechSynthesisUtterance(cleanText);
    
    // Try to find a female voice
    let femaleVoice = null;
    const femaleKeywords = ['zira', 'hazel', 'susan', 'karen', 'samantha', 'victoria', 'female', 'woman'];
    
    // First try: find voice with female keywords
    for (const voice of availableVoices) {
        const voiceName = voice.name.toLowerCase();
        if (femaleKeywords.some(keyword => voiceName.includes(keyword))) {
            femaleVoice = voice;
            break;
        }
    }
    
    // Second try: prefer English female voices
    if (!femaleVoice) {
        for (const voice of availableVoices) {
            if (voice.lang.startsWith('en') && voice.gender === 'female') {
                femaleVoice = voice;
                break;
            }
        }
    }
    
    // Third try: use English voice (often second voice is female on Windows)
    if (!femaleVoice && availableVoices.length > 1) {
        const enVoices = availableVoices.filter(v => v.lang.startsWith('en'));
        femaleVoice = enVoices.length > 1 ? enVoices[1] : enVoices[0] || availableVoices[1];
    }
    
    if (femaleVoice) {
        utterance.voice = femaleVoice;
        console.log('Using voice:', femaleVoice.name);
    }
    
    // Configure speech properties
    utterance.rate = 0.95;  // Slightly slower for clarity
    utterance.pitch = 1.0;
    utterance.volume = 1.0;
    utterance.lang = 'en-US';
    
    // Event handlers
    utterance.onstart = () => {
        console.log('Voice started speaking');
    };
    
    utterance.onend = () => {
        console.log('Voice finished speaking');
        currentUtterance = null;
    };
    
    utterance.onerror = (e) => {
        console.error('Voice error:', e);
        currentUtterance = null;
    };
    
    currentUtterance = utterance;
    window.speechSynthesis.speak(utterance);
}

// =============================
// Message Functions
// =============================

async function sendMessage() {
    const customer_id = (customerIdEl && customerIdEl.value) ? customerIdEl.value : 'anonymous';
    const message = messageInput.value?.trim();
    if (!message) return;

    addUserMessage(message);
    messageInput.value = '';

    try {
        const resp = await fetch(`${API_BASE_URL}/message`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ customer_id, message })
        });

        if (!resp.ok) {
            const errText = await resp.text();
            throw new Error(`Backend error: ${resp.status} ${errText}`);
        }

        const data = await resp.json();

        const action = data.action || 'NO_OP';
        const reason = data.reason || '';
        const intent = data.intent || '';
        const confidence = data.confidence ?? null;
        const geminiResponse = data.gemini_response || null;

        // If Gemini response available (for delivery issues), show it with voice
        if (geminiResponse) {
            addAssistantMessage(escapeHtml(geminiResponse), true); // true = auto-speak
        } else {
            addAssistantMessage(`Action: ${escapeHtml(action)} — ${escapeHtml(reason)}${intent ? ` (intent: ${escapeHtml(intent)} @${(confidence||0).toFixed(2)})` : ''}`, false);
        }

        // refresh logs and analytics
        fetchActionLog();
        pollAnalytics();

    } catch (err) {
        console.error(err);
        addAssistantMessage(`Error: ${escapeHtml(err.message)}`, false);
    }
}

function addUserMessage(text) {
    const el = document.createElement('div');
    el.className = 'mb-2';
    el.innerHTML = `<div class="text-end"><span class="badge bg-primary">You</span></div><div class="p-2 mt-1 bg-primary text-white rounded">${escapeHtml(text)}</div>`;
    chatDisplay.appendChild(el);
    chatDisplay.scrollTop = chatDisplay.scrollHeight;
}

function addAssistantMessage(text, autoSpeak = null) {
    const el = document.createElement('div');
    el.className = 'mb-2';
    
    // Use global setting if not specified
    const shouldSpeak = autoSpeak !== null ? autoSpeak : autoVoiceEnabled;
    
    // Add voice replay button (only for meaningful responses)
    const voiceBtn = (text && text.length > 10) 
        ? `<button class="btn btn-sm btn-outline-primary ms-2" onclick="speakText('${escapeHtml(text).replace(/'/g, "\\'").replace(/\n/g, ' ')}', true)" title="Replay Voice">🔊</button>` 
        : '';
    
    el.innerHTML = `<div class="text-start"><span class="badge bg-info">Agent</span>${voiceBtn}</div><div class="p-2 mt-1 bg-light rounded border">${escapeHtml(text)}</div>`;
    chatDisplay.appendChild(el);
    chatDisplay.scrollTop = chatDisplay.scrollHeight;
    
    // Auto-speak if enabled and text is meaningful
    if (shouldSpeak && text && text.length > 10) {
        // Small delay to ensure DOM is updated
        setTimeout(() => speakText(text, true), 100);
    }
}

function addSystemMessage(text) {
    const el = document.createElement('div');
    el.className = 'mb-2';
    el.innerHTML = `<div class="p-2 bg-white rounded border"><em>${escapeHtml(text)}</em></div>`;
    chatDisplay.appendChild(el);
    chatDisplay.scrollTop = chatDisplay.scrollHeight;
}

// =============================
// Analytics Functions
// =============================

async function pollAnalytics() {
    try {
        const response = await fetch(`${API_BASE_URL}/analytics/summary`);
        if (!response.ok) return;

        const data = await response.json();
        updateBusinessDashboard(data);
    } catch (error) {
        console.error('Analytics poll error:', error);
    }
}

function updateBusinessDashboard(data) {
    // Update KPIs
    if (activeOrdersEl) activeOrdersEl.textContent = data.business_metrics?.active_orders || 15;
    if (totalRevenueEl) totalRevenueEl.textContent = `$${(data.business_metrics?.total_revenue || 4500).toFixed(1)}K`;
    if (productCountEl) productCountEl.textContent = data.business_metrics?.product_count || 5;
    if (criticalAlertsEl) criticalAlertsEl.textContent = data.critical_count || 0;

    // Update event counts
    if (totalEventsEl) totalEventsEl.textContent = data.total_events || 0;
    if (criticalCountEl) criticalCountEl.textContent = data.critical_count || 0;
    if (highCountEl) highCountEl.textContent = data.high_count || 0;
    if (mediumCountEl) mediumCountEl.textContent = data.medium_count || 0;
    if (lowCountEl) lowCountEl.textContent = data.low_count || 0;

    // Update alerts
    if (alertsListEl) {
        alertsListEl.innerHTML = '';
        const alerts = data.business_metrics?.alerts || [];
        if (alerts.length === 0) {
            alertsListEl.innerHTML = '<div class="text-muted">No active alerts</div>';
        } else {
            alerts.forEach(a => {
                const it = document.createElement('div');
                it.className = 'alert-item';
                it.innerHTML = `<strong>${escapeHtml(a.event_type || a.title || '')}</strong><div>${escapeHtml(a.description || a.message || '')}</div><div class="small text-muted">${escapeHtml(a.timestamp || '')}</div>`;
                alertsListEl.appendChild(it);
            });
        }
    }
}

// =============================
// Log Functions
// =============================

async function fetchActionLog() {
    try {
        const resp = await fetch(`${API_BASE_URL}/actions/log`);
        if (!resp.ok) return;
        const rows = await resp.json();
        if (actionLogTable) {
            actionLogTable.innerHTML = '';
            rows.forEach(r => {
                const tr = document.createElement('tr');
                tr.innerHTML = `<td>${escapeHtml(r.timestamp||'')}</td><td>${escapeHtml(r.action||'')}</td><td>${escapeHtml(r.customer_id||'')}</td><td>${escapeHtml(r.reason||'')}</td><td>${r.success ? 'OK' : 'FAIL'}</td>`;
                actionLogTable.appendChild(tr);
            });
        }
    } catch (e) {
        console.error('fetchActionLog', e);
    }
}

// =============================
// NLP Test
// =============================

async function testNLP() {
    try {
        const resp = await fetch(`${API_BASE_URL}/test-nlp`);
        if (!resp.ok) throw new Error('NLP test failed');
        const j = await resp.json();
        if (nlpResultsEl) nlpResultsEl.innerText = JSON.stringify(j, null, 2);
    } catch (e) {
        if (nlpResultsEl) nlpResultsEl.innerText = `Error: ${e.message}`;
    }
}

// =============================
// Utility Functions
// =============================

function escapeHtml(text) { 
    if (text === null || text === undefined) return ''; 
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
