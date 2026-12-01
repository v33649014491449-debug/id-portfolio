import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://v33649014491449-debug.github.io',
  base: '/id-portfolio',
  output: 'static',
  i18n: {
    locales: ['zh', 'en'],
    defaultLocale: 'zh',
    routing: {
      prefixDefaultLocale: false,
    },
  },
  build: {
    assets: 'assets',
  },
});
