// Dec 9 KST: keep the two published rounds separate for the review-only day.
window.vocabSplitReviewParts = function(kid, day) {
  if (!day) {
    var f = new Intl.DateTimeFormat("en-CA", {timeZone:"Asia/Seoul",year:"numeric",month:"2-digit",day:"2-digit"});
    var p = Object.fromEntries(f.formatToParts(new Date()).map(function(x){return [x.type,x.value];}));
    day = p.year+"-"+p.month+"-"+p.day;
  }
  if (day !== "2026-12-09") return [];
  return kid === "joy" ? [{slug:"day34", label:"DAY 34", count:30},{slug:"day35", label:"DAY 35", count:30}] :
    kid === "ian" ? [{slug:"unit15", label:"Unit 15", count:25},{slug:"unit14", label:"Unit 14", count:25}] : [];
};
window.vocabSplitDoneKey = function(kid, slug) { return "vocab-split-review:2026-12-09:"+kid+":"+slug; };
/* Shared gem / milestone UI for vocab-quiz. Lifetime earned = earn+bonus only. */
(function (global) {
  "use strict";
  var MILESTONE = 300;
  var STYLE_ID = "gem-ui-styles";
  var uid = 0;

  function boxConfig() {
    var cfg = global.VOCAB_BOXES || {};
    var step = Number(cfg.step || MILESTONE || 300);
    if (!step || step < 1) step = 300;
    return { step: step, rewards: cfg.rewards || {} };
  }
  function boxStep() {
    return boxConfig().step;
  }
  function boxReward(name, kind) {
    var row = (boxConfig().rewards || {})[name] || {};
    if (typeof row === "string") row = { label: row, short: row };
    if (kind === "short") return row.short || row.label || "보석 상자";
    return row.label || row.short || "보석 상자";
  }
  function givenBoxes(entries, name) {
    var out = [];
    (entries || []).forEach(function (e) {
      if (e.name !== name || e.type !== "box_given") return;
      var m = Number(e.milestone || 0);
      if (m && out.indexOf(m) === -1) out.push(m);
    });
    return out;
  }

  function lifetimeEarned(entries, name) {
    var total = 0;
    (entries || []).forEach(function (e) {
      if (e.name !== name) return;
      if (e.type !== "earn" && e.type !== "bonus") return;
      var c = Number(e.credits || 0);
      if (c > 0) total += c;
    });
    return total;
  }

  function milestonesUpTo(earned) {
    var out = [];
    var step = boxStep();
    var m = step;
    while (m <= earned) {
      out.push(m);
      m += step;
    }
    return out;
  }

  function nextMilestone(earned) {
    var step = boxStep();
    return Math.floor(earned / step) * step + step;
  }

  function storageKey(name, milestone) {
    // New key prefix so any old 100-credit flags are ignored.
    return "vocab-quiz-box:" + name + ":" + milestone;
  }

  function hasSeen(name, milestone) {
    try {
      return global.localStorage.getItem(storageKey(name, milestone)) === "1";
    } catch (err) {
      return false;
    }
  }

  function markSeen(name, milestone) {
    try {
      global.localStorage.setItem(storageKey(name, milestone), "1");
    } catch (err) {}
  }

  function injectStyles() {
    if (document.getElementById(STYLE_ID)) return;
    var css = [
      ".gem-svg-wrap{display:inline-block;position:relative;vertical-align:middle;line-height:0;}",
      ".gem-svg-wrap svg{display:block;width:100%;height:100%;overflow:visible;}",
      ".gem-svg-wrap.sm{width:1.25em;height:1.25em;}",
      ".gem-svg-wrap.md{width:2rem;height:2rem;}",
      ".gem-svg-wrap.lg{width:3.4rem;height:3.4rem;}",
      ".gem-shine-bar{position:absolute;top:-30%;left:-60%;width:40%;height:160%;background:linear-gradient(90deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.85) 50%,rgba(255,255,255,0) 100%);transform:rotate(20deg);pointer-events:none;animation:gem-shine 2.8s ease-in-out infinite;}",
      "@keyframes gem-shine{0%{transform:translateX(0) rotate(20deg);opacity:.2;}45%{opacity:.95;}100%{transform:translateX(280%) rotate(20deg);opacity:.15;}}",
      ".gem-hero{display:flex;align-items:center;justify-content:center;gap:12px;}",
      ".gem-hero .big{margin:0;font-size:2.5rem;font-weight:800;color:#1E3A5F;letter-spacing:-.03em;line-height:1.1;}",
      ".gem-hero .big span{font-size:1.05rem;font-weight:700;color:#5B6775;}",
      ".gem-life{margin-top:8px;font-weight:700;color:#1E3A5F;}",
      ".gem-progress{margin-top:12px;text-align:left;}",
      ".gem-bar{height:12px;border-radius:999px;background:#E4EAF1;overflow:hidden;}",
      ".gem-bar>i{display:block;height:100%;width:0;border-radius:999px;background:linear-gradient(90deg,#7AD7F0,#3A7CFF 60%,#C99438);transition:width .5s ease;}",
      ".gem-next{margin-top:6px;font-size:.95rem;font-weight:700;color:#5B6775;}",
      ".gem-badges{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:12px;}",
      ".gem-badge{display:inline-flex;align-items:center;gap:4px;padding:3px 10px;border-radius:999px;font-size:.82rem;font-weight:800;background:#EEF3F9;color:#8A94A3;}",
      ".gem-badge.on{background:#E7F6EE;color:#14643C;}",
      ".gem-box-list{margin-top:12px;display:flex;flex-direction:column;gap:8px;text-align:left;}",
      ".gem-box{border-radius:12px;padding:8px 12px;background:#EEF3F9;color:#3C4A5A;font-weight:700;font-size:.95rem;line-height:1.35;}",
      ".gem-box.on{background:#E7F6EE;}",
      ".gem-box .st{display:block;font-size:.85rem;font-weight:800;margin-top:2px;}",
      ".gem-box.pending .st{color:#9A5B12;}",
      ".gem-box.given .st{color:#14643C;}",
      ".gem-overlay{position:fixed;inset:0;z-index:9999;background:rgba(20,40,63,.55);display:flex;align-items:center;justify-content:center;padding:20px;}",
      ".gem-modal{position:relative;background:#FFFEFB;border-radius:20px;padding:28px 22px 22px;max-width:380px;width:100%;text-align:center;box-shadow:0 16px 50px rgba(20,40,68,.28);}",
      ".gem-modal .gem-svg-wrap{width:88px;height:88px;margin:0 auto 8px;}",
      ".gem-msg{font-size:1.25rem;font-weight:800;color:#1E3A5F;line-height:1.4;margin:8px 0 16px;word-break:keep-all;}",
      ".gem-ok{border:0;background:#1E3A5F;color:#fff;font-weight:800;font-size:1.05rem;font-family:inherit;border-radius:12px;padding:12px 22px;cursor:pointer;}",
      ".gem-pop{position:fixed;left:0;top:0;width:12px;height:12px;pointer-events:none;z-index:10000;animation:gem-fall 1.6s ease-in forwards;}",
      "@keyframes gem-fall{0%{transform:translate(var(--sx),-20px) rotate(0deg);opacity:1;}100%{transform:translate(var(--ex),110vh) rotate(240deg);opacity:0;}}",
      "@media (prefers-reduced-motion:reduce){.gem-shine-bar{animation:none;opacity:.35;} .gem-pop{display:none;} .gem-bar>i{transition:none;}}",
      ".credit-teaser{margin:12px 0 0;padding:14px 16px;border-radius:14px;background:#FFF8E8;border:1px solid #E8C882;color:#1A2332;text-align:center;}",
      ".credit-teaser .gem-hero{margin-bottom:6px;}",
      ".credit-teaser .gem-hero .big{font-size:1.7rem;}",
      ".credit-teaser strong{color:#1E3A5F;}"
    ].join("");
    var el = document.createElement("style");
    el.id = STYLE_ID;
    el.textContent = css;
    document.head.appendChild(el);
  }

  function svgIcon(sizeClass) {
    uid += 1;
    var id = "g" + uid;
    var wrap = document.createElement("span");
    wrap.className = "gem-svg-wrap " + (sizeClass || "sm");
    wrap.setAttribute("aria-hidden", "true");
    wrap.innerHTML =
      '<svg viewBox="0 0 64 64" focusable="false">' +
      "<defs>" +
      '<linearGradient id="' + id + 'a" x1="0" y1="0" x2="1" y2="1">' +
      '<stop offset="0%" stop-color="#F4FDFF"/>' +
      '<stop offset="40%" stop-color="#7AD7F0"/>' +
      '<stop offset="100%" stop-color="#2F6BFF"/>' +
      "</linearGradient>" +
      '<linearGradient id="' + id + 'b" x1="1" y1="0" x2="0" y2="1">' +
      '<stop offset="0%" stop-color="#D6F6FF"/>' +
      '<stop offset="100%" stop-color="#3A7CFF"/>' +
      "</linearGradient>" +
      '<linearGradient id="' + id + 'c" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0%" stop-color="#FFF6C2"/>' +
      '<stop offset="100%" stop-color="#C99438"/>' +
      "</linearGradient>" +
      "</defs>" +
      '<polygon points="32,4 56,22 32,60 8,22" fill="url(#' + id + 'a)" stroke="#1E3A5F" stroke-width="1.6" stroke-linejoin="round"/>' +
      '<polygon points="32,4 44,22 32,60 20,22" fill="url(#' + id + 'b)" opacity=".85"/>' +
      '<polygon points="8,22 32,22 20,22 8,22 32,4" fill="url(#' + id + 'c)" opacity=".9"/>' +
      '<polygon points="8,22 56,22 32,4" fill="url(#' + id + 'c)" opacity=".75"/>' +
      '<polygon points="32,4 20,22 32,26 44,22" fill="#fff" opacity=".35"/>' +
      "</svg>" +
      '<span class="gem-shine-bar"></span>';
    return wrap;
  }

  function progressHtml(earned, name) {
    var step = boxStep();
    var next = nextMilestone(earned);
    var prev = next - step;
    var into = earned - prev;
    if (into > step) into = step;
    var left = next - earned;
    var pct = Math.max(0, Math.min(100, (into / step) * 100));
    var short = name ? boxReward(name, "short") : "";
    var label = short ? "다음 보석 상자(" + short + ")까지 " : "다음 보석 상자까지 ";
    return (
      '<div class="gem-progress">' +
      '<div class="gem-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' +
      Math.round(pct) +
      '"><i style="width:' +
      pct +
      '%"></i></div>' +
      '<div class="gem-next">💎 ' +
      label +
      left +
      "크레딧</div>" +
      "</div>"
    );
  }

  function badgesHtml(earned, name, given) {
    var reached = milestonesUpTo(earned);
    if (!reached.length) return "";
    var givenSet = {};
    (given || []).forEach(function (m) { givenSet[Number(m)] = true; });
    var short = name ? boxReward(name, "short") : "보석 상자";
    return (
      '<div class="gem-box-list">' +
      reached
        .map(function (m) {
          var got = !!givenSet[m];
          return (
            '<div class="gem-box on ' +
            (got ? "given" : "pending") +
            '">💎 ' +
            m +
            " · " +
            escapeHtml(short) +
            '<span class="st">' +
            (got ? "아빠한테 받았어요 ✅" : "아직 안 받음") +
            "</span></div>"
          );
        })
        .join("") +
      "</div>"
    );
  }

  function balanceHtml(opts) {
    injectStyles();
    var name = opts.name || "";
    var bal = Number(opts.balance || 0);
    var earned = Number(opts.earned || 0);
    var won = bal * 100;
    var min = bal * 2;
    var id = "gemtmp" + ++uid;
    return (
      '<div class="gem-balance">' +
      (name && opts.showName ? '<div class="who">' + escapeHtml(name) + "</div>" : "") +
      '<div class="gem-hero"><span id="' +
      id +
      '"></span><div class="big">' +
      bal +
      " <span>크레딧</span></div></div>" +
      '<div class="eq">(' +
      won.toLocaleString("ko-KR") +
      "원 또는 게임 " +
      min +
      "분)</div>" +
      '<div class="gem-life">누적 획득 💎 ' +
      earned +
      " 크레딧</div>" +
      progressHtml(earned, name) +
      (opts.showBadges === false ? "" : badgesHtml(earned, name, opts.given || [])) +
      "</div>"
    );
  }

  function mountBalance(el, opts) {
    if (!el) return;
    injectStyles();
    el.innerHTML = (opts.prefix || "") + balanceHtml(opts) + (opts.suffix || "");
    var hero = el.querySelector(".gem-hero");
    if (hero && hero.firstChild && hero.firstChild.tagName === "SPAN") {
      hero.replaceChild(svgIcon(opts.size || "lg"), hero.firstChild);
    }
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]);
    });
  }

  function reducedMotion() {
    return !!(global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)").matches);
  }

  function spawnConfetti() {
    if (reducedMotion()) return;
    var marks = ["💎", "✨", "⭐", "💠"];
    var n = 28;
    for (var i = 0; i < n; i++) {
      var p = document.createElement("div");
      p.className = "gem-pop";
      p.textContent = marks[i % marks.length];
      var start = Math.random() * 100;
      var end = start + (Math.random() * 40 - 20);
      p.style.left = start + "vw";
      p.style.fontSize = 14 + Math.random() * 16 + "px";
      p.style.setProperty("--sx", "0px");
      p.style.setProperty("--ex", end - start + "vw");
      p.style.animationDelay = Math.random() * 0.4 + "s";
      p.style.animationDuration = 1.3 + Math.random() * 0.8 + "s";
      document.body.appendChild(p);
      window.setTimeout(function (node) {
        if (node && node.parentNode) node.parentNode.removeChild(node);
      }, 2400, p);
    }
  }

  function celebrate(name, milestone) {
    injectStyles();
    var old = document.getElementById("gemOverlay");
    if (old && old.parentNode) old.parentNode.removeChild(old);
    var overlay = document.createElement("div");
    overlay.id = "gemOverlay";
    overlay.className = "gem-overlay";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-label", "보석 상자 열기");
    var short = boxReward(name, "short");
    overlay.innerHTML =
      '<div class="gem-modal">' +
      '<div class="gem-icon-slot"></div>' +
      '<p class="gem-msg">💎 보석 상자 열기! 누적 ' +
      milestone +
      "크레딧 달성! 보상: " +
      escapeHtml(short) +
      " — 아빠한테 보여주세요</p>" +
      '<button type="button" class="gem-ok">좋아요!</button>' +
      "</div>";
    document.body.appendChild(overlay);
    overlay.querySelector(".gem-icon-slot").appendChild(svgIcon("lg"));
    overlay.querySelector(".gem-icon-slot").firstChild.className += " lg";
    spawnConfetti();
    function close() {
      if (overlay.parentNode) overlay.parentNode.removeChild(overlay);
    }
    overlay.querySelector(".gem-ok").addEventListener("click", close);
    overlay.addEventListener("click", function (e) {
      if (e.target === overlay) close();
    });
    window.setTimeout(close, 5200);
  }

  function revealMilestones(name, earned) {
    if (!name) return [];
    var reached = milestonesUpTo(earned);
    if (!reached.length) return [];
    var unseen = reached.filter(function (m) {
      return !hasSeen(name, m);
    });
    if (!unseen.length) return [];
    var show = unseen[unseen.length - 1];
    unseen.forEach(function (m) {
      markSeen(name, m);
    });
    celebrate(name, show);
    return unseen;
  }

  function teaserHtml(opts) {
    injectStyles();
    var earned = Number(opts.earned || 0);
    var pending = Number(opts.pending || 0);
    var name = opts.name || "";
    var next = nextMilestone(earned);
    var short = name ? boxReward(name, "short") : "";
    var nextLabel = short ? "다음 보석 상자(" + short + ")" : "다음 보석 상자";
    var parts = [];
    parts.push('<div class="credit-teaser">');
    parts.push('<div class="gem-hero"><span class="gem-emoji-slot"></span></div>');
    if (pending > 0) {
      parts.push(
        "<p>이번 1차 점수로 최대 <strong>💎 " +
          pending +
          " 크레딧</strong>을 받을 수 있어요.</p>"
      );
      if (earned + pending >= next && earned < next) {
        parts.push(
          "<p>기록이 되면 <strong>💎 누적 " +
            next +
            "크레딧</strong> 보석 상자를 열 수도 있어요! 보상: " +
            escapeHtml(short || "보석 상자") +
            ". 선생님(아빠)이 기록하면 축하가 열려요.</p>"
        );
      } else {
        parts.push(
          "<p>지금 누적 획득은 💎 " +
            earned +
            " 크레딧이고, " +
            nextLabel +
            "까지 " +
            (next - earned) +
            "크레딧 남았어요.</p>"
        );
      }
    } else {
      parts.push(
        "<p>지금 누적 획득은 💎 " +
          earned +
          " 크레딧이에요. " +
          nextLabel +
          "까지 " +
          (next - earned) +
          "크레딧 남았어요.</p>"
      );
    }
    parts.push(progressHtml(earned, name));
    parts.push("</div>");
    return parts.join("");
  }

  function mountTeaser(el, opts) {
    if (!el) return;
    el.innerHTML = teaserHtml(opts);
    var slot = el.querySelector(".gem-emoji-slot");
    if (slot) slot.parentNode.replaceChild(svgIcon("md"), slot);
  }


  var MAIL_QUEUE_KEY = "vocab-quiz-mail-queue";

  function loadMailQueue() {
    try {
      var raw = global.localStorage.getItem(MAIL_QUEUE_KEY);
      var q = raw ? JSON.parse(raw) : [];
      return Array.isArray(q) ? q : [];
    } catch (err) {
      return [];
    }
  }
  function saveMailQueue(q) {
    try {
      global.localStorage.setItem(MAIL_QUEUE_KEY, JSON.stringify(q));
    } catch (err) {}
  }
  function queueMail(kind, payload) {
    var q = loadMailQueue().filter(function (item) {
      return !(item.kind === kind && item.payload && payload && item.payload.session_id === payload.session_id);
    });
    q.push({ kind: kind, payload: payload, tries: 0, queued_at: Date.now() });
    saveMailQueue(q);
  }
  function dropMail(kind, sessionId) {
    saveMailQueue(
      loadMailQueue().filter(function (item) {
        return !(item.kind === kind && item.payload && item.payload.session_id === sessionId);
      })
    );
  }
  function postMail(payload) {
    return fetch("https://api.web3forms.com/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(payload),
    }).then(function (res) {
      if (!res.ok) throw new Error("HTTP " + res.status);
      return res.json().catch(function () { return {}; });
    }).then(function (body) {
      if (body && body.message && /error/i.test(String(body.message)) && body.success !== true && body.success !== "true") {
        throw new Error(body.message);
      }
      return body;
    });
  }
  function flushMailQueue() {
    var q = loadMailQueue();
    if (!q.length) return Promise.resolve();
    var left = [];
    var chain = Promise.resolve();
    q.forEach(function (item) {
      chain = chain.then(function () {
        return postMail(item.payload).catch(function () {
          item.tries = (item.tries || 0) + 1;
          left.push(item);
        });
      });
    });
    return chain.then(function () {
      saveMailQueue(left);
    });
  }
  function bootMailQueue() {
    flushMailQueue();
    if (global.addEventListener) {
      global.addEventListener("online", function () { flushMailQueue(); });
      global.addEventListener("pageshow", function () { flushMailQueue(); });
      document.addEventListener("visibilitychange", function () {
        if (document.visibilityState === "visible") flushMailQueue();
      });
    }
  }
  if (typeof document !== "undefined") {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bootMailQueue);
    else bootMailQueue();
  }

    global.gemGivenBoxes = givenBoxes;
  global.gemBoxReward = boxReward;
  global.gemBoxStep = boxStep;
  global.gemLifetimeEarned = lifetimeEarned;
  global.gemMilestonesUpTo = milestonesUpTo;
  global.gemNextMilestone = nextMilestone;
  global.gemBalanceHtml = balanceHtml;
  global.gemMountBalance = mountBalance;
  global.gemRevealMilestones = revealMilestones;
  global.gemCelebrate = celebrate;
  global.gemMountTeaser = mountTeaser;
  global.gemInjectStyles = injectStyles;
  global.gemQueueMail = queueMail;
  global.gemDropMail = dropMail;
  global.gemPostMail = postMail;
  global.gemFlushMailQueue = flushMailQueue;
  global.GEM_MILESTONE = boxStep();
})(typeof window !== "undefined" ? window : this);

// The official exam may show two public aggregates. It does not read the private ledger.
(function () {
  "use strict";
  var callbackName = "vocabSheetStatusV1";
  document.addEventListener("DOMContentLoaded", async function () {
    var hasExam = typeof DATA !== "undefined" && !DATA.practice && ["ian","joy"].includes(DATA.kidSlug);
    var hasIndex = !hasExam && typeof NAME !== "undefined" &&
      ["Ian","Joy"].includes(NAME) && typeof ROUNDS !== "undefined" && Array.isArray(ROUNDS);
    if (!hasExam && !hasIndex) return;
    var slot = (hasExam ? DATA.kidSlug : NAME.toLowerCase()) === "ian" ? "p1" : "p2";
    var start = document.getElementById("screen-start");
    var quiz = document.getElementById("creditTeaserQuiz");
    var summary = document.getElementById("creditTeaserSummary");
    if (hasExam && (!start || !quiz || !summary)) return;
    var endpoint = new URL("https://docs.google.com/spreadsheets/d/10L62YBOfrNYTYfRLszga_5fbTgEmPfQQDiSIQV24OAo/gviz/tq");
    endpoint.searchParams.set("gid", "2017303256");
    endpoint.searchParams.set("headers", "1");
    endpoint.searchParams.set("range", "A1:A3");
    endpoint.searchParams.set("tqx", "out:json;responseHandler:" + callbackName);
    function readDisplay(response) {
      if (!response || response.status !== "ok" || !response.table ||
          !Array.isArray(response.table.rows)) return null;
      var raw = response.table.rows.map(function(row) {
        try { return JSON.parse(row.c[0].v); } catch (_) { return null; }
      }).filter(function(x) { return x && x.slot === slot; });
      if (raw.length !== 1) return null;
      var x = raw[0];
      if (!/^\d{4}-\d{2}-\d{2}$/.test(x.day) ||
          !Number.isSafeInteger(x.balance) || !Number.isSafeInteger(x.today) || x.today < 0 ||
          !x.canEarn || !x.submitted || typeof x.canEarn !== "object" ||
          typeof x.submitted !== "object") return null;
      var keys = Object.keys(x.submitted);
      var eligibility = Object.create(null), submitted = Object.create(null);
      var dateParts = new Intl.DateTimeFormat("en-CA",{
        timeZone:"Asia/Seoul",year:"numeric",month:"2-digit",day:"2-digit"
      }).formatToParts(new Date());
      var date = ["year","month","day"].map(function(k){
        return dateParts.find(function(p){return p.type===k;}).value;
      }).join("-");
      if (x.day > date) return null;
      for (var i=0;i<keys.length;i++) {
        var label=keys[i];
        if (!/^(?:Unit|DAY) [0-9]{1,4}$/i.test(label) ||
            typeof x.submitted[label] !== "boolean" || typeof x.canEarn[label] !== "boolean" ||
            (x.submitted[label] && x.canEarn[label])) return null;
        submitted[label] = x.submitted[label];
        if (x.day === date) eligibility[label]=x.canEarn[label];
      }
      var step = Number(window.GEM_MILESTONE || 300);
      var validGoal = Number.isSafeInteger(x.boxTarget) && Number.isSafeInteger(x.boxLeft) &&
        x.boxTarget >= step && x.boxTarget % step === 0 && x.boxLeft >= 1 && x.boxLeft <= step;
      var reviewState = null;
      var r = x.review;
      if (x.day === date && r && typeof r.done === "boolean" &&
          typeof r.canEarn === "boolean" && !(r.done && r.canEarn) && Array.isArray(r.rounds) &&
          r.rounds.length >= 1 && r.rounds.length <= 2 && r.rounds.every(function(k){return slot === "p2" ? /^DAY [0-9]{1,4}$/.test(k) : /^Unit [0-9]{1,4}$/.test(k);}) &&
          (slot === "p2" ? r.total === r.rounds.length * 30 :
            (r.total === 25 || (r.total === 50 && r.rounds.length === 2)))) {
        // Accept the previous feed for a same-day status during the transition.
        reviewState = {day:x.day,done:r.done,canEarn:r.canEarn,rounds:r.rounds,total:slot === "p1" ? 25 : r.total};
      }
      return {ok:true,balance:x.balance,today:x.day===date?x.today:null,review:reviewState,
        canEarn:eligibility,submitted:submitted,boxEarned:validGoal?x.boxTarget-x.boxLeft:null,
        boxTarget:validGoal?x.boxTarget:null};
    }
    // Keep the existing fallback intact: it may be updated asynchronously by the index.
    var oldHomeCredit = hasIndex ? document.getElementById("creditBox") : null;
    var homeCredit = null;
    if (oldHomeCredit) {
      var section = document.createElement("div");
      section.className = "credit";
      section.id = "vocab-home-credit-display";
      section.hidden = true;
      section.style.display = "none";
      section.setAttribute("aria-live","polite");
      var title = document.createElement("div");
      title.className = "label";
      title.textContent = "내 크레딧";
      var number = document.createElement("div");
      number.className = "big";
      var increased = document.createElement("strong");
      increased.className = "eq";
      increased.style.cssText = "display:inline-block;padding:.28em .7em;border-radius:999px;background:#edfaf2;color:#115c39;font-size:1.08rem";
      var reward = document.createElement("div");
      reward.className = "eq";
      reward.hidden = true;
      section.append(title,number,increased,reward);
      oldHomeCredit.after(section);
      homeCredit = {section:section,number:number,increased:increased,reward:reward,key:null};
    }
    function showHomeCredit(data) {
      if (!homeCredit) return;
      var visible = data && data.ok === true;
      if (visible) {
        var balanceText = data.balance.toLocaleString("ko-KR") + "개";
        var todayText = data.today === null ? "오늘 크레딧 집계 중" : "오늘 +" + data.today.toLocaleString("ko-KR") + "개";
        var decorated = Number.isSafeInteger(data.boxEarned) && typeof window.gemMountBalance === "function";
        var renderKey = String(data.balance) + ":" + String(decorated ? data.boxEarned : "simple");
        if (homeCredit.key !== renderKey) {
          if (decorated) {
            homeCredit.number.className = "";
            window.gemMountBalance(homeCredit.number,{name:NAME,balance:data.balance,earned:data.boxEarned,showBadges:false,size:"lg"});
          } else {
            homeCredit.number.className = "big";
            homeCredit.number.textContent = balanceText;
          }
          homeCredit.key = renderKey;
        }
        var configured = window.VOCAB_BOXES && window.VOCAB_BOXES.rewards && window.VOCAB_BOXES.rewards[NAME];
        var prize = configured && (typeof configured === "string" ? configured : configured.label);
        if (decorated && prize) {
          var rewardText = data.boxTarget.toLocaleString("ko-KR") + " 크레딧 보상: " + prize;
          if (homeCredit.reward.textContent !== rewardText) homeCredit.reward.textContent = rewardText;
        }
        homeCredit.reward.hidden = !decorated || !prize;
        if (homeCredit.increased.textContent !== todayText) homeCredit.increased.textContent = todayText;
      }
      oldHomeCredit.style.display = visible ? "none" : "";
      homeCredit.section.hidden = !visible;
      homeCredit.section.style.display = visible ? "" : "none";
    }
    var mounts = (hasExam ? [start, quiz, summary] : []).map(function (anchor, index) {
      var card = document.createElement("div");
      card.hidden = true;
      card.setAttribute("aria-live", "polite");
      card.style.cssText = "padding:.65rem .85rem;margin:.6rem 0;display:flex;flex-wrap:wrap;gap:.4rem 1rem;align-items:center;border:1px solid #b4dec9;border-radius:.75rem;background:#edfaf2;color:#193f32";
      card.style.display = "none";
      var balance = document.createElement("span");
      var today = document.createElement("strong");
      today.style.cssText = "font-size:1.28rem;color:#115c39";
      var status = document.createElement("span");
      status.style.fontWeight = "700";
      card.append(balance, today, status);
      if (index === 0) anchor.prepend(card);
      else anchor.after(card);
      return {card:card,balance:balance,today:today,status:status};
    });
    // Existing slots only; never reorder or rename any cards or buttons.
    var indexLabels = new Map();
    if (hasIndex) {
      document.querySelectorAll("#plan .card .label").forEach(function(anchor) {
        var key = anchor.textContent.trim();
        if (!ROUNDS.some(function(r){ return r.label === key; })) return;
        var badge = document.createElement("span");
        badge.hidden = true;
        badge.className = "official-status-badge";
        anchor.appendChild(badge);
        indexLabels.set(key,badge);
      });
    }
    function textFor(value, data, label) {
      if (value === true) return "크레딧을 받을 수 있어요";
      if (value === false && data && data.submitted && data.submitted[label] === false &&
          !(typeof window.vocabWasSubmitted === "function" && window.vocabWasSubmitted(label)))
        return "오늘 크레딧 한도 도달";
      if (value === false) return "크레딧을 받을 수 없어요";
      return "";
    }
    function statusValue(data,label) {
      if (typeof window.vocabWasSubmitted === "function" && window.vocabWasSubmitted(label)) return false;
      return data && data.canEarn && Object.prototype.hasOwnProperty.call(data.canEarn,label)
        ? data.canEarn[label] : undefined;
    }
    var joyReviewCard, joyReviewLabel, joyReviewAction;
    var splitTiles = [];
    var split = hasIndex ? window.vocabSplitReviewParts(NAME.toLowerCase()) : [];
    if (split.length) {
      var plan = document.getElementById("plan");
      if (plan) {
        plan.hidden = true;
        var splitSection = document.createElement("section");
        var splitHead = document.createElement("h3");
        splitHead.className = "section";
        splitHead.textContent = "오늘의 복습";
        splitSection.append(splitHead);
        var splitList = document.createElement("div");
        splitList.className = "list";
        splitSection.append(splitList);
        function splitLink(kind, name, href) {
          var a = document.createElement("a");
          a.className = "go " + kind; a.textContent = name; a.href = href;
          return a;
        }
        split.forEach(function(p) {
          var card = document.createElement("div"), label = document.createElement("div"), actions = document.createElement("div");
          card.className = "card"; label.className = "label"; actions.className = "actions";
          label.textContent = p.label + " · " + p.count + "문제";
          var path = "./today-review.html?v=split-dec09&part=" + p.slug;
          var test = splitLink("test","시험보기",path);
          actions.append(splitLink("practice","연습하기","../quizzes/"+p.slug+"-practice.html"),test,
            splitLink("study","✨ 외우기","./"+p.slug+"/study.html"));
          card.append(label, actions);
          splitList.append(card);
          splitTiles.push({part:p,label:label,action:test});
        });
        plan.before(splitSection);
      }
    }
    if (!split.length && hasIndex && (NAME === "Joy" || NAME === "Ian")) {
      var parent = document.getElementById("plan");
      if (parent) {
        var block = document.createElement("section");
        var heading = document.createElement("h3");
        heading.className = "section";
        heading.textContent = "오늘의 복습";
        joyReviewCard = document.createElement("div");
        joyReviewCard.className = "card";
        joyReviewLabel = document.createElement("div");
        joyReviewLabel.className = "label";
        joyReviewLabel.textContent = "복습 회차와 크레딧 확인 중";
        joyReviewAction = document.createElement("a");
        joyReviewAction.href = "./today-review.html";
        joyReviewAction.className = "go test";
        joyReviewAction.textContent = "시험보기";
        var practice = document.createElement("a");
        practice.href = "./today-review-practice.html";
        practice.className = "go practice";
        practice.textContent = "연습하기";
        var study = document.createElement("a");
        study.href = "./today-review-study.html";
        study.className = "go study";
        study.textContent = "✨ 외우기";
        var buttons = document.createElement("div");
        buttons.className = "actions";
        buttons.append(practice,joyReviewAction,study);
        joyReviewCard.append(joyReviewLabel, buttons);
        block.append(heading,joyReviewCard);
        parent.before(block);
      }
    }
    var reviewRetryKey = "vocab-review-retry-reward:p1:2026-12-08";
    var reviewRetryUsed = false;
    function showJoyReview(data) {
      var r = data && data.review;
      if (!r) return;
      var used = reviewRetryUsed;
      try { used = used || localStorage.getItem(reviewRetryKey) === "1"; } catch (_) {}
      if (slot === "p1" && r.day === "2026-12-08" && r.canEarn && !r.done)
        r = Object.assign({}, r, {done:used, canEarn:!used, retry:!used});
      window.vocabJoyReviewStatus = r;
      window.dispatchEvent(new CustomEvent("vocab-joy-review-state",{detail:r}));
      splitTiles.forEach(function(t) {
        if (r.day !== "2026-12-09") return;
        var done = false;
        try { done = localStorage.getItem(window.vocabSplitDoneKey(NAME.toLowerCase(),t.part.slug)) === "1"; } catch (_) {}
        t.label.textContent = t.part.label + " · " + t.part.count + "문제 · " +
          (done ? "복습 완료" : r.canEarn ? "크레딧을 받을 수 있어요" : "응시 가능 · 추가 크레딧 없음");
        if (done) { t.action.removeAttribute("href"); t.action.setAttribute("aria-disabled","true"); t.action.tabIndex=-1; }
      });
      if (!joyReviewCard) return;
      joyReviewLabel.textContent = r.rounds.join(" + ") + " · " + r.total + "문제 · " +
        (r.done ? "오늘 복습 완료" : r.retry ? "다시 응시 가능 · 크레딧을 받을 수 있어요" : r.canEarn ? "크레딧을 받을 수 있어요" : "오늘 크레딧 한도 도달");
      if (r.done) {
        joyReviewAction.removeAttribute("href");
        joyReviewAction.setAttribute("aria-disabled","true");
        joyReviewAction.textContent = "시험보기";
      } else {
        joyReviewAction.href = "./today-review.html";
        joyReviewAction.removeAttribute("aria-disabled");
        joyReviewAction.textContent = "시험보기";
      }
    }
    function annotate(data) {
      indexLabels.forEach(function(badge,label) {
        var value = statusValue(data,label);
        badge.textContent = textFor(value, data, label);
        badge.className = "official-status-badge badge " + (value === true ? "reward" : "none");
        badge.hidden = typeof value !== "boolean";
      });
    }
    var inFlight = false;
    function refresh() {
      if (inFlight || document.hidden) return;
      inFlight = true;
      var tag = document.createElement("script");
      var timer = window.setTimeout(clear, 9000);
      function clear() {
        window.clearTimeout(timer);
        tag.remove();
        delete window[callbackName];
        inFlight = false;
      }
      window[callbackName] = function (response) {
        var data = readDisplay(response);
        showHomeCredit(data);
        showJoyReview(data);
        if (data && data.ok === true) {
          mounts.forEach(function(m) {
            var a = "크레딧 " + data.balance.toLocaleString("ko-KR") + "개";
            var b = data.today === null ? "오늘 크레딧 집계 중" : "오늘 +" + data.today.toLocaleString("ko-KR") + "개";
            if (m.balance.textContent !== a) m.balance.textContent = a;
            if (m.today.textContent !== b) m.today.textContent = b;
            m.status.textContent = textFor(statusValue(data, DATA.shortLabel), data, DATA.shortLabel);
            m.card.hidden = false;
            m.card.style.display = "flex";
          });
        } else {
          mounts.forEach(function(m) { m.card.hidden = true; m.card.style.display = "none"; });
        }
        if (data && data.ok === true && data.submitted && typeof window.dispatchEvent === "function")
          window.dispatchEvent(new CustomEvent("vocab-official-submitted", {detail:data.submitted}));
        annotate(data && data.ok === true ? data : null);
        clear();
      };
      endpoint.searchParams.set("_", String(Date.now()));
      tag.referrerPolicy = "no-referrer";
      tag.src = endpoint.href;
      tag.onerror = tag.onload = function() { if (tag.isConnected) clear(); };
      document.head.appendChild(tag);
    }
    refresh();
    if (slot === "p1" && hasExam && DATA.review && !DATA.practice && typeof MutationObserver !== "undefined") {
      var reviewMail = document.getElementById("mailStatusQuiz");
      if (reviewMail) new MutationObserver(function() {
        var current = window.vocabJoyReviewStatus;
        if (!current || !current.retry || !reviewMail.classList.contains("ok") ||
            typeof state === "undefined" || !state.sentFirst) return;
        reviewRetryUsed = true;
        try { localStorage.setItem(reviewRetryKey, "1"); } catch (_) {}
        refresh();
      }).observe(reviewMail, {attributes:true, attributeFilter:["class"]});
    }
    var submit = document.getElementById("btnSubmit");
    if (submit) submit.addEventListener("click", function() {
      window.setTimeout(refresh, 1800);
      window.setTimeout(refresh, 5500);
    });
    document.addEventListener("visibilitychange", refresh);
    window.setInterval(refresh, 45000);
  });
})();

// Lock only after a confirmed official submission; practice and flashcards stay usable.
(function(){
  "use strict";
  document.addEventListener("DOMContentLoaded", function() {
    var official = typeof DATA !== "undefined" && !DATA.practice && !DATA.review &&
      ["Ian","Joy"].includes(DATA.kid);
    var home = !official && typeof NAME !== "undefined" && ["Ian","Joy"].includes(NAME) &&
      typeof ROUNDS !== "undefined" && Array.isArray(ROUNDS);
    if (!official && !home) return;
    var learner = official ? DATA.kid : NAME;
    var labels = official ? [{label:DATA.shortLabel}] : ROUNDS;
    var submitted = new Set();
    var key = function(label) {
      // Start a new local lock generation for this round only after an authorized reset.
      var version = learner === "Joy" && label === "DAY 35" ? "v2" : "v1";
      return "vocab-official-submitted-" + version + ":" + learner + ":" + label;
    };
    function locallyLocked(label) {
      if (submitted.has(label)) return true;
      try { return localStorage.getItem(key(label)) === "1"; } catch (_) { return false; }
    }
    window.vocabWasSubmitted = locallyLocked;
    function keep(label) {
      if (!labels.some(function(r){return r.label === label;})) return;
      submitted.add(label);
      try { localStorage.setItem(key(label), "1"); } catch (_) {}
    }
    var message = "크레딧을 받을 수 없어요";
    function mark(node) {
      if (!node || node.querySelector(".official-taken-note")) return;
      var badge = document.createElement("span");
      badge.className = "badge none official-taken-note";
      badge.textContent = message;
      badge.style.cssText = "display:inline-block;margin:.35rem .3rem;color:#505b69;font-weight:700";
      node.appendChild(badge);
    }
    function rerender() {
      if (official && locallyLocked(DATA.shortLabel)) {
        var start = document.getElementById("btnStart");
        if (start) start.disabled = true;
        if (!document.querySelector("#screen-start .official-taken-note")) {
          var screen = document.getElementById("screen-start");
          if (screen) mark(screen);
        }
        return;
      }
      if (!home) return;
      document.querySelectorAll("#plan .card").forEach(function(card) {
        var test = card.querySelector("a.go.test");
        if (!test) return;
        var oldLink = test.getAttribute("href") || test.dataset.originalOfficial || "";
        var match = labels.find(function(r){return oldLink.endsWith("/"+r.slug+".html");});
        if (!match || !locallyLocked(match.label)) return;
        test.dataset.originalOfficial = oldLink;
        test.removeAttribute("href");
        test.setAttribute("aria-disabled","true");
        test.tabIndex = -1;
        test.style.opacity = ".5";
        test.style.cursor = "not-allowed";
        var labelBox = card.querySelector(".label");
        var chip = labelBox && labelBox.querySelector(".official-status-badge");
        if (chip) {
          chip.textContent = message;
          chip.className = "official-status-badge badge none";
          chip.hidden = false;
        } else if (labelBox) { mark(labelBox); }
      });
    }
    if (official) {
      var form = document.getElementById("btnStart");
      if (form) form.addEventListener("click",function(e){
        if (!locallyLocked(DATA.shortLabel)) return;
        e.preventDefault();
        e.stopImmediatePropagation();
      }, true);
      // The quiz sets the existing "ok" class only after result mail has succeeded.
      var mail = document.getElementById("mailStatusQuiz");
      if (mail && typeof MutationObserver !== "undefined") {
        var capture = function(){
          if (mail.classList.contains("ok") && typeof state !== "undefined" &&
              state.sentFirst && Number.isInteger(state.firstTotal) && state.firstTotal > 0) {
            keep(DATA.shortLabel);
            rerender();
          }
        };
        new MutationObserver(capture).observe(mail,{attributes:true,attributeFilter:["class"],childList:true});
        capture();
      }
    }
    window.addEventListener("vocab-official-submitted",function(e){
      labels.forEach(function(r){
        if (e.detail && Object.prototype.hasOwnProperty.call(e.detail,r.label) && e.detail[r.label] === true)
          keep(r.label);
      });
      rerender();
    });
    window.addEventListener("storage",rerender);
    window.addEventListener("pageshow",rerender);
    rerender();
  });
})();
