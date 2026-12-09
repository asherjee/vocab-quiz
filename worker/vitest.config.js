// Worker 통합 테스트: workerd 안에서 로컬 D1 로 돌린다 (wrangler.toml 의 dev 환경 설정 사용).
import path from "node:path";
import { defineConfig } from "vitest/config";
import { cloudflareTest, readD1Migrations } from "@cloudflare/vitest-plugin";

export default defineConfig({
  plugins: [
    cloudflareTest(async () => ({
      main: "./src/index.js",
      wrangler: { configPath: "./wrangler.toml", environment: "dev" },
      miniflare: {
        bindings: { TEST_MIGRATIONS: await readD1Migrations(path.join(import.meta.dirname, "migrations")) },
      },
    })),
  ],
  test: { setupFiles: ["./test/apply-migrations.js"] },
});
