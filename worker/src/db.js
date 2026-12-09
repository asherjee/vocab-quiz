// D1 장부 입출력. 아이별 versions 행으로 낙관적 잠금을 건다:
// 읽은 버전이 그대로일 때만 새 항목이 들어가고, 아니면 다시 읽어 재계산한다.

export class Conflict extends Error {}

const toEntry = (row) => ({ ...JSON.parse(row.data), id: row.id, voided: !!row.voided });

export async function loadKid(db, name) {
  const [ver, rows] = await db.batch([
    db.prepare("SELECT v FROM versions WHERE name = ?").bind(name),
    db.prepare("SELECT id, voided, data FROM entries WHERE name = ? ORDER BY id").bind(name),
  ]);
  return { version: ver.results[0] ? ver.results[0].v : 0, entries: rows.results.map(toEntry) };
}

export async function loadAll(db) {
  const { results } = await db.prepare("SELECT id, voided, data FROM entries ORDER BY id").all();
  return results.map(toEntry);
}

// 버전 확인 후 항목 추가 (+ 선택적으로 기존 항목 취소). 버전이 바뀌었으면 Conflict.
export async function commit(db, name, version, add = [], voidIds = []) {
  // 버전 번호만 보면 다른 요청이 같은 번호로 올린 경우에도 통과해 버린다.
  // 그래서 버전을 올릴 때 1회용 토큰을 같이 적고, 이 요청의 토큰일 때만 쓰기를 허용한다.
  const token = crypto.randomUUID();
  const guard = "(SELECT owner FROM versions WHERE name = ?) = ?";
  const stmts = [db.prepare("UPDATE versions SET v = v + 1, owner = ? WHERE name = ? AND v = ?").bind(token, name, version)];
  for (const e of add) {
    const { id, voided, ...clean } = e;
    stmts.push(db.prepare(
      `INSERT INTO entries (name, type, date, credits, session_id, data)
       SELECT ?, ?, ?, ?, ?, ? WHERE ${guard}`,
    ).bind(clean.name, clean.type, clean.date, Number(clean.credits) || 0, clean.session_id || null,
      JSON.stringify(clean), name, token));
  }
  for (const id of voidIds) {
    stmts.push(db.prepare(`UPDATE entries SET voided = 1 WHERE id = ? AND name = ? AND ${guard}`)
      .bind(id, name, name, token));
  }
  const res = await db.batch(stmts);
  if (res[0].meta.changes !== 1) throw new Conflict("ledger changed");
  return res;
}

// 읽기 → 계산 → 쓰기를 충돌 시 몇 번 다시 시도한다.
export async function withKid(db, name, fn, tries = 4) {
  for (let i = 0; i < tries; i++) {
    const { version, entries } = await loadKid(db, name);
    const out = await fn(entries);
    if (!out.add?.length && !out.voidIds?.length) return out;
    try {
      await commit(db, name, version, out.add || [], out.voidIds || []);
      return out;
    } catch (err) {
      if (err instanceof Conflict) continue;
      // 같은 세션이 동시에 두 번 들어오면 UNIQUE 에 걸린다 → 다시 읽으면 중복으로 처리된다.
      if (/UNIQUE/i.test(String(err && err.message))) continue;
      throw err;
    }
  }
  throw new Error("busy, try again");
}

export async function logSubmission(db, sessionId, event, body, outcome) {
  await db.prepare("INSERT INTO submissions (session_id, event, body, outcome) VALUES (?, ?, ?, ?)")
    .bind(sessionId || null, event || null, body, outcome).run();
}
