import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import purgeCSS from '@fullhuman/postcss-purgecss';

const purge = purgeCSS({ content: ['./index.html', './src/**/*.{js,jsx}'], safelist: ['active'] });

export default defineConfig(({ command }) => ({
  plugins: [react()],
  css: { postcss: { plugins: command === 'build' ? [purge] : [] } },
}));
