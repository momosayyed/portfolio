import { defineConfig } from 'astro/config';

// GitHub Pages fournit SITE_URL et BASE_PATH pendant le déploiement (voir .github/workflows/deploy.yml).
export default defineConfig({
  site: process.env.SITE_URL || undefined,
  base: process.env.BASE_PATH || '/',
  trailingSlash: 'always',
});
