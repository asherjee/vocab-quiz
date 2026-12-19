// content/ 의 설정과 단어를 Worker 가 import 할 수 있는 모듈로 만든다.
// (Worker 는 파일시스템이 없으므로 빌드 때 번들한다. 공개 사이트와 같은 원본을 쓴다.)
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";

const root = new URL("../../content/", import.meta.url);
const config = JSON.parse(readFileSync(new URL("rounds.json", root), "utf8"));
const words = {};
const gbank = {};
for (const r of config.rounds) {
  if (r.kind === "grammar") {
    // 문법 회차: 실전 문제 id 가 "단어" (제출 검증·틀린 문제 기록용)
    const g = JSON.parse(readFileSync(new URL(`grammar/${r.slug}.json`, root), "utf8"));
    words[r.slug] = g.final.map((q) => ({ english: q.id }));
    // 오늘의 문법 복습용: 실전(책) 문제와 복습 새 예문(bank, b:1)의 id·개념
    gbank[r.slug] = [...g.final.map((q) => ({ id: q.id, c: q.c || "" })), ...(g.bank || []).map((q) => ({ id: q.id, c: q.c || "", b: 1 }))];
    continue;
  }
  const data = JSON.parse(readFileSync(new URL(`words/${r.slug}.json`, root), "utf8"));
  // 검증·복습 계산에 필요한 필드만
  words[r.slug] = (data.words || []).map((w) => ({ english: w.english }));
}
mkdirSync(new URL("../src/generated/", import.meta.url), { recursive: true });
writeFileSync(
  new URL("../src/generated/content.js", import.meta.url),
  "// 자동 생성: scripts/gen-content.mjs (직접 수정하지 말 것)\n" +
    `export const CONFIG = ${JSON.stringify(config)};\n` +
    `export const WORDS = ${JSON.stringify(words)};\n` +
    `export const GBANK = ${JSON.stringify(gbank)};\n`,
);
console.log(`content.js: ${config.rounds.length} rounds`);
