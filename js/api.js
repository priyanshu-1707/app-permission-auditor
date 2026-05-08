/**
 * api.js — App Permission Auditor
 * Central API client: handles all calls to Flask backend at localhost:5000
 * Include this in index.html before the closing </body> tag
 */

const API_BASE = 'http://localhost:5001/api';

// ─── Auth helpers ─────────────────────────────────────────────────────────────
const Auth = {
    getToken()       { return localStorage.getItem('apa_token'); },
    getUser()        { try { return JSON.parse(localStorage.getItem('apa_user')); } catch { return null; } },
    isLoggedIn()     { return !!this.getToken(); },
    logout() {
        localStorage.removeItem('apa_token');
        localStorage.removeItem('apa_user');
        window.location.href = 'login.html';
    },
    headers() {
        return {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${this.getToken()}`,
        };
    },
};

// ─── Core fetch wrapper ───────────────────────────────────────────────────────
async function apiCall(method, path, body = null, isFormData = false) {
    const options = { method, headers: Auth.headers() };
    if (isFormData) {
        delete options.headers['Content-Type'];   // let browser set multipart boundary
        options.body = body;
    } else if (body) {
        options.body = JSON.stringify(body);
    }

    try {
        const res  = await fetch(`${API_BASE}${path}`, options);
        const data = await res.json();
        if (res.status === 401) { Auth.logout(); return; }
        return { ok: res.ok, status: res.status, data };
    } catch (e) {
        return { ok: false, status: 0, data: { error: 'Server not reachable. Start Flask: python app.py' } };
    }
}

// ─── Scan API ─────────────────────────────────────────────────────────────────
const ScanAPI = {
    async uploadAPK(file, onProgress) {
        const form = new FormData();
        form.append('apk', file);
        return apiCall('POST', '/scan/upload', form, true);
    },

    async getDemoApps() {
        // Get all demo apps without authentication
        try {
            const response = await fetch(`${API_BASE}/scan/demo`, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json'
                }
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('getDemoApps error:', error);
            return { 
                success: false, 
                error: error.message,
                demo_apps: []
            };
        }
    },

    async getDemoApp(demoId) {
        // Get a specific demo app (0-3)
        try {
            const response = await fetch(`${API_BASE}/scan/demo/${demoId}`, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json'
                }
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error(`getDemoApp(${demoId}) error:`, error);
            return { 
                success: false, 
                error: error.message
            };
        }
    },

    async getHistory() {
        return apiCall('GET', '/scan/history');
    },

    async getScan(scanId) {
        return apiCall('GET', `/scan/${scanId}`);
    },

    async deleteScan(scanId) {
        return apiCall('DELETE', `/scan/${scanId}`);
    },
};

// ─── Report API ───────────────────────────────────────────────────────────────
const ReportAPI = {
    async generate(scanId) {
        return apiCall('POST', `/report/generate/${scanId}`);
    },

    downloadURL(scanId, format) {
        return `${API_BASE}/report/download/${scanId}?format=${format}&token=${Auth.getToken()}`;
    },

    async list() {
        return apiCall('GET', '/report/list');
    },
};

// ─── Admin API ────────────────────────────────────────────────────────────────
const AdminAPI = {
    async getStats()         { return apiCall('GET', '/admin/stats'); },
    async getUsers()         { return apiCall('GET', '/admin/users'); },
    async deleteUser(userId) { return apiCall('DELETE', `/admin/users/${userId}`); },
    async getAllScans()       { return apiCall('GET', '/admin/scans'); },
    async getLogs()          { return apiCall('GET', '/admin/logs'); },
    async addTracker(data)   { return apiCall('POST', '/admin/tracker/add', data); },
};

// ─── File Inspector API (File Metadata + VirusTotal) ──────────────────────────
const FileInspectorAPI = {
    async analyzeFile(scanId) {
        return apiCall('POST', `/inspector/analyze/${scanId}`);
    },

    async getHistory(limit = 20) {
        return apiCall('GET', `/inspector/history?limit=${limit}`);
    },

    async getInspection(inspectId) {
        return apiCall('GET', `/inspector/${inspectId}`);
    },

    async deleteInspection(inspectId) {
        return apiCall('DELETE', `/inspector/${inspectId}`);
    },

    async compareFiles(inspectId1, inspectId2) {
        return apiCall('POST', '/inspector/compare', {
            inspect_id_1: inspectId1,
            inspect_id_2: inspectId2
        });
    },

    async bulkImportInspections() {
        return apiCall('POST', '/inspector/bulk-import');
    },
};

// ─── UI Toast ─────────────────────────────────────────────────────────────────
function showToast(msg, type = 'info') {
    let toast = document.getElementById('_apiToast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = '_apiToast';
        toast.style.cssText = `
            position:fixed; bottom:24px; right:24px; z-index:9999;
            padding:13px 20px; border-radius:10px; font-size:14px;
            font-family:'Poppins',sans-serif; font-weight:500;
            max-width:340px; box-shadow:0 8px 24px rgba(0,0,0,0.15);
            transition:all 0.35s ease; opacity:0; pointer-events:none;`;
        document.body.appendChild(toast);
    }
    const colors = { info:'#3B82F6', success:'#10B981', error:'#EF4444', warning:'#F59E0B' };
    toast.style.background = colors[type] || colors.info;
    toast.style.color      = 'white';
    toast.textContent      = msg;
    toast.style.opacity    = '1';
    toast.style.transform  = 'translateY(0)';
    clearTimeout(toast._timer);
    toast._timer = setTimeout(() => { toast.style.opacity = '0'; }, 3500);
}

// ─── Main APK scan flow (wires to real Flask backend) ────────────────────────
async function realScan(fileOrName) {
    const isFile = fileOrName instanceof File;

    // Show processing steps
    updatePipelineStep(1);
    showToast(isFile ? `📦 Uploading: ${fileOrName.name}` : `🔍 Looking up: ${fileOrName}`, 'info');

    let result;

    if (isFile) {
        updatePipelineStep(2);
        showToast('⚙️ Androguard analyzing APK...', 'info');
        result = await ScanAPI.uploadAPK(fileOrName);
    } else {
        // Demo mode — call backend with a fake/demo flag or fallback to AI simulation
        showToast('ℹ️ Name-based scan uses AI simulation (no real APK)', 'warning');
        await sleep(400);
        return handleAppNameScan(fileOrName);   // falls back to existing AI simulation
    }

    updatePipelineStep(3);

    if (!result.ok) {
        showToast(`❌ ${result.data.error || 'Scan failed'}`, 'error');
        updatePipelineStep(0);
        return;
    }

    updatePipelineStep(4);
    const data = result.data;

    // Normalise backend response to same shape the UI expects
    const scanData = {
        appName:          data.metadata?.app_name || 'Unknown',
        packageName:      data.metadata?.package  || '',
        version:          data.metadata?.version_name || 'N/A',
        permissions:      (data.perm_summary?.high_permissions || [])
                            .concat(data.perm_summary?.medium_permissions || [])
                            .concat(data.perm_summary?.low_permissions    || [])
                            .map(p => ({ name: p.name, risk: p.risk, reason: p.reason })),
        trackers:         (data.tracker_summary?.trackers || [])
                            .map(t => ({ name: t.name, category: t.category, company: t.company })),
        riskScore:        data.risk?.score || 0,
        riskLevel:        data.risk?.level || 'LOW',
        dataDestinations: data.urls?.slice(0,5) || [],
        encryptionStatus: 'TLS 1.3',
        summary:          data.risk?.recommendation || '',
        scanId:           data.scan_id,
    };

    currentScanData = scanData;
    updatePipelineStep(5);

    showToast(`✅ Real scan complete! Risk: ${scanData.riskScore}/10`, scanData.riskLevel === 'HIGH' ? 'error' : 'success');

    // Populate all modules
    populatePermissions(scanData);
    populateTrackers(scanData);
    populateNetwork(scanData);
    populateRiskScore(scanData);
    populateReports(scanData);

    // Generate report on backend
    if (scanData.scanId) {
        await ReportAPI.generate(scanData.scanId);
    }

    // Update history
    const histEntry = { ...scanData, scanDate: new Date().toLocaleDateString() };
    scanHistory.unshift(histEntry);
    localStorage.setItem('scanHistory', JSON.stringify(scanHistory.slice(0,20)));
    updateDashboard();

    showModule2('permissions');
}

// ─── Override handleAPKFile to use real backend ───────────────────────────────
// This replaces the simulation-only version in index.html
window.addEventListener('load', () => {
    const zone = document.getElementById('uploadZone');
    if (zone) {
        // Replace drop handler
        zone.ondrop = async (e) => {
            e.preventDefault();
            zone.style.borderColor = 'var(--border)';
            zone.style.background  = 'transparent';
            const file = e.dataTransfer.files[0];
            if (file) realScan(file);
        };
        zone.onclick = () => {
            const input  = document.createElement('input');
            input.type   = 'file';
            input.accept = '.apk,.xapk,.apks';
            input.onchange = (e) => { if (e.target.files[0]) realScan(e.target.files[0]); };
            input.click();
        };
    }

    // Load real scan history from backend if logged in
    if (Auth.isLoggedIn()) {
        loadRealHistory();
        showUserInfo();
    }
});

async function loadRealHistory() {
    const res = await ScanAPI.getHistory();
    if (res?.ok && res.data.scans?.length) {
        scanHistory = res.data.scans.map(s => ({
            appName:    s.metadata?.app_name || s.file_name,
            packageName:s.metadata?.package  || '',
            riskScore:  s.risk?.score || 0,
            riskLevel:  s.risk?.level || 'LOW',
            permissions:{ length: s.perm_summary?.total || 0 },
            trackers:   { length: s.tracker_summary?.total || 0 },
            scanDate:   new Date(s.scanned_at).toLocaleDateString(),
            scanId:     s._id,
        }));
        updateDashboard();
    }
}

function showUserInfo() {
    const user = Auth.getUser();
    if (!user) return;
    // Update sidebar user display
    const nameEl = document.querySelector('.nav-text[data-user-name]') ||
                   (() => {
                       // Find the sidebar user name element and update it
                       document.querySelectorAll('.nav-text').forEach(el => {
                           if (el.textContent.trim() === 'Student') {
                               el.textContent    = user.name;
                               el.dataset.userName = 'true';
                           }
                       });
                   })();

    // Add logout button to sidebar bottom
    const sidebar = document.getElementById('sidebar');
    if (sidebar && !document.getElementById('logoutBtn')) {
        const btn = document.createElement('button');
        btn.id    = 'logoutBtn';
        btn.style.cssText = `
            margin:8px 16px; padding:8px 16px; width:calc(100% - 32px);
            background:rgba(239,68,68,0.1); color:#EF4444; border:none;
            border-radius:8px; cursor:pointer; font-family:'Poppins',sans-serif;
            font-size:13px; font-weight:500; transition:all 0.3s; text-align:left;`;
        btn.innerHTML = '🚪 <span class="nav-text">Logout</span>';
        btn.onclick   = () => Auth.logout();
        sidebar.appendChild(btn);
    }
}

// ─── Override export to use real backend download URLs ────────────────────────
function exportReport(format) {
    if (!currentScanData) { showToast('⚠️ Scan an app first', 'warning'); return; }

    if (currentScanData.scanId && format !== 'json_local') {
        // Use real backend download
        const url = ReportAPI.downloadURL(currentScanData.scanId, format);
        window.open(url, '_blank');
        showToast(`📄 Downloading ${format.toUpperCase()} report...`, 'success');
        return;
    }

    // Fallback: client-side export (same as before)
    if (format === 'json' || format === 'json_local') {
        const blob = new Blob([JSON.stringify(currentScanData, null, 2)], { type:'application/json' });
        const a    = document.createElement('a');
        a.href     = URL.createObjectURL(blob);
        a.download = `${currentScanData.appName}_report.json`;
        a.click();
        showToast('📄 JSON report downloaded', 'success');
    }
}

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }
