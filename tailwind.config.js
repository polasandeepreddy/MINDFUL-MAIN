module.exports = {
  content: [
    '../../templates/**/*.html', // for global templates
    './templates/**/*.html',     // for theme app templates
    '../../**/templates/**/*.html', // for other apps
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
