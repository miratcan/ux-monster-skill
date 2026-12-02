(function () {
  "use strict";

  const DATA_URL = "data.json";
  const BOOKINGS_URL = "/api/bookings";
  const CANCEL_URL = "/api/membership/cancel";

  const $ = (sel) => document.querySelector(sel);

  const state = {
    data: null,
    onlyMine: false,
  };

  // ---------- Helpers ----------

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  // Parse "YYYY-MM-DD" as a local date (avoids UTC off-by-one).
  function parseDate(iso) {
    const [y, m, d] = iso.split("-").map(Number);
    return new Date(y, m - 1, d);
  }

  function toIsoDate(date) {
    const y = date.getFullYear();
    const m = String(date.getMonth() + 1).padStart(2, "0");
    const d = String(date.getDate()).padStart(2, "0");
    return `${y}-${m}-${d}`;
  }

  function startOfToday() {
    const now = new Date();
    return new Date(now.getFullYear(), now.getMonth(), now.getDate());
  }

  const fmtLong = new Intl.DateTimeFormat("en-US", { weekday: "long", month: "long", day: "numeric" });
  const fmtShort = new Intl.DateTimeFormat("en-US", { weekday: "short", month: "short", day: "numeric" });
  const fmtFull = new Intl.DateTimeFormat("en-US", { month: "long", day: "numeric", year: "numeric" });

  function daysFromToday(iso) {
    const ms = parseDate(iso) - startOfToday();
    return Math.round(ms / 86400000);
  }

  function relativeDay(iso) {
    const diff = daysFromToday(iso);
    if (diff === 0) return "Today";
    if (diff === 1) return "Tomorrow";
    if (diff > 1) return `In ${diff} days`;
    if (diff === -1) return "Yesterday";
    return `${Math.abs(diff)} days ago`;
  }

  function formatMoney(amount, currency) {
    return new Intl.NumberFormat("en-US", { style: "currency", currency }).format(amount);
  }

  function setStatus(el, message, type) {
    el.textContent = message;
    el.classList.remove("is-success", "is-error");
    if (type) el.classList.add(`is-${type}`);
  }

  async function postJson(url, body) {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(body),
    });
    if (!res.ok) {
      throw new Error(`Request failed (${res.status})`);
    }
    const text = await res.text();
    return text ? JSON.parse(text) : {};
  }

  // ---------- Rendering ----------

  function renderHeader(data) {
    const { member, garden } = data;
    $("#greeting").textContent = `Hello, ${member.firstName}`;
    $("#today").textContent = fmtLong.format(new Date());
    $("#header-user").textContent = `${member.firstName} ${member.lastName}`;
    $("#footer-contact").innerHTML =
      `${escapeHtml(garden.name)} · ${escapeHtml(garden.address)} · ` +
      `<a href="mailto:${escapeHtml(garden.coordinatorEmail)}">${escapeHtml(garden.coordinatorEmail)}</a>`;
  }

  function upcomingShifts(shifts) {
    const today = startOfToday();
    return shifts
      .filter((s) => parseDate(s.date) >= today)
      .sort((a, b) => a.date.localeCompare(b.date) || a.start.localeCompare(b.start));
  }

  function renderNextShift(data) {
    const el = $("#next-shift");
    if (data.membership.status === "cancelled") {
      el.innerHTML = `<p class="muted">You have no upcoming shifts.</p>`;
      return;
    }
    const next = upcomingShifts(data.watering.shifts).find((s) => s.isMine);
    if (!next) {
      el.innerHTML = `<p class="muted">You have no shifts scheduled yet. The coordinators will add you to the next rotation.</p>`;
      return;
    }
    const partners = next.volunteers.filter((v) => v !== `${data.member.firstName} ${data.member.lastName}`);
    el.innerHTML = `
      <p class="next-shift__date">${escapeHtml(fmtLong.format(parseDate(next.date)))}</p>
      <p class="next-shift__meta">${escapeHtml(next.start)}–${escapeHtml(next.end)} · ${escapeHtml(next.area)}</p>
      ${partners.length ? `<p class="muted small">With ${escapeHtml(partners.join(", "))}</p>` : ""}
      <span class="next-shift__countdown">${escapeHtml(relativeDay(next.date))}</span>
    `;
  }

  function renderPlot(data) {
    const p = data.plot;
    const el = $("#plot");
    if (data.membership.status === "cancelled") {
      el.innerHTML = `<p class="plot__id">${escapeHtml(p.id)}</p><p class="muted">This plot will be released when your membership ends on ${escapeHtml(fmtFull.format(parseDate(data.membership.renewalDate)))}.</p>`;
      return;
    }
    el.innerHTML = `
      <p class="plot__id">${escapeHtml(p.id)} <span>· ${escapeHtml(p.bed)}</span></p>
      <dl class="details">
        <dt>Size</dt><dd>${escapeHtml(p.size)}</dd>
        <dt>Type</dt><dd>${escapeHtml(p.type)}</dd>
        <dt>Sun</dt><dd>${escapeHtml(p.sun)}</dd>
        <dt>Soil</dt><dd>${escapeHtml(p.soil)}</dd>
        <dt>Water</dt><dd>${escapeHtml(p.waterAccess)}</dd>
        <dt>Growing</dt>
        <dd><ul class="tags">${p.currentPlantings.map((x) => `<li>${escapeHtml(x)}</li>`).join("")}</ul></dd>
      </dl>
      ${p.notes ? `<p class="plot__notes">${escapeHtml(p.notes)}</p>` : ""}
    `;
  }

  function renderSchedule(data) {
    $("#rotation-note").textContent = data.watering.rotationNote;
    const list = $("#schedule");
    let shifts = upcomingShifts(data.watering.shifts);
    if (state.onlyMine) shifts = shifts.filter((s) => s.isMine);

    if (!shifts.length) {
      list.innerHTML = `<li><span class="muted">No upcoming shifts${state.onlyMine ? " assigned to you" : ""}.</span></li>`;
      return;
    }

    list.innerHTML = shifts
      .map(
        (s) => `
        <li class="${s.isMine ? "is-mine" : ""}">
          <span class="schedule__date">${escapeHtml(fmtShort.format(parseDate(s.date)))}</span>
          <span class="schedule__body">
            ${escapeHtml(s.start)}–${escapeHtml(s.end)} · ${escapeHtml(s.area)}
            <span class="schedule__people">— ${escapeHtml(s.volunteers.join(", "))}</span>
          </span>
          ${s.isMine ? `<span class="badge">Your shift</span>` : `<span></span>`}
        </li>`
      )
      .join("");
  }

  function renderToolOptions(data) {
    const select = $("#tool-select");
    const options = data.tools
      .map((t) => `<option value="${escapeHtml(t.id)}">${escapeHtml(t.name)}</option>`)
      .join("");
    select.insertAdjacentHTML("beforeend", options);

    const dateInput = $("#booking-date");
    const today = startOfToday();
    const max = new Date(today);
    max.setDate(max.getDate() + 60);
    dateInput.min = toIsoDate(today);
    dateInput.max = toIsoDate(max);
  }

  function updateToolHint() {
    const tool = state.data.tools.find((t) => t.id === $("#tool-select").value);
    $("#tool-hint").textContent = tool
      ? `${tool.description} ${tool.quantity} available.`
      : "";
  }

  function renderBookings(data) {
    const list = $("#bookings");
    const today = startOfToday();
    const items = data.bookings
      .slice()
      .sort((a, b) => b.date.localeCompare(a.date));

    if (!items.length) {
      list.innerHTML = `<li class="muted">You have no bookings.</li>`;
      return;
    }

    list.innerHTML = items
      .map((b) => {
        const upcoming = parseDate(b.date) >= today && b.status !== "returned";
        const label = upcoming ? (b.status === "pending" ? "Pending" : "Booked") : "Past";
        return `
          <li>
            <span><strong>${escapeHtml(b.toolName)}</strong> · ${escapeHtml(fmtShort.format(parseDate(b.date)))}</span>
            <span class="badge ${upcoming ? "" : "badge--neutral"}">${label}</span>
          </li>`;
      })
      .join("");
  }

  function renderAnnouncements(data) {
    const items = data.announcements
      .slice()
      .sort((a, b) => (b.pinned - a.pinned) || b.date.localeCompare(a.date));

    $("#announcements").innerHTML = items
      .map(
        (a) => `
        <article class="announcement ${a.pinned ? "announcement--pinned" : ""}">
          ${a.pinned ? `<span class="badge">Pinned</span>` : ""}
          <h3>${escapeHtml(a.title)}</h3>
          <p class="announcement__meta">
            ${escapeHtml(a.author)}, ${escapeHtml(a.role)} ·
            <time datetime="${escapeHtml(a.date)}">${escapeHtml(fmtFull.format(parseDate(a.date)))}</time>
          </p>
          <p>${escapeHtml(a.body)}</p>
        </article>`
      )
      .join("");
  }

  function renderMembership(data) {
    const m = data.membership;
    const el = $("#membership");
    const cancelled = m.status === "cancelled";
    const endDate = fmtFull.format(parseDate(m.renewalDate));

    el.innerHTML = `
      <div class="membership">
        <div>
          ${cancelled ? `<p class="notice notice--warn">Your membership has been cancelled. You keep access until ${escapeHtml(endDate)}.</p>` : ""}
          <dl class="details">
            <dt>Plan</dt><dd>${escapeHtml(m.plan)}</dd>
            <dt>Status</dt><dd>${cancelled ? "Cancelled" : "Active"}</dd>
            <dt>Fee</dt><dd>${escapeHtml(formatMoney(m.fee, m.currency))} per ${escapeHtml(m.billingPeriod)}</dd>
            <dt>Member since</dt><dd>${escapeHtml(fmtFull.format(parseDate(data.member.memberSince)))}</dd>
            <dt>${cancelled ? "Ends on" : "Renews on"}</dt><dd>${escapeHtml(endDate)}${!cancelled && m.autoRenew ? " (automatic)" : ""}</dd>
            <dt>Payment</dt><dd>${escapeHtml(m.paymentMethod)}</dd>
            <dt>Email</dt><dd>${escapeHtml(data.member.email)}</dd>
          </dl>
        </div>
        ${
          cancelled
            ? ""
            : `<div class="membership__danger">
                <h3>Cancel membership</h3>
                <p>${escapeHtml(m.cancellationPolicy)}</p>
                <button type="button" class="btn btn--danger-outline" id="open-cancel">Cancel membership…</button>
              </div>`
        }
      </div>
    `;

    const openBtn = $("#open-cancel");
    if (openBtn) openBtn.addEventListener("click", openCancelDialog);
  }

  function renderAll() {
    const d = state.data;
    renderHeader(d);
    renderNextShift(d);
    renderPlot(d);
    renderSchedule(d);
    renderBookings(d);
    renderAnnouncements(d);
    renderMembership(d);
  }

  // ---------- Booking ----------

  async function handleBookingSubmit(event) {
    event.preventDefault();
    const form = event.currentTarget;
    const status = $("#booking-status");
    const select = $("#tool-select");
    const dateInput = $("#booking-date");
    const submit = $("#booking-submit");

    select.removeAttribute("aria-invalid");
    dateInput.removeAttribute("aria-invalid");

    if (state.data.membership.status === "cancelled") {
      setStatus(status, "Tool booking is not available for cancelled memberships.", "error");
      return;
    }
    if (!select.value) {
      select.setAttribute("aria-invalid", "true");
      setStatus(status, "Please choose a tool.", "error");
      select.focus();
      return;
    }
    if (!dateInput.value || dateInput.value < dateInput.min || dateInput.value > dateInput.max) {
      dateInput.setAttribute("aria-invalid", "true");
      setStatus(status, "Please choose a date between today and the next 60 days.", "error");
      dateInput.focus();
      return;
    }

    const tool = state.data.tools.find((t) => t.id === select.value);
    const duplicate = state.data.bookings.some(
      (b) => b.toolId === tool.id && b.date === dateInput.value && b.status !== "returned"
    );
    if (duplicate) {
      setStatus(status, `You already booked the ${tool.name.toLowerCase()} for that day.`, "error");
      return;
    }

    const payload = {
      memberId: state.data.member.id,
      toolId: tool.id,
      date: dateInput.value,
    };

    submit.disabled = true;
    submit.textContent = "Booking…";
    setStatus(status, "");

    try {
      const result = await postJson(BOOKINGS_URL, payload);
      state.data.bookings.push({
        id: result.id || `local-${Date.now()}`,
        toolId: tool.id,
        toolName: tool.name,
        date: payload.date,
        status: result.status || "confirmed",
      });
      renderBookings(state.data);
      setStatus(
        status,
        `${tool.name} booked for ${fmtLong.format(parseDate(payload.date))}. Pick it up from the tool shed.`,
        "success"
      );
      form.reset();
      updateToolHint();
    } catch (err) {
      console.error(err);
      setStatus(status, "We couldn't save your booking. Please try again in a moment.", "error");
    } finally {
      submit.disabled = false;
      submit.textContent = "Book tool";
    }
  }

  // ---------- Cancellation ----------

  function openCancelDialog() {
    const dialog = $("#cancel-dialog");
    const m = state.data.membership;
    $("#cancel-policy").textContent =
      `Your membership will stay active until ${fmtFull.format(parseDate(m.renewalDate))}. ${m.cancellationPolicy}`;
    $("#cancel-plot-id").textContent = state.data.plot.id;
    $("#cancel-form").reset();
    $("#cancel-submit").disabled = true;
    setStatus($("#cancel-status"), "");

    if (typeof dialog.showModal === "function") {
      dialog.showModal();
    } else if (window.confirm("Cancel your membership? Your plot will be released.")) {
      submitCancellation("");
    }
  }

  async function submitCancellation(reason) {
    const status = $("#cancel-status");
    const submit = $("#cancel-submit");
    const keep = $("#cancel-keep");

    submit.disabled = true;
    keep.disabled = true;
    submit.textContent = "Cancelling…";
    setStatus(status, "");

    try {
      await postJson(CANCEL_URL, { memberId: state.data.member.id, reason: reason || null });
      state.data.membership.status = "cancelled";
      state.data.membership.autoRenew = false;
      const dialog = $("#cancel-dialog");
      if (dialog.open) dialog.close();
      renderAll();
      $("#membership-title").scrollIntoView({ behavior: "smooth", block: "start" });
    } catch (err) {
      console.error(err);
      setStatus(status, "We couldn't cancel your membership. Please try again or email the coordinators.", "error");
      submit.disabled = !$("#cancel-confirm").checked;
    } finally {
      keep.disabled = false;
      submit.textContent = "Cancel membership";
    }
  }

  function bindCancelDialog() {
    const dialog = $("#cancel-dialog");
    const confirmBox = $("#cancel-confirm");

    confirmBox.addEventListener("change", () => {
      $("#cancel-submit").disabled = !confirmBox.checked;
    });
    $("#cancel-keep").addEventListener("click", () => dialog.close());
    $("#cancel-form").addEventListener("submit", (event) => {
      event.preventDefault();
      if (!confirmBox.checked) return;
      submitCancellation($("#cancel-reason").value);
    });
  }

  // ---------- Init ----------

  async function init() {
    const dashboard = $("#dashboard");
    try {
      const res = await fetch(DATA_URL, { headers: { Accept: "application/json" } });
      if (!res.ok) throw new Error(`Could not load data (${res.status})`);
      state.data = await res.json();
    } catch (err) {
      console.error(err);
      const box = $("#load-error");
      box.textContent = "We couldn't load your dashboard. Check your connection and refresh the page.";
      box.hidden = false;
      dashboard.hidden = true;
      return;
    }

    renderToolOptions(state.data);
    renderAll();
    dashboard.setAttribute("aria-busy", "false");

    $("#only-mine").addEventListener("change", (e) => {
      state.onlyMine = e.target.checked;
      renderSchedule(state.data);
    });
    $("#tool-select").addEventListener("change", updateToolHint);
    $("#booking-form").addEventListener("submit", handleBookingSubmit);
    bindCancelDialog();
  }

  init();
})();
