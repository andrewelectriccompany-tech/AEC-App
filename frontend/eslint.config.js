import js from '@eslint/js';
import reactPlugin from 'eslint-plugin-react';

export default [
  js.configs.recommended,
  {
    files: ['src/**/*.{js,jsx}', 'tests/**/*.{js,jsx}'],
    plugins: { react: reactPlugin },
    languageOptions: {
      parserOptions: { ecmaFeatures: { jsx: true }, sourceType: 'module' },
      globals: {
        fetch: 'readonly',
        Response: 'readonly',
        window: 'readonly',
        document: 'readonly'
      }
    },
    rules: { 'react/react-in-jsx-scope': 'off', 'no-unused-vars': 'off' },
    settings: { react: { version: 'detect' } }
  }
];
