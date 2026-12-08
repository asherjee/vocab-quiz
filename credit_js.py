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
  // "studied" = round already studied before it was put on the site (0 credits).
  // It counts as a past attempt (practice / 오늘의 복습), never as earn/bonus.
  function creditIsPastAttemptType(type) {
    return type === "earn" || type === "studied";
  }
  function creditStudiedOnOrBefore(entries, name, roundLabel, day) {
    return (entries || []).some((e) => (
      e.name === name && e.type === "studied" && e.round === roundLabel && (!day || (e.date || "") <= day)
    ));
  }
  function creditRoundTakenOnOrBefore(entries, name, roundLabel, day) {
    if (!roundLabel) return false;
    return (entries || []).some((e) => {
      if (e.name !== name || !creditIsPastAttemptType(e.type) || !e.round) return false;
      if (creditIsMix(e.round) || creditIsTodayReview(e.round)) return false;
      if (day && !((e.date || "") <= day)) return false;
      return e.round === roundLabel;
    });
  }
  function creditIsReview(entries, name, roundLabel, day) {
    if (creditIsTodayReview(roundLabel) || creditIsMix(roundLabel)) return true;
    return creditRoundTakenOnOrBefore(entries, name, roundLabel, day);
  }
  function creditQuizState(entries, name, roundLabel, day, ledgerLoaded) {
    const out = { kind: "new", mixed: false, reason: "new" };
    if (ledgerLoaded === false) {
      const isRev = creditIsTodayReview(roundLabel) || creditIsMix(roundLabel);
      out.kind = isRev ? "review" : "new";
      out.mixed = isRev;
      out.reason = "no-ledger";
      return out;
    }
    if (creditIsTodayReview(roundLabel) || creditIsMix(roundLabel)) {
      out.kind = "review";
      out.mixed = true;
      if (creditRoundLockedToday(entries, name, roundLabel, day)) {
        out.reason = "already-today";
      } else if (creditRewardedCountToday(entries, name, day) >= 2) {
        out.reason = "cap";
      } else {
        out.reason = "review";
      }
      return out;
    }
    if (creditRoundTakenOnOrBefore(entries, name, roundLabel, day)) {
      out.kind = "practice";
      out.mixed = true;
      out.reason = creditRoundLockedToday(entries, name, roundLabel, day) ? "already-today" : "practice";
      return out;
    }
    if (creditRewardedCountToday(entries, name, day) >= 2) {
      out.reason = "cap";
      return out;
    }
    return out;
  }
  function creditPassLine(n, review) {
    n = Number(n) || 0;
    const m = review ? creditReviewNeeded(n) : creditNewNeeded(n);
    const k = Math.max(0, n - m);
    return n + "문제 중 " + m + "개 이상 맞히면 크레딧을 받아요. " + k + "개까지 틀려도 통과예요. 다 맞히면 +3, 하나만 틀리면 +2 보너스예요.";
  }
  function creditStartCopy(state, opts) {
    opts = opts || {};
    state = state || { kind: "new", mixed: false, reason: "new" };
    const n = Number(opts.n) || 0;
    const hasSplit = Number.isFinite(Number(opts.nType)) && Number.isFinite(Number(opts.nChoice));
    const nType = Number(opts.nType);
    const nChoice = Number(opts.nChoice);
    const mixed = !!state.mixed;
    const reason = state.reason || "new";
    const kind = state.kind || "new";
    const hero = mixed
      ? "한→영 쓰기와 영→한 고르기가 섞여 있어요.<br>순서는 매번 섞여요."
      : "한글 뜻을 보고 영어 단어를 써 보세요.<br>순서는 매번 섞여요.";
    const help = mixed
      ? "쓰기 문제는 한글 뜻을 보고 영어를 쓰고, 고르기 문제는 영어를 보고 한글 뜻을 고르세요."
      : "한글 뜻을 보고 영어 단어를 쓰세요.";
    const split = (mixed && hasSplit) ? " 쓰기 " + nType + "개, 고르기 " + nChoice + "개예요." : "";
    const counts = (kind === "review")
      ? ("오늘의 복습은 " + n + "문제예요." + split)
      : ("모두 " + n + "문제예요." + split);
    let credit = "";
    if (reason === "review") credit = " " + creditPassLine(n, true);
    else if (reason === "new") credit = " " + creditPassLine(n, false);
    else if (reason === "already-today") credit = " 오늘은 이미 이 시험을 해서, 연습이라 크레딧은 없어요.";
    else if (reason === "cap") credit = " 오늘은 크레딧 받는 시험을 이미 두 개 해서, 연습이라 크레딧은 없어요.";
    else if (reason === "practice") credit = " 이미 본 시험이라 연습이에요. 연습이라 크레딧은 없어요.";
    else if (reason === "no-ledger") credit = " 크레딧은 장부를 불러온 뒤에 안내할게요.";
    let startCount = counts + credit;
    if (kind === "review" && reason !== "no-ledger") {
      startCount += " 하루 동안 같은 단어로 나와요.";
    }
    return { hero: hero, help: help, startCount: startCount };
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
  function creditHasStudiedOnOrBefore(entries, name, day) {
    return (entries || []).some((e) => (
      e.name === name && e.type === "studied" && (!day || (e.date || "") <= day)
    ));
  }
  function creditAttempts(entries, name, beforeDay) {
    const out = {};
    const includeTodayEarns = creditHasStudiedOnOrBefore(entries, name, beforeDay);
    (entries || []).forEach((e) => {
      if (e.name !== name || !creditIsPastAttemptType(e.type) || !e.round) return;
      if (creditIsMix(e.round)) return;
      const d = e.date || "";
      if (e.type === "studied") {
        if (!(d <= beforeDay)) return;
      } else if (d < beforeDay) {
        // earn from a previous day
      } else if (includeTodayEarns && d <= beforeDay && !creditIsTodayReview(e.round)) {
        // same-day named-round earn, mixed into a review opened by a studied marker
      } else {
        return;
      }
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

  var CREDIT_PENDING_KEY = "vocab-quiz-pending-credits";
  var CREDIT_PENDING_MAX_MS = 45 * 60 * 1000;

  function creditRewardedCountToday(entries, name, day) {
    const seen = {};
    let n = 0;
    (entries || []).forEach((e) => {
      if (e.name !== name || e.date !== day || e.type !== "earn") return;
      if (Number(e.credits || 0) > 0 && !seen[e.round]) {
        seen[e.round] = true;
        n += 1;
      }
    });
    return n;
  }

  function creditRoundLockedToday(entries, name, roundLabel, day) {
    return (entries || []).some((e) => {
      if (e.name !== name || e.date !== day) return false;
      if (e.type !== "earn" && e.type !== "bonus") return false;
      if (creditIsTodayReview(roundLabel) && creditIsTodayReview(e.round)) return true;
      if (creditIsMix(roundLabel) && creditIsMix(e.round)) return true;
      return e.round === roundLabel;
    });
  }

  function creditFirstTryBonus(score, total) {
    score = Number(score);
    total = Number(total);
    if (!(total > 0) || !Number.isFinite(score)) return 0;
    if (score === total) return 3;
    if (score === total - 1) return 2;
    return 0;
  }
  function creditEstimateAward(entries, name, roundLabel, firstScore, total, day, labels, ledgerLoaded) {
    name = String(name || "").trim();
    roundLabel = String(roundLabel || "").trim();
    firstScore = Number(firstScore);
    total = Number(total);
    const out = { credits: null, unsure: false, reason: "" };
    if (!name || String(name).toUpperCase() === "TEST") {
      out.credits = 0;
      out.reason = "ignored";
      return out;
    }
    if (!roundLabel || !(total > 0) || !Number.isFinite(firstScore)) {
      out.unsure = true;
      out.reason = "incomplete";
      return out;
    }
    if (ledgerLoaded === false) {
      out.unsure = true;
      out.reason = "no-ledger";
      return out;
    }
    entries = entries || [];
    if (creditIsMix(roundLabel)) {
      out.credits = 0;
      out.reason = "mix";
      return out;
    }
    const isReview = creditIsTodayReview(roundLabel);
    if (isReview) roundLabel = "오늘의 복습";
    if (creditRoundLockedToday(entries, name, roundLabel, day)) {
      out.credits = 0;
      out.reason = "already-today";
      return out;
    }
    if (isReview) {
      if (!Array.isArray(labels)) {
        out.unsure = true;
        out.reason = "no-labels";
        return out;
      }
      const assigned = creditAssignedReview(entries, name, day, labels);
      if (!assigned) {
        out.credits = 0;
        out.reason = "no-review";
        return out;
      }
      if (firstScore < creditReviewNeeded(total)) {
        out.credits = 0;
        out.reason = "below";
        return out;
      }
      if (creditRewardedCountToday(entries, name, day) >= 2) {
        out.credits = 0;
        out.reason = "cap";
        return out;
      }
      out.credits = 5 + creditFirstTryBonus(firstScore, total);
      out.reason = "review";
      return out;
    }
    const att = creditAttempts(entries, name, day);
    if (roundLabel && (att[roundLabel] || creditStudiedOnOrBefore(entries, name, roundLabel, day))) {
      out.credits = 0;
      out.reason = "practice";
      return out;
    }
    if (firstScore < creditNewNeeded(total)) {
      out.credits = 0;
      out.reason = "below";
      return out;
    }
    if (creditRewardedCountToday(entries, name, day) >= 2) {
      out.credits = 0;
      out.reason = "cap";
      return out;
    }
    out.credits = 5 + creditFirstTryBonus(firstScore, total);
    out.reason = "new";
    return out;
  }

  function creditPendingStorage() {
    try { return globalThis.localStorage; } catch (err) { return null; }
  }
  function creditLoadPending() {
    try {
      const raw = creditPendingStorage() && creditPendingStorage().getItem(CREDIT_PENDING_KEY);
      const list = raw ? JSON.parse(raw) : [];
      return Array.isArray(list) ? list : [];
    } catch (err) {
      return [];
    }
  }
  function creditSavePending(list) {
    try {
      const store = creditPendingStorage();
      if (store) store.setItem(CREDIT_PENDING_KEY, JSON.stringify(list || []));
    } catch (err) {}
  }
  function creditUpsertPending(rec) {
    if (!rec || !rec.session_id) return rec;
    const list = creditLoadPending().filter((p) => p.session_id !== rec.session_id);
    list.push(rec);
    creditSavePending(list);
    return rec;
  }
  function creditMakePending(opts) {
    opts = opts || {};
    const est = creditEstimateAward(
      opts.entries || [],
      opts.name,
      opts.round,
      opts.firstScore,
      opts.total,
      opts.day,
      opts.labels,
      opts.ledgerLoaded
    );
    return creditUpsertPending({
      name: String(opts.name || "").trim(),
      round: String(opts.round || "").trim(),
      session_id: String(opts.session_id || "").trim(),
      first_score: Number(opts.firstScore),
      total: Number(opts.total),
      expected: est.unsure ? null : Number(est.credits || 0),
      date: opts.day || "",
      created_at: opts.created_at || Date.now()
    });
  }
  function creditPendingHasSession(entries, sessionId) {
    if (!sessionId) return false;
    return (entries || []).some((e) => e && e.session_id === sessionId);
  }
  function creditPendingMatched(entries, rec) {
    if (!rec) return false;
    if (creditPendingHasSession(entries, rec.session_id)) return true;
    const score = rec.first_score + "/" + rec.total;
    return (entries || []).some((e) => (
      e && (e.type === "earn" || e.type === "bonus")
      && e.name === rec.name
      && e.round === rec.round
      && e.date === rec.date
      && e.first_score === score
    ));
  }
  function creditReconcilePending(entries, now) {
    now = now || Date.now();
    const list = creditLoadPending();
    const kept = list.filter((p) => {
      if (p.created_at && (now - Number(p.created_at)) > CREDIT_PENDING_MAX_MS) return false;
      if (creditPendingMatched(entries, p)) return false;
      return true;
    });
    if (kept.length !== list.length) creditSavePending(kept);
    return kept;
  }
  function creditPendingForName(name, entries, now) {
    const list = (entries != null) ? creditReconcilePending(entries, now) : creditLoadPending();
    name = String(name || "");
    return list.filter((p) => p.name === name);
  }
  function creditPendingStatusText(p) {
    if (p && p.confirmed) {
      if (p.expected == null) {
        return "받아 두었어요 ✅ 크레딧은 곧 반영돼요 (확인 중)";
      }
      const n = Number(p.expected || 0);
      if (n > 0) {
        return "받아 두었어요 ✅ 크레딧은 곧 반영돼요 (예상 +" + n + ")";
      }
      return "받아 두었어요 ✅ 이번 시험은 크레딧이 없을 거예요.";
    }
    if (!p || p.expected == null) {
      return "크레딧 기록 중 ⏳ 보통 15분 안에 들어와요 (확인 중)";
    }
    const n = Number(p.expected || 0);
    if (n > 0) {
      return "크레딧 기록 중 ⏳ 보통 15분 안에 들어와요 (예상 +" + n + ")";
    }
    return "이번 시험은 크레딧이 없을 거예요. 기록이 되면 확인돼요.";
  }
  function creditPendingListText(p) {
    const round = (p && p.round) ? p.round : "시험";
    if (p && p.confirmed) {
      if (p.expected == null) {
        return "받아 둠 ✅ " + round + " · 확인 중 · 곧 반영돼요";
      }
      const n = Number(p.expected || 0);
      if (n > 0) {
        return "받아 둠 ✅ " + round + " · 예상 +" + n + " · 곧 반영돼요";
      }
      return "받아 둠 ✅ " + round + " · 크레딧 없음 예정";
    }
    if (!p || p.expected == null) {
      return "기록 중 ⏳ " + round + " · 확인 중 · 보통 15분 안에 들어와요";
    }
    const n = Number(p.expected || 0);
    if (n > 0) {
      return "기록 중 ⏳ " + round + " · 예상 +" + n + " · 보통 15분 안에 들어와요";
    }
    return "기록 중 ⏳ " + round + " · 크레딧 없음 예정";
  }
  function creditMarkPendingConfirmed(sessionId) {
    const list = creditLoadPending();
    let found = null;
    list.forEach((p) => {
      if (p.session_id === sessionId) {
        p.confirmed = true;
        found = p;
      }
    });
    if (found) creditSavePending(list);
    return found;
  }
"""
