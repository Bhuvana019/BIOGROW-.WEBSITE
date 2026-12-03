const API_BASE =
  window.location.protocol === 'file:' ? 'http://127.0.0.1:5000' : '';

const UNIT_TO_HA = {
  Hectares: 1.0,
  Acres: 0.40468564224,
  Cents: 0.0040468564224,
};

let allCrops = [];
let activeCategory = 'All';
let toastTimer = null;

const form = document.getElementById('calculatorForm');
const cropSelect = document.getElementById('cropSelect');
const fertilizerSelect = document.getElementById('fertilizerSelect');
const landAreaInput = document.getElementById('landAreaInput');
const landUnitSelect = document.getElementById('landUnitSelect');
const compatibilityHint = document.getElementById('compatibilityHint');
const liveConversion = document.getElementById('liveConversion');
const formError = document.getElementById('formError');
const resetBtn = document.getElementById('resetBtn');
const calculateBtn = document.getElementById('calculateBtn');

const resultPlaceholder = document.getElementById('resultPlaceholder');
const resultContent = document.getElementById('resultContent');
const cropsGrid = document.getElementById('cropsGrid');
const cropFilterPills = document.getElementById('cropFilterPills');
const cropSearchInput = document.getElementById('cropSearchInput');
const fertilizersGrid = document.getElementById('fertilizersGrid');
const historyBody = document.getElementById('historyBody');
const historySummary = document.getElementById('historySummary');
const clearHistoryBtn = document.getElementById('clearHistoryBtn');
const toastEl = document.getElementById('toast');

const navToggle = document.getElementById('navToggle');
const navLinks = document.getElementById('navLinks');

// Mobile navigation toggle
navToggle.addEventListener('click', () => {
  const isOpen = navLinks.classList.toggle('open');
  navToggle.setAttribute('aria-expanded', String(isOpen));
});

// Close mobile menu when a link is clicked & update active state
document.querySelectorAll('.nav-link').forEach((link) => {
  link.addEventListener('click', () => {
    navLinks.classList.remove('open');
    navToggle.setAttribute('aria-expanded', 'false');
    document.querySelectorAll('.nav-link').forEach((l) => l.classList.remove('active'));
    link.classList.add('active');
  });
});

// Focus crop select when Start Calculating is clicked
document.getElementById('startCalculatingBtn').addEventListener('click', () => {
  setTimeout(() => cropSelect.focus(), 450);
});

// Scroll reveal observer
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.1 }
);

document.querySelectorAll('.reveal').forEach((el) => revealObserver.observe(el));

function showToast(message) {
  toastEl.textContent = message;
  toastEl.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    toastEl.hidden = true;
  }, 2600);
}

function showError(msg) {
  formError.textContent = msg;
  formError.hidden = false;
}

function clearError() {
  formError.textContent = '';
  formError.hidden = true;
}

function escapeHtml(value) {
  const div = document.createElement('div');
  div.textContent = value ?? '';
  return div.innerHTML;
}

function updateLiveConversion() {
  const area = parseFloat(landAreaInput.value);
  const unit = landUnitSelect.value;
  if (Number.isNaN(area) || area <= 0 || area > 100000 || !UNIT_TO_HA[unit]) {
    liveConversion.hidden = true;
    return;
  }

  const ha = area * UNIT_TO_HA[unit];
  const acres = ha / UNIT_TO_HA.Acres;
  const cents = ha / UNIT_TO_HA.Cents;

  liveConversion.textContent = `Equivalent Area: ${ha.toFixed(4)} Hectares • ${acres.toFixed(3)} Acres • ${cents.toFixed(1)} Cents`;
  liveConversion.hidden = false;
}

function updateCompatibilityHint() {
  const cropId = cropSelect.value;
  const fertId = fertilizerSelect.value;
  if (!cropId || !fertId || allCrops.length === 0) {
    compatibilityHint.hidden = true;
    return;
  }

  const cropObj = allCrops.find((c) => c.id === cropId);
  if (!cropObj) {
    compatibilityHint.hidden = true;
    return;
  }

  if (cropObj.suitable_biofertilizers.includes(fertId)) {
    compatibilityHint.className = 'compatibility-hint good';
    compatibilityHint.textContent = `Recommended match: ${fertId} has a verified dosage rate for ${cropObj.name}.`;
  } else {
    compatibilityHint.className = 'compatibility-hint warn';
    compatibilityHint.textContent = `Note: ${fertId} is generally not standard for ${cropObj.name} (suitable: ${cropObj.suitable_biofertilizers.join(', ')}).`;
  }
  compatibilityHint.hidden = false;
}

cropSelect.addEventListener('change', updateCompatibilityHint);
fertilizerSelect.addEventListener('change', updateCompatibilityHint);
landAreaInput.addEventListener('input', updateLiveConversion);
landUnitSelect.addEventListener('change', updateLiveConversion);

function getFilteredCrops() {
  const q = cropSearchInput.value.trim().toLowerCase();
  return allCrops.filter((crop) => {
    const matchesCat = activeCategory === 'All' || crop.category === activeCategory;
    if (!matchesCat) return false;
    if (!q) return true;
    const haystack = [
      crop.name,
      crop.scientific_name,
      crop.category,
      crop.description,
      ...crop.suitable_biofertilizers,
    ]
      .join(' ')
      .toLowerCase();
    return haystack.includes(q);
  });
}

function renderCrops() {
  const crops = getFilteredCrops();
  if (crops.length === 0) {
    cropsGrid.innerHTML = `
      <div class="empty-cell" style="grid-column: 1 / -1;">
        No crops match your current filter. Try clearing the search box.
      </div>
    `;
    return;
  }

  cropsGrid.innerHTML = crops
    .map(
      (crop) => `
      <article class="crop-card">
        <div class="crop-image-wrap">
          <img src="${escapeHtml(crop.image)}" alt="${escapeHtml(crop.name)} crop" loading="lazy" />
          <span class="crop-category-badge">${escapeHtml(crop.category)}</span>
        </div>
        <div class="crop-card-body">
          <div class="crop-title-row">
            <h3>${escapeHtml(crop.name)}</h3>
            <span>${escapeHtml(crop.scientific_name)}</span>
          </div>
          <p>${escapeHtml(crop.description)}</p>
          <div class="tag-row">
            ${crop.suitable_biofertilizers
              .map((b) => `<span class="tag">${escapeHtml(b)}</span>`)
              .join('')}
          </div>
          <div class="crop-specs">
            <div><strong>Season:</strong> ${escapeHtml(crop.season)}</div>
            <div><strong>Soil:</strong> ${escapeHtml(crop.soil)}</div>
            <div><strong>Water:</strong> ${escapeHtml(crop.water)}</div>
            <div><strong>Duration:</strong> ${escapeHtml(crop.duration)}</div>
          </div>
          <button type="button" class="btn btn-outline btn-sm crop-card-btn" data-crop="${escapeHtml(crop.id)}">
            Calculate for ${escapeHtml(crop.name)}
          </button>
        </div>
      </article>
    `
    )
    .join('');

  cropsGrid.querySelectorAll('.crop-card-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      cropSelect.value = btn.dataset.crop;
      updateCompatibilityHint();
      document.getElementById('calculator').scrollIntoView({ behavior: 'smooth' });
      setTimeout(() => fertilizerSelect.focus(), 450);
    });
  });
}

cropFilterPills.addEventListener('click', (e) => {
  const pill = e.target.closest('.filter-pill');
  if (!pill) return;
  activeCategory = pill.dataset.category;
  cropFilterPills.querySelectorAll('.filter-pill').forEach((p) => p.classList.remove('active'));
  pill.classList.add('active');
  renderCrops();
});

cropSearchInput.addEventListener('input', renderCrops);

function renderFertilizers(fertilizers) {
  fertilizersGrid.innerHTML = fertilizers
    .map(
      (fert) => `
      <article class="fertilizer-card">
        <span class="fert-role">${escapeHtml(fert.role)}</span>
        <h3>${escapeHtml(fert.name)}</h3>
        <div class="fert-item">
          <h4>Benefits</h4>
          <p>${escapeHtml(fert.benefits)}</p>
        </div>
        <div class="fert-item">
          <h4>Suitable Crops</h4>
          <p>${escapeHtml(fert.suitable_crops)}</p>
        </div>
        <div class="fert-item">
          <h4>Application Methods</h4>
          <p>${escapeHtml(fert.application_methods)}</p>
        </div>
        <div class="fert-item">
          <h4>Precautions</h4>
          <p>${escapeHtml(fert.precautions)}</p>
        </div>
        <button type="button" class="btn btn-outline btn-sm fert-card-btn" data-fert="${escapeHtml(fert.id)}">
          Select ${escapeHtml(fert.short_name)} in Calculator
        </button>
      </article>
    `
    )
    .join('');

  fertilizersGrid.querySelectorAll('.fert-card-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      fertilizerSelect.value = btn.dataset.fert;
      updateCompatibilityHint();
      document.getElementById('calculator').scrollIntoView({ behavior: 'smooth' });
      setTimeout(() => landAreaInput.focus(), 450);
    });
  });
}

function renderHistory(history) {
  const totalCount = history ? history.length : 0;
  const totalHa = history
    ? history.reduce((acc, item) => acc + (Number(item.area_hectares) || 0), 0)
    : 0;
  historySummary.textContent = `${totalCount} ${totalCount === 1 ? 'record' : 'records'} • ${totalHa.toFixed(2)} ha total`;

  if (!history || history.length === 0) {
    historyBody.innerHTML = `
      <tr>
        <td colspan="6" class="empty-cell">No calculations recorded yet. Use the calculator above to get started.</td>
      </tr>
    `;
    return;
  }

  historyBody.innerHTML = history
    .map((item) => {
      const sampleBadge = item.is_sample ? '<span class="sample-badge">Sample</span>' : '';
      const qtyCell =
        item.status === 'calculated' && item.required_quantity_kg !== null
          ? `<strong>${item.required_quantity_kg} kg</strong> (${Math.round(item.required_quantity_kg * 1000)} g)`
          : '<span class="status-consult">Consult product label / expert</span>';

      return `
        <tr>
          <td>${escapeHtml(item.created_at)} ${sampleBadge}</td>
          <td>${escapeHtml(item.crop)}</td>
          <td>${escapeHtml(item.fertilizer)}</td>
          <td>${escapeHtml(String(item.land_area))} ${escapeHtml(item.land_unit)}</td>
          <td>${qtyCell}</td>
          <td class="td-action">
            <button type="button" class="btn-row-delete" data-id="${item.id}" aria-label="Delete record">
              Delete
            </button>
          </td>
        </tr>
      `;
    })
    .join('');

  historyBody.querySelectorAll('.btn-row-delete').forEach((btn) => {
    btn.addEventListener('click', async () => {
      try {
        const res = await fetch(`${API_BASE}/api/history/${btn.dataset.id}`, {
          method: 'DELETE',
        });
        if (!res.ok) return;
        const data = await res.json();
        renderHistory(data.history || []);
        showToast('History entry deleted.');
      } catch (err) {
        showToast('Could not delete entry.');
      }
    });
  });
}

function renderResult(data) {
  resultPlaceholder.hidden = true;
  resultContent.hidden = false;

  if (!data.available) {
    resultContent.innerHTML = `
      <div class="advisory-card">
        <h3>No Validated Rate Available</h3>
        <p>${escapeHtml(data.message)}</p>
        <div class="result-meta-grid">
          <div class="meta-item">
            <small>Selected Crop</small>
            <strong>${escapeHtml(data.crop)}</strong>
          </div>
          <div class="meta-item">
            <small>Selected Biofertilizer</small>
            <strong>${escapeHtml(data.fertilizer)}</strong>
          </div>
          <div class="meta-item">
            <small>Total Land Area</small>
            <strong>${data.land_area} ${escapeHtml(data.land_unit)}</strong>
          </div>
          <div class="meta-item">
            <small>Converted Area</small>
            <strong>${data.area_hectares} ha / ${data.area_acres} ac</strong>
          </div>
        </div>
      </div>
    `;
    return;
  }

  resultContent.innerHTML = `
    <div class="result-banner">
      <div>
        <div class="result-banner-label">Total Required Biofertilizer</div>
        <div class="result-quantity">${data.required_quantity_kg} kg</div>
        <div class="result-subquantity">
          ${data.required_quantity_g.toLocaleString()} grams • Approx. ${data.packets_200g} standard 200 g packets
        </div>
      </div>
      <button type="button" class="btn btn-print" id="printResultBtn">Print Plan</button>
    </div>

    <div class="result-meta-grid">
      <div class="meta-item">
        <small>Selected Crop</small>
        <strong>${escapeHtml(data.crop)}</strong>
      </div>
      <div class="meta-item">
        <small>Selected Biofertilizer</small>
        <strong>${escapeHtml(data.fertilizer)}</strong>
      </div>
      <div class="meta-item">
        <small>Total Land Area</small>
        <strong>${data.land_area} ${escapeHtml(data.land_unit)} (${data.area_hectares} ha)</strong>
      </div>
      <div class="meta-item">
        <small>Recommended Dose</small>
        <strong>${data.dose_per_hectare_kg} kg/ha (${data.dose_per_acre_kg} kg/acre)</strong>
      </div>
    </div>

    <div class="result-details">
      <div class="detail-block">
        <h4>Application Method</h4>
        <p>${escapeHtml(data.application_method)}</p>
      </div>
      <div class="detail-block">
        <h4>Usage Instructions</h4>
        <p>${escapeHtml(data.usage_instructions)}</p>
      </div>
      <div class="detail-block precaution">
        <h4>Important Precautions</h4>
        <p>${escapeHtml(data.precautions)}</p>
      </div>
    </div>

    <p class="result-source"><strong>Source:</strong> ${escapeHtml(data.source)}</p>
  `;

  document.getElementById('printResultBtn').addEventListener('click', () => window.print());
}

// Form submission with validation
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  clearError();

  const crop = cropSelect.value.trim();
  const fertilizer = fertilizerSelect.value.trim();
  const landUnit = landUnitSelect.value.trim();
  const landArea = parseFloat(landAreaInput.value);

  if (!crop) {
    showError('Please select a crop.');
    cropSelect.focus();
    return;
  }
  if (!fertilizer) {
    showError('Please select a biofertilizer.');
    fertilizerSelect.focus();
    return;
  }
  if (Number.isNaN(landArea) || landArea <= 0) {
    showError('Please enter a valid land area greater than 0.');
    landAreaInput.focus();
    return;
  }
  if (landArea > 100000) {
    showError('Land area cannot exceed 100,000.');
    landAreaInput.focus();
    return;
  }

  calculateBtn.disabled = true;
  calculateBtn.textContent = 'Calculating...';

  try {
    const res = await fetch(`${API_BASE}/api/calculate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        crop,
        fertilizer,
        land_area: landArea,
        land_unit: landUnit,
      }),
    });

    const data = await res.json();
    if (!res.ok) {
      showError(data.error || 'Could not calculate dosage.');
      return;
    }

    renderResult(data);
    renderHistory(data.history);
    showToast('Calculation saved to history.');
  } catch (err) {
    showError('Unable to reach the BioGrow backend server. Make sure Flask is running on port 5000.');
  } finally {
    calculateBtn.disabled = false;
    calculateBtn.textContent = 'Calculate Quantity';
  }
});

// Reset button
resetBtn.addEventListener('click', () => {
  form.reset();
  clearError();
  compatibilityHint.hidden = true;
  liveConversion.hidden = true;
  resultContent.hidden = true;
  resultContent.innerHTML = '';
  resultPlaceholder.hidden = false;
  showToast('Calculator reset.');
});

// Clear history button
clearHistoryBtn.addEventListener('click', async () => {
  try {
    const res = await fetch(`${API_BASE}/api/history`, { method: 'DELETE' });
    const data = await res.json();
    renderHistory(data.history || []);
    showToast('Calculation history cleared.');
  } catch (err) {
    showToast('Unable to clear history.');
  }
});

// Initial load of crop/fertilizer info and SQLite calculation history
async function init() {
  try {
    const [infoRes, histRes] = await Promise.all([
      fetch(`${API_BASE}/api/info`),
      fetch(`${API_BASE}/api/history`),
    ]);

    if (infoRes.ok) {
      const infoData = await infoRes.json();
      allCrops = infoData.crops || [];
      renderCrops();
      renderFertilizers(infoData.fertilizers || []);
    }

    if (histRes.ok) {
      const histData = await histRes.json();
      renderHistory(histData.history || []);
    }
  } catch (err) {
    historyBody.innerHTML = `
      <tr>
        <td colspan="6" class="empty-cell">Backend server is not connected. Start Flask (python app.py) to load data.</td>
      </tr>
    `;
  }
}

init();
