"""Browser-side credit helpers shared by kid pages and the 오늘의 복습 page.

These mirror ledger.py exactly (assigned_review, review_plan, mulberry32, fnv1a32).
test_ledger.py runs this code under node and compares with the Python version.
"""

CREDIT_JS = r"""
  function creditIsMix(label) {
    return String(label || "").replace(/\s+/g, "") === "섞어풀기";
  }
  function creditIsTodayReview(label) {
    return String(label || "").replace(/\s+/g, "") === "오늘의복습";
  }
  function creditReviewNeeded(total) {
    total = Number(total) || 0;
    if (total <= 0) return 0;
    return Math.floor((total * 9) / 10);
  }
  function creditNewNeeded(total) {
    total = Number(total) || 0;
    if (total <= 0) return 0;
    return Math.floor((total * 8) / 10);
  }
  function creditBareWord(w) {
    return String(w || "").trim().replace(/\s*\(선택\)\s*$/g, "").trim();
  }
  function creditIsReview(entries, name, roundLabel, day) {
    if (creditIsTodayReview(roundLabel) || creditIsMix(roundLabel)) return true;
    const att = creditAttempts(entries, name, day);
    return !!(roundLabel && att[roundLabel]);
  }
  function creditChoiceCount(n) {
    return Math.round(Number(n) * 0.3);
  }
  function creditShuffleInPlace(arr, rnd) {
    for (let i = arr.length - 1; i > 0; i--) {
      const j = Math.floor(rnd() * (i + 1));
      const t = arr[i]; arr[i] = arr[j]; arr[j] = t;
    }
    return arr;
  }
  function creditMakeChoices(word, pool, rnd) {
    const correct = String(word.korean || "");
    const self = String(word.english || "").toLowerCase();
    const same = [];
    const other = [];
    (pool || []).forEach((w) => {
      if (!w || String(w.english || "").toLowerCase() === self) return;
      if (String(w.korean || "") === correct || !w.korean) return;
      if ((w.round || "") === (word.round || "")) same.push(w);
      else other.push(w);
    });
    creditShuffleInPlace(same, rnd);
    creditShuffleInPlace(other, rnd);
    const picked = [];
    const seen = {};
    seen[correct] = true;
    [same, other].forEach((src) => {
      src.forEach((w) => {
        if (picked.length >= 3) return;
        const k = String(w.korean);
        if (seen[k]) return;
        seen[k] = true;
        picked.push(k);
      });
    });
    return creditShuffleInPlace([correct].concat(picked), rnd);
  }
  function creditAssignReviewFormat(items, pool, name, day, roundLabel) {
    const rnd = creditMulberry32(creditFnv1a32(String(name) + "|" + String(day) + "|" + String(roundLabel) + "|fmt"));
    const n = items.length;
    const nChoice = creditChoiceCount(n);
    const idx = items.map((_, i) => i);
    creditShuffleInPlace(idx, rnd);
    const choiceAt = {};
    idx.slice(0, nChoice).forEach((i) => { choiceAt[i] = true; });
    return items.map((w, i) => {
      const item = Object.assign({}, w);
      if (!item.round) item.round = roundLabel;
      if (choiceAt[i]) {
        item.qtype = "choice";
        item.choices = creditMakeChoices(item, pool, rnd);
      } else {
        item.qtype = "type";
      }
      return item;
    });
  }
  function creditRatio(s) {
    const m = /^\s*(\d+)\s*\/\s*(\d+)\s*$/.exec(String(s || ""));
    if (!m || Number(m[2]) === 0) return 0;
    return Number(m[1]) / Number(m[2]);
  }
  function creditAttempts(entries, name, beforeDay) {
    const out = {};
    (entries || []).forEach((e) => {
      if (e.name !== name || e.type !== "earn" || !e.round) return;
      if (creditIsMix(e.round)) return;
      if (!((e.date || "") < beforeDay)) return;
      let label = e.round;
      if (creditIsTodayReview(e.round)) {
        label = (e.assigned || e.review_of || "").trim();
        if (!label) return;
      }
      const dt = e.datetime || e.date || "";
      const cur = out[label];
      if (!cur || dt >= cur.dt) out[label] = { dt: dt, date: e.date || "", ratio: creditRatio(e.first_score) };
    });
    return out;
  }
  function creditAssignedReview(entries, name, day, labels) {
    const att = creditAttempts(entries, name, day);
    let best = null;
    labels.forEach((label, idx) => {
      const a = att[label];
      if (!a) return;
      const key = [a.date, a.ratio, idx];
      let better = false;
      if (!best) better = true;
      else if (key[0] !== best.key[0]) better = key[0] < best.key[0];
      else if (key[1] !== best.key[1]) better = key[1] < best.key[1];
      else better = key[2] < best.key[2];
      if (better) best = { label: label, key: key };
    });
    return best ? best.label : null;
  }
  function creditFnv1a32(text) {
    let h = 2166136261;
    for (let i = 0; i < text.length; i++) {
      h ^= text.charCodeAt(i);
      h = Math.imul(h, 16777619) >>> 0;
    }
    return h >>> 0;
  }
  function creditMulberry32(seed) {
    let a = seed | 0;
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function creditMixPlan(pool, labels, entries, name, day, size) {
    const n = labels.length;
    if (n < 2) return [];
    const att = creditAttempts(entries, name, day);
    const order = labels.map((l, i) => i).sort((x, y) => {
      const dx = att[labels[x]] ? att[labels[x]].date : "";
      const dy = att[labels[y]] ? att[labels[y]].date : "";
      if (dx !== dy) return dx < dy ? -1 : 1;
      return x - y;
    });
    const rank = {};
    order.forEach((i, r) => { rank[labels[i]] = r; });
    const wrongCount = {};
    (entries || []).forEach((e) => {
      if (e.name !== name || e.type !== "earn") return;
      if (!((e.date || "") < day)) return;
      (e.wrong_words || []).forEach((w) => {
        const k = creditBareWord(w).toLowerCase();
        if (k) wrongCount[k] = (wrongCount[k] || 0) + 1;
      });
    });
    const d = n - 1;
    const items = pool.filter((w) => Object.prototype.hasOwnProperty.call(rank, w.round));
    const weights = items.map((w) =>
      d + 3 * d * Math.min(wrongCount[String(w.english).trim().toLowerCase()] || 0, 3) + 2 * (n - 1 - rank[w.round])
    );
    const rnd = creditMulberry32(creditFnv1a32(name + "|" + day + "|mix"));
    const picked = [];
    let remaining = items.map((w, i) => i);
    const count = Math.min(size, items.length);
    for (let k = 0; k < count; k++) {
      let total = 0;
      remaining.forEach((i) => { total += weights[i]; });
      const t = rnd() * total;
      let acc = 0;
      let chosen = remaining[remaining.length - 1];
      for (let j = 0; j < remaining.length; j++) {
        acc += weights[remaining[j]];
        if (t < acc) { chosen = remaining[j]; break; }
      }
      picked.push(items[chosen]);
      remaining = remaining.filter((i) => i !== chosen);
    }
    return picked;
  }
  function creditWrongCounts(entries, name, day) {
    const wrongCount = {};
    (entries || []).forEach((e) => {
      if (e.name !== name || e.type !== "earn") return;
      if (!((e.date || "") < day)) return;
      (e.wrong_words || []).forEach((w) => {
        const k = creditBareWord(w).toLowerCase();
        if (k) wrongCount[k] = (wrongCount[k] || 0) + 1;
      });
    });
    return wrongCount;
  }
  function creditWeightedSample(items, k, weights, rnd) {
    const picked = [];
    let remaining = items.map((w, i) => i);
    const count = Math.min(k, remaining.length);
    for (let n = 0; n < count; n++) {
      let total = 0;
      remaining.forEach((i) => { total += weights[i]; });
      if (total <= 0) break;
      const t = rnd() * total;
      let acc = 0;
      let chosen = remaining[remaining.length - 1];
      for (let j = 0; j < remaining.length; j++) {
        acc += weights[remaining[j]];
        if (t < acc) { chosen = remaining[j]; break; }
      }
      picked.push(items[chosen]);
      remaining = remaining.filter((i) => i !== chosen);
    }
    return picked;
  }
  function creditReviewPlan(pool, labels, entries, name, day, size) {
    size = size || 20;
    const assigned = creditAssignedReview(entries, name, day, labels);
    if (!assigned) return [];
    const att = creditAttempts(entries, name, day);
    const past = labels.filter((lab) => att[lab]);
    const assignedWords = (pool || []).filter((w) => (w.round || "") === assigned).map((w) => Object.assign({}, w));
    const otherWords = (pool || []).filter((w) => att[w.round || ""] && (w.round || "") !== assigned).map((w) => Object.assign({}, w));
    const rnd = creditMulberry32(creditFnv1a32(String(name) + "|" + String(day) + "|review"));
    if (past.length < 2 || !otherWords.length) {
      return creditShuffleInPlace(assignedWords, rnd);
    }
    const counts = creditWrongCounts(entries, name, day);
    const weightsFor = (items) => items.map((w) => 1 + 8 * Math.min(counts[creditBareWord(w.english).toLowerCase()] || 0, 3));
    let nAssigned;
    let nOther;
    if (assignedWords.length >= size) {
      const nOtherTarget = size - Math.round(size * 0.7);
      nOther = Math.min(otherWords.length, Math.max(1, nOtherTarget));
      nAssigned = Math.min(assignedWords.length, size - nOther);
    } else {
      nAssigned = assignedWords.length;
      nOther = Math.min(otherWords.length, Math.max(0, size - nAssigned));
    }
    const pickedA = creditWeightedSample(assignedWords, nAssigned, weightsFor(assignedWords), rnd);
    const pickedO = creditWeightedSample(otherWords, nOther, weightsFor(otherWords), rnd);
    return creditShuffleInPlace(pickedA.concat(pickedO), rnd);
  }
  function creditTodaySeoul() {

    const fmt = new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Seoul", year: "numeric", month: "2-digit", day: "2-digit" });
    const parts = {};
    fmt.formatToParts(new Date()).forEach((p) => { if (p.type !== "literal") parts[p.type] = p.value; });
    return parts.year + "-" + parts.month + "-" + parts.day;
  }
"""
