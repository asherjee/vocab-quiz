# vocab-api 배포와 전환

Cloudflare Worker + D1 로 크레딧을 실시간 처리하고, `/admin` 에서 부모가 관리합니다.
사이트(GitHub Pages)는 `content/rounds.json` 의 `api_url` 로 이 Worker 를 부릅니다.

## 0. 이 맥에서 개발·테스트

```bash
cd worker
npm install
npm test                      # 통합 테스트 (로컬 workerd + D1)
npx wrangler d1 migrations apply vocab-ledger-dev --env dev --local
npx wrangler dev --env dev --port 8787   # 로컬 API, /admin 은 로그인 없이 dev@localhost 로 열림
```

사이트는 저장소 루트에서 `python3 -m http.server 8000` 후 `http://localhost:8000/joy/?api=http://localhost:8787`.

## 1. 처음 한 번: Cloudflare 준비 (보호자가 직접)

1. Cloudflare 계정을 만들어요(무료). 이 맥에서 `cd worker && npx wrangler login` 하고, 브라우저에서 승인해요.
2. D1 데이터베이스를 만들어요. 나온 `database_id` 를 `wrangler.toml` 의 운영과 스테이징 칸에 넣어요.
   ```bash
   npx wrangler d1 create vocab-ledger
   npx wrangler d1 create vocab-ledger-staging
   ```
3. 스키마를 적용해요.
   ```bash
   npx wrangler d1 migrations apply vocab-ledger --remote
   npx wrangler d1 migrations apply vocab-ledger-staging --env staging --remote
   ```
4. 배포해요. 주소가 `https://vocab-api.<계정>.workers.dev` 형태로 나와요.
   ```bash
   npm run deploy:staging
   npm run deploy
   ```

## 2. 관리 페이지 로그인 (Cloudflare Access)

1. Cloudflare 대시보드에서 **Zero Trust** 를 켜요. 무료 플랜이고, 팀 이름을 정해요. 예: `harkor` → `harkor.cloudflareaccess.com`
2. **Access → Applications → Add → Self-hosted** 로 앱을 하나 만들어요.
   - 도메인: `vocab-api.<계정>.workers.dev`, 경로: `admin`
   - 정책: **Allow**, 조건 *Emails* = 관리할 보호자 이메일
   - 로그인 방식: 기본 **One-time PIN**(그 이메일로 코드가 와요)만으로도 돼요. Google 계정 버튼을 쓰려면 Settings → Authentication 에서 Google 을 추가해요.
3. 앱의 **AUD 태그**를 복사해요. `wrangler.toml` 의 `ACCESS_TEAM_DOMAIN`, `ACCESS_AUD`, `ADMIN_EMAILS` 를 채우고 다시 `npm run deploy` 해요.
   - Worker 도 Access 토큰을 직접 검증해요. 그래서 Access 설정이 빠지면 `/admin` 은 아무에게도 열리지 않아요(403).

## 3. 전환 (dot → Worker)

1. **dot 의 주기 작업을 멈춰요.** 그 뒤 들어온 결과가 양쪽에 나뉘지 않게 하려는 거예요.
2. Drive 의 최신 장부 `ledger.json` 을 받아요.
3. `/admin` 에 들어가 **이전 장부 가져오기** 로 그 파일을 올려요. 가져온 잔액과 표시용 시트 마지막 값이 같은지 확인해요.
4. `content/rounds.json` 의 `api_url` 에 운영 Worker 주소를 넣고, `python3 build.py` 후 `main` 에 올려요.
5. TEST 이름으로 시험 하나를 내 보고, 결과 화면에 응답이 바로 오는지 확인해요. TEST 는 장부에 남지 않아요.
6. 예전 Apps Script, 결과 시트, 표시용 시트는 1~2주 읽기 전용으로 두었다가 정리해요.

## 백업과 복구

- **D1 Time Travel:** 최근 30일 안의 어느 시점으로든 되돌릴 수 있어요.
  ```bash
  npx wrangler d1 time-travel restore vocab-ledger --timestamp <ISO시각>
  ```
- **매일 00:00 KST 스냅샷:** `backups` 테이블에 쌓이고 최근 60일치를 보관해요.
- `/admin` → **내보내기(JSON)** 로 언제든 전체 장부를 받을 수 있어요.
